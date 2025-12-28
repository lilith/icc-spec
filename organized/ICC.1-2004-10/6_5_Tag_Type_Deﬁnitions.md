# 6.5 Tag Type Deﬁnitions

This clause specifies the type and structure definitions used to create all of the
individual tagged elements in the ICC Profile Format. The data type description
identifiers are indicated at the right margin of each data or structure definition.
An effort was made to make sure one-byte, two-byte and four-byte data lies on
one-byte, two-byte and four-byte boundaries respectively. This required
occasionally including extra spaces indicated with “reserved for padding” in
some tag type definitions. Value 0 is defined to be of “unknown value” for all
enumerated data structures.
All tags, including private tags, have as their first four bytes (0-3) a tag
signature (a 4 byte sequence) to identify to profile readers what kind of data is
contained within a tag. This encourages tag type reuse and allows profile
parsers to reuse code when tags use common tag types. The second four bytes (4-
7) are reserved for future expansion and must be set to 0 in this version of the

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
specification. Each new tag signature and tag type signature must be registered
with the International Color Consortium (see clause 0.7 'Registration Authority')
in order to prevent signature collisions.
Where not specified otherwise, the low 16 bits of all 32 bit flags in the
type descriptions below are reserved for use by the International Color
Consortium.
When 7 bit ASCII text representation is specified in types below, each
individual character is encoded in 8 bits with the high bit set to zero.   The
details are presented in clause 5.2.10 'Seven Bit ASCII'.
6.5.1  curveType
The curveType contains a 4 byte count value and a one-dimensional table of 2
byte values. The byte stream is given below.
Unless otherwise specified (see clauses 6.4.5 'blueTRCTag', 6.4.15
'grayTRCTag', 6.4.17 'greenTRCTag',and 6.4.36 'redTRCTag') these 16 bit
unsigned integers in the range 0 to 65535 linearly map to curve values in the
interval [0.0, 1.0].
6.5.2  dataType
The dataType is a simple data containing structure that contains either 7 bit
ASCII or binary data, i.e. textType data or transparent 8-bit bytes. The length of
the string can easily be obtained from the element size portion of the tag itself. If
byte
offset
content
0-3
‘curv‘(63757276h) type descriptor
4-7
reserved, must be set to 0
8-11
count value specifying number of entries that follow
12-end
actual curve values starting with the zeroth entry and ending with
the entry count-1.
TABLE 34.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
this type is used for ASCII data, it must be terminated with a 00h byte.
6.5.3  dateTimeType
This dateTimeType is a 12 byte value representation of the time and date. The
actual values are encoded as a dateTimeNumber described in clause 5.2.1.
6.5.4  lut16Type
This structure converts an input color into an output color using tables with 16
bit precision. This type contains four processing elements: a 3 by 3 matrix (only
used when the input color space has three components), a set of one
dimensional input lookup tables, a multidimensional lookup table, and a set of
one dimensional output tables. Data is processed using these elements via the
following sequence:
byte
offset
content
0-3
‘data‘(64617461h) type descriptor
4-7
reserved, must be set to 0
8-11
data ﬂag, 00000000h represents ASCII data, 00000001h represents
          binary data, other values are reserved for future use
12-n
a string of count ASCII characters or count bytes (where count is
          derived from the element size portion of the tag itself)
TABLE 35.
byte
offset
content
Encoded As...
0-3
‘dtim‘(6474696Dh) type descriptor
4-7
reserved, must be set to 0
8-19
date and time
dateTimeNumber
TABLE 36.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
(matrix) -> (1d input tables) -> (multidimensional lookup table) -> (1d output tables).
The input, output and CLUT tables are arrays of 16 bit unsigned values.
Each input table consists of up to 4096 two byte integers. Each input table entry
is appropriately normalized to the range 0-65535. The inputTable is of size
InputChannels * inputTableEntries * 2 bytes. When stored in this tag, the one-
dimensional lookup tables are assumed to be packed one after another in the
order described below.
The matrix is organized as an 3 by 3 array. The dimension corresponding
to the matrix rows varies least rapidly and the dimension corresponding to the
matrix columns varies most rapidly and is shown in matrix form below. Each
byte offset
content
Encoded As...
0-3
‘mft2‘(6D667432h) [multi-function
table with 2 byte precision] type
descriptor
4-7
reserved, must be set to 0

Number of Input Channels
uInt8Number

Number of Output Channels
uInt8Number

Number of CLUT grid points (iden-
tical for each side)
uInt8Number

Reserved for padding (required to
be 00h)
12-15
Encoded e00 parameter
s15Fixed16Number
16-19
Encoded e01 parameter
s15Fixed16Number
20-23
Encoded e02 parameter
s15Fixed16Number
24-27
Encoded e10 parameter
s15Fixed16Number
28-31
Encoded e11 parameter
s15Fixed16Number
32-35
Encoded e12 parameter
s15Fixed16Number
36-39
Encoded e20 parameter
s15Fixed16Number
40-43
Encoded e21 parameter
s15Fixed16Number
44-47
Encoded e22 parameter
s15Fixed16Number
48-49
Number of input table entries
uInt16Number
50-51
Number of output table entries
uInt16Number
52-n
input tables
n+1-m
CLUT values
m+1-o
output tables
TABLE 37.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
matrix entry is a four byte number with one sign bit, 15 integer bits, and 16
fractional bits.
 When using the matrix of an output profile, and the input data is XYZ,
we have
Each input X, Y or Z is an unsigned 1.15 number and each matrix entry is
a signed 15.16 number. Therefore, each multiplication in the matrix multiply is
1.15 * s15.16 = s16.31 and the final sum is also s16.31. From this sum we take bits
31-16 as the unsigned integer result for X', Y', or Z'. These are then used as the
inputs to the input tables of the multidimensional LUT. This normalization is
used since the number of fractional bits in the input data must be maintained by
the matrix operation.
The matrix is mandated to be an identity matrix unless the input is in the
XYZ color space.
Each CLUT is organized as an n-dimensional array with a given number
of grid points in each dimension, where n is the number of input channels (input
tables) in the transform. The dimension corresponding to the first input channel
varies least rapidly and the dimension corresponding to the last input channel
varies most rapidly. Each grid point value contains m two byte integers, where
m is the number of output functions. The first sequential two byte integer of the
entry contains the function value for the first output function, the second
sequential two byte integer of the entry contains the function value for the
second output function, and so on until all the output functions have been
supplied. Each two byte integer in the CLUT is appropriately normalized to the
range of 0 - 65535. The equation for computing the size of the CLUT is:
.
e00 e01 e02
e10 e11 e12
e20 e21 e22
X'
Y'
Z'
XX XY XZ
YX YY YZ
ZX ZY ZZ
X
Y
Z
=
CLUTSize
LUTDimensionsInputChannels •
OutputChannels
2Bytes
•
=

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
Each output table consists of a minimum of two and a maximum of 4096
two byte integers. Each output table entry is appropriately normalized to the
range 0 - 65535. The outputTable is of size OutputChannels * outputTableEntries
* 2 bytes.   When stored in this tag, the one-dimensional lookup tables are
assumed to be packed one after another in the order described in the following
paragraph.
When using this type, it is necessary to assign each color space
component to an input and output channel. The following table shows these
assignments. The channels are numbered according to the order in which their
table occurs. Note that additional color spaces can be added simply by defining
the signature, channel assignments, and creating the tables.
6.5.5  lut8Type
This structure converts an input color into an output color using tables of 8 bit
precision.    This type contains four processing elements: a 3 by 3 matrix (only
used when the input color space has three components), a set of one
dimensional input lookup tables, a multidimensional lookup table, and a set of
one dimensional output tables. Data is processed using these elements via the
following sequence:
Color Space
Channel 1
Channel 2
Channel 3
Channel 4
‘XYZ’
X
Y
Z
‘Lab’
L
a
b
‘Luv’
L
u
v
‘YCbr’
Y
Cb
Cr
‘Yxy’
Y
x
y
‘RGB’
R
G
B
‘GRAY’
K
‘HSV’
H
S
V
‘HLS’
H
L
S
‘CMYK’
C
M
Y
K
‘CMY’
C
M
Y
TABLE 38.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
(matrix) -> (1d input tables) -> (multidimensional lookup table) -> (1d output tables).
The input, output and CLUT tables are arrays of 8 bit unsigned values.
Each input table consists of 256 one byte integers. Each input table entry is
appropriately normalized to the range 0-255. The inputTable is of size
InputChannels * 256 bytes. When stored in this tag, the one-dimensional lookup
tables are assumed to be packed one after another in the order described below.
The matrix is organized as a 3 by 3 array. The dimension corresponding
to the matrix rows varies least rapidly and the dimension corresponding to the
matrix columns varies most rapidly and is shown in matrix form below.
byte offset
content
Encoded As...
0-3
‘mft1‘(6D667431h) [multi-function
table with 1 byte precision] type
descriptor
4-7
reserved, must be set to 0

Number of Input Channels
uInt8Number

Number of Output Channels
uInt8Number

Number of CLUT grid points (iden-
tical for each side)
uInt8Number

Reserved for padding (ﬁll with 00h)
12-15
Encoded e00 parameter
s15Fixed16Number
16-19
Encoded e01 parameter
s15Fixed16Number
20-23
Encoded e02 parameter
s15Fixed16Number
24-27
Encoded e10 parameter
s15Fixed16Number
28-31
Encoded e11 parameter
s15Fixed16Number
32-35
Encoded e12 parameter
s15Fixed16Number
36-39
Encoded e20 parameter
s15Fixed16Number
40-43
Encoded e21 parameter
s15Fixed16Number
44-47
Encoded e22 parameter
s15Fixed16Number
48-m
input tables
m+1-n
CLUT values
n+1-o
output tables
TABLE 39.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
 When using the matrix of an output profile, and the input data is XYZ,
we have
Each input X, Y or Z is an unsigned 1.15 number and each matrix entry is
a signed 15.16 number. Therefore, each multiplication in the matrix multiply is
1.15 * s15.16 = s16.31 and the final sum is also s16.31. From this sum we take bits
31-16 as the unsigned integer result for X', Y', or Z'. These are then scaled to the
range 0-255 and used as the inputs to the input tables of the multidimensional
LUT. This normalization is used since the number of fractional bits in the input
data must be maintained by the matrix operation.
The matrix is mandated to be an identity matrix unless the input is in the
XYZ color space.
Each CLUT is organized as an n-dimensional array with a variable
number of grid points in each dimension, where n is the number of input
channels (input tables) in the transform. The dimension corresponding to the
first input channel varies least rapidly and the dimension corresponding to the
last input channel varies most rapidly. Each grid point value is an m-byte array.
The first sequential byte of the entry contains the function value for the first
output function, the second sequential byte of the entry contains the function
value for the second output function, and so on until all the output functions
have been supplied. Each byte in the CLUT is appropriately normalized to the
range 0 - 255. The equation for computing the size of the CLUT is:
.
Each output table consists of 256 one byte integers. Each output table
entry is appropriately normalized to the range 0 - 255. The outputTable is of size
e00 e01 e02
e10 e11 e12
e20 e21 e22
X'
Y'
Z'
XX XY XZ
YX YY YZ
ZX ZY ZZ
X
Y
Z
=
CLUTSize
LUTDimensionsInputChannels •
OutputChannels
Bytes
•
=

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
OutputChannels * 256 bytes.    When stored in this tag, the one-dimensional
lookup tables are assumed to be packed one after another in the order described
in the following paragraph.
When using this type, it is necessary to assign each color space
component to an input and output channel. The following table shows these
assignments. The channels are numbered according to the order in which their
table occurs. Note that additional color spaces can be added simply by defining
the signature, channel assignments, and creating the tables.
6.5.6  measurementType
The measurementType information refers only to the internal profile data and is
meant to provide profile makers an alternative to the default measurement
Color Space
Channel 1
Channel 2
Channel 3
Channel 4
‘XYZ’
X
Y
Z
‘Lab’
L
a
b
‘Luv’
L
u
v
‘Yxy’
Y
x
y
‘YCbr’
Y
Cb
Cr
‘RGB’
R
G
B
‘GRAY’
K
‘HSV’
H
S
V
‘HLS’
H
L
S
‘CMYK’
C
M
Y
K
‘CMY’
C
M
Y
TABLE 40.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
specifications.
The encoding for the standard observer field is such that:
The encoding for the measurement geometry field is such that:
The encoding for the measurement ﬂare value is shown below and is equivalent
to the basic numeric type u16Fixed16Number in Clause 5.2.3.
byte
offset
content
Encoded As...
0-3
‘meas‘(6D656173h) type descriptor
4-7
reserved, must be set to 0
8-11
encoded value for standard observer
see below
12-23
XYZ tristimulus values for measurement
backing
XYZNumber
24-27
encoded value for measurement geometry
see below
28-31
encoded value for measurement ﬂare
see below
32-35
encoded value for standard illuminant
see below
TABLE 41.
Standard Observer
Encoded Value
unknown
00000000h
1931 2 degree Observer
00000001h
1964 10 degree Observer
00000002h
TABLE 42.
Geometry
Encoded Value
unknown
00000000h
0/45 or 45/0
00000001h
0/d or d/0
00000002h
TABLE 43.
Tristimulus Value
Encoded Value
0 (0%)
00000000h
1.0 (or 100%)
00010000h
TABLE 44.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
The encoding for the standard illuminant field is such that:
6.5.7  namedColorType
NOTE: This type is obsolete, and should not be used in new profiles.  Use
namedColor2Type instead.
The namedColorType is a count value and array of structures that
provide color coordinates for 7 bit ASCII color names. This provides users the
ability to create a logo color dictionary between a named color set and a space
color specification. The color space is identified by the “color space of data” field
of the profile header. In order to maintain maximum portability it is strongly
Standard Illuminant
Encoded Value
unknown
00000000h
D50
00000001h
D65
00000002h
D93
00000003h
F2
00000004h
D55
00000005h
A
00000006h
Equi-Power (E)
00000007h
F8
00000008h
TABLE 45.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
recommended that special characters of the 7 bit ASCII set not be used.
6.5.8  namedColor2Type
The namedColor2Type is a count value and array of structures that provide
color coordinates for 7 bit ASCII color names.  For each named color, a PCS and
optional device representation of the color are given.  Both representations are
16 bit values.  The device representation corresponds to the header's "color space
of data" field.  This representation should be consistent with the "number of
device components" field in the namedColor2Type.  If this field is 0, device
coordinates are not provided.  The PCS representation corresponds to the
header's PCS field.  The PCS representation is always provided.  Color names
are fixed-length, 32 byte fields including null termination.  In order to maintain
maximum portability, it is strongly recommended that special characters of the 7
bit ASCII set not be used.
byte offset
content
Encoded As...
0-3
‘ncol‘(6E636F6Ch) type descriptor
4-7
reserved, must be set to 0
8-11
vendor speciﬁc ﬂag (lower 16 bits
reserved for Consortium use)
12-15
count of named colors
uInt32Number
15-t
preﬁx for each color name (maximum
of 32 bytes) 7 bit ASCII, 0 terminated
t+1-u
sufﬁx for each color name (maximum
of 32 bytes) 7 bit ASCII, 0 terminated
u+1-v
ﬁrst color root name (maximum of 32
bytes) 7 bit ASCII, 0 terminated
v+1-w
ﬁrst name's color  coordinates. Color
space of data
w+1-x
second color root name (maximum of
32 bytes) 7 bit ASCII, 0 terminated
x+1-y
second name's color coordinates. Color
space of data
y+1-z
the remaining count-2 name structures
as described in the ﬁrst two name
structures (assuming count > 2)
TABLE 46.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
The namedColorType should no longer be used.
6.5.9  proﬁleSequenceDescType
This type is an array of structures, each of which contains information from the
byte offset
content
Encoded As...
0-3
‘ncol‘(6E636F6Ch) type descriptor
4-7
reserved, must be set to 0
8-11
vendor speciﬁc ﬂag (lower 16 bits
reserved for Consortium use)
12-15
count of named colors
uInt32Number
15-19
number of device coordinates for each
named color
uInt32Number
20-51
prefix for each color name (32 byte field
including null termination) 7 bit ASCII
52-83
suffix for each color name (32 byte field
including null termination) 7 bit ASCII
84-115
first color root name (32 byte field
including null termination) 7 bit ASCII
116-x
first named color's PCS coordinates.
Each coordinate is a uInt16Number.
The encoding is the same as the encod-
ings for the PCS color spaces as
described in Annex A : 'Color Spaces'.
Only 16 bit L*a*b* and XYZ are
allowed.  The number of coordinates is
consistent with the header's PCS.
x+1-y
first named color's device coordinates.
Each coordinate is a uInt16Number
where 0000h represents the minimum
value for the device coordinate and
FFFFh represents the maximum value
for  the device coordinate.  The number
of coordinates is given by the "number
of device coordinates" field.  If the
"number of  device coordinates" field is
0, this field is not given.
y+1-z
if count > 1 the remaining  count-1 col-
ors are described in a manner consis-
tent with the first named color.
TABLE 47.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
header fields and tags from the original profiles which were combined to create
the final profile. The order of the structures is the order in which the profiles
were combined and includes a structure for the final profile. This provides a
description of the profile sequence from source to destination, typically used
with the devicelink profile.
Each profile description structure has the format:
If the deviceMfgDescTag and/or deviceModelDescTag is not present in a
component profile, then a “placeholder” tag should be inserted. This tag should
have a 1 in the ASCII count field and a terminating null in the ASCII invariant
profile description and zeros in the UniCode and ScriptCode count and code
fields.
Also note that the entire tag, including the tag type, should be stored.
If the technologyTag is not present, bytes 16-19 should be filled in as
zeros.
byte
offset
content
0-3
‘pseq’(70736571h) type descriptor
4-7
reserved, must be set to 0
8-11
count value specifying number of description structures in the
array
12-m
‘count’ proﬁle description structures
TABLE 48.
byte
offset
content
0-3
Device manufacturer signature (from corresponding proﬁle’s
header)
4-7
Device model signature (from corresponding proﬁle’s header)
8-15
Device attributes (from corresponding proﬁle’s header)
16-19
Device technology information such as CRT, Dye Sublimation, etc.
(corresponding proﬁle’s technology signature)
20-m
displayable description of device manufacturer (corresponding
proﬁle’s deviceMfgDescTag)
m+1- n
displayable description of device model (corresponding proﬁle’s
deviceModelDescTag)
TABLE 49.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
6.5.10  s15Fixed16ArrayType
This type represents an array of generic 4 byte/32 bit fixed point quantity. The
number of values is determined from the size of the tag.
6.5.11  screeningType
The screeningType describes various screening parameters including screen
frequency, screening angle, and spot shape.
Screening flag encoding is such that:
byte
offset
content
0-3
‘sf32‘(73663332h) type descriptor
4-7
reserved, must be set to 0
8-n
an array of s15Fixed16Number values
TABLE 50.
byte
offset
content
Encoded As...
0-3
‘scrn‘(7363726Eh) type descriptor
4-7
reserved, must be set to 0
8-11
screening ﬂag
see below
12-15
number of channels
16-19
channel #1 frequency
s15Fixed16Number
20-23
channel #1 screen angle (degrees)
s15Fixed16Number
24-27
channel #1 spot shape
see below
28-n
frequency, screen angle (degrees) and spot
shape for additional channels
see below
TABLE 51.
Attribute
bit position
Use Printer Default Screens (true is 1)

Frequency units in Lines/Inch (value 1) or
Lines/cm (value 0)

TABLE 52.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
Spot function encoding is such that:
6.5.12  signatureType
The signatureType contains a four byte sequence used for signatures. Typically
this type is used for tags that need to be registered and can be displayed on
many development systems as a sequence of four characters. Sequences of less
than four characters are padded at the end with spaces, 20h.
6.5.13  textDescriptionType
The textDescriptionType is a complex structure that contains three types of text
description structures: 7 bit ASCII, Unicode and ScriptCode. Since no single
standard method for specifying localizable character sets exists across the major
platform vendors, including all three provides access for the major operating
systems.   The 7 bit ASCII description is to be an invariant, nonlocalizable name
for consistent reference.   It is preferred that both the Unicode and ScriptCode
structures be properly localized.
The localized Macintosh profile description contains 67 bytes of data, of
which at most ‘count’ bytes contain a ScriptCode string, including a null
terminator. The ‘count’ cannot be greater than 67.
Spot Function Value
Encoded Value
unknown

printer default

round

diamond

ellipse

line

square

cross

TABLE 53.
byte
offset
content
0-3
‘sig ‘(73696720h) type descriptor
4-7
reserved, must be set to 0
8-11
four byte signature
TABLE 54.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
The count field for each types are defined as follows:
ASCII: The count is the length of the string in bytes including the null
terminator.
Unicode: The count is the number of characters including a Unicode null
where a character is always two bytes.
ScriptCode: The count is the length of the string in bytes including the
terminating.
If both Unicode and ScriptCode structures cannot be localized then the
following guidelines should be used:
If Unicode is not native on the platform, then the Unicode language code
and Unicode count should be filled in as 0, with no data placed in the Unicode
localizable profile description area.
If Scriptcode is not native on the platform, then the ScriptCode code and
ScriptCode count should be filled in as 0. The 67 byte localizable Macintosh
profile description should be filled with 0’s.
  An example of a textDescriptionType which has neither Unicode nor
byte offset
content
0-3
‘desc‘(64657363h) type descriptor
4-7
reserved, must be set to 0
8-11
7 bit ASCII invariant Proﬁle description count, including
terminating null (description length)
12-n-1
7 bit ASCII invariant Proﬁle description
n-n+3
Unicode language code
n+4-n+7
Unicode localizable Proﬁle description count (description
length)
n+8-m-1
Unicode localizable Proﬁle description
m-m+1
ScriptCode code
m+2
Localizable Macintosh Proﬁle description count (descrip-
tion length)
m+3-m+69
Localizable Macintosh Proﬁle description
TABLE 55.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
ScriptCode is:.
6.5.14  textType
The textType is a simple text structure that contains a 7 bit ASCII text string. The
length of the string can easily be obtained from the element size portion of the
tag itself. This string must be terminated with a 00h byte.
6.5.15  u16Fixed16ArrayType
This type represents an array of generic 4 byte/32 bit quantity. The number of
byte offset
content
0-3
‘desc‘(64657363h)
4-7
reserved, must be set to 0
8-11
uInt32Number = 15, ASCII count
12-26
ASCII string “An ICC Profile” with a NULL byte at the end
27-30
uInt32Number = 0 (Unicode code)
31-34
uInt32Number = 0 (Unicode count)
35-36
uInt16Number = 0 (ScriptCode code)

uIInt8Number = 0 (ScriptCode count)
38-104
uIInt8Number[67] ﬁlled with 0’s
TABLE 56.
byte
offset
content
0-3
‘text‘(74657874h) type descriptor
4-7
reserved, must be set to 0
8-n
a string of count ASCII characters (where count is derived from the
element size portion of the tag itself)

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
values is determined from the size of the tag.
6.5.16  ucrbgType
This type contains curves representing the under color removal and black
generation and a text string which is a general description of the method used
for the ucr/bg.
6.5.17  uInt16ArrayType
This type represents an array of generic 2 byte/16 bit quantity. The number of
byte
offset
content
0-3
‘uf32‘(75663332h) type descriptor
4-7
reserved, must be set to 0
8-n
an array of u16Fixed16Number values
TABLE 57.
byte
offset
content
0-3
‘bfd ’(62666420h) type descriptor
4-7
reserved, must be set to 0
8-11
count value specifying number of entries in the ucr curve
12-m
actual ucr curve values starting with the zeroth entry and ending
with the entry count-1. Each value is a uInt16Number. If the count
is 1, the value is a percent.
m+1 - n
count value specifying number of entries in the bg curve
n+1 - o
actual bg curve values starting with the zeroth entry and ending
with the entry count-1. Each value is a uInt16Number. If the count
is 1, the value is a percent.
o+1 - p
a string of ASCII characters, with a null terminator.
TABLE 58.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
values is determined from the size of the tag.
6.5.18  uInt32ArrayType
This type represents an array of generic 4 byte/32 bit quantity. The number of
values is determined from the size of the tag.
6.5.19  uInt64ArrayType
This type represents an array of generic 8 byte/64 bit quantity. The number of
values is determined from the size of the tag.
6.5.20  uInt8ArrayType
This type represents an array of generic 1 byte/8 bit quantity. The number of
byte
offset
content
0-3
‘ui16‘(75693136h) type descriptor
4-7
reserved, must be set to 0
8-n
an array of unsigned 16 bit integers
TABLE 59.
byte
offset
content
0-3
‘ui32‘(75693332h) type descriptor
4-7
reserved, must be set to 0
8-n
an array of unsigned 32 bit integers
TABLE 60.
byte
offset
content
0-3
‘ui64‘(75693634h) type descriptor
4-7
reserved, must be set to 0
8-n
an array of unsigned 64 bit integers
TABLE 61.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
values is determined from the size of the tag.
6.5.21  viewingConditionsType
This type represents a set of viewing condition parameters including: absolute
illuminant white point tristimulus values and absolute surround tristimulus
values.