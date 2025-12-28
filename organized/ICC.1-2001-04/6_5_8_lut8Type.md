# 6.5.8 lut8Type

File Format for Color Profiles
© 2001 ICC
– 47 –
Spec ICC.1:2001-04
(18)
The output tables are arrays of 16-bit unsigned values.  Each output table consists of a minimum of two
and a maximum of 4096 two-byte integers. Each output table entry is appropriately normalized to the
range 0 - 65535. The outputTable is of size (OutputChannels * outputTableEntries * 2) bytes.   When
stored in this tag, the one-dimensional lookup tables are assumed to be packed one after another in the
order described in the following paragraph.
When using this type, it is necessary to assign each color space component to an input and output chan-
nel. The following table shows these assignments. The channels are numbered according to the order in
which their table occurs. Note that additional color spaces can be added simply by defining the signature,
channel assignments, and creating the tables.
6.5.8  lut8Type
This structure converts an input color into an output color using tables of 8-bit precision.  This type contains
four processing elements: a 3 by 3 matrix (only used when the input color space is XYZ), a set of one
dimensional input lookup tables, a multidimensional lookup table, and a set of one dimensional output
tables. Data is processed using these elements via the following sequence: 
Table 48 — lut16Type channel encodings
Color Space
Channel 1
Channel 2
Channel 3
Channel 4
‘XYZ ’
X
Y
Z
‘Lab ’
L
a
b
‘Luv ’
L
u
v
‘YCbr’
Y
Cb
Cr
‘Yxy ’
Y
x
y
‘RGB ’
R
G
B
‘GRAY’
K
‘HSV ’
H
S
V
‘HLS ’
H
L
S
‘CMYK’
C
M
Y
K
‘CMY ’
C
M
Y
‘2CLR’
Ch. 1
Ch. 2
‘3CLR’
Ch. 1
Ch. 2
Ch. 3
‘4CLR’
Ch. 1
Ch. 2
Ch. 3
Ch. 4
CLUTSize
GridPointsInputChannels
OutputChannels

•
•
=

File Format for Color Profiles
© 2001 ICC
– 48 –
Spec ICC.1:2001-04
(matrix) ⇒ (1d input tables) ⇒ (multidimensional lookup table) ⇒ (1d output tables).
The input, output, and grid tables contained in a lut8Type each embodies a one- or multi-dimensional func-
tion which maps an input value in the "domain" of the function to an output value in the "range" of the func-
tion.
The domain of each of these tables is defined to consist of all real numbers between 0.0 and 255.0, inclu-
sive. The first entry is located at 0.0, the last entry at 255.0, and intermediate entries are uniformly spaced
using an increment of 255.0/(M-1). For the input and output tables, M is 256. For the CLUT, M is the num-
ber of grid points along each dimension. Note that since the increment of 255.0/(M-1) is not necessarily an
integer, the domain is specified to be over the real numbers rather than restricting it to the integers only.
The range of a function used to generate the contents of a table is likewise defined to be all real numbers
between 0.0 and 255.0, inclusive.
Because the contents of a table are encoded using 8 bits of precision, it is necessary to round each real
value to the nearest 8-bit integer. This means that both the domain and range of the functions represented
by the elements of the lut8Type as a whole are all real numbers between 0.0 and 255.0, inclusive. In many
situations it is necessary to convert between these 8-bit values and some other bit precision.
See Annex A for additional guidance on this topic.
Table 49 —  lut8Type encodin g
Byte Offset
Content
Encoded as...
0..3
‘mft1’ (6D667431h) [multi-function table 
with 1-byte precision] type signature
4..7
reserved, must be set to 0

Number of Input Channels
uInt8Number

Number of Output Channels
uInt8Number

Number of CLUT grid points (identical for 
each side)
uInt8Number

Reserved for padding (fill with 00h)
12..15
Encoded e00 parameter 
s15Fixed16Number
16..19
Encoded e01 parameter
s15Fixed16Number
20..23
Encoded e02 parameter
s15Fixed16Number
24..27
Encoded e10 parameter
s15Fixed16Number
28..31
Encoded e11 parameter
s15Fixed16Number
32..35
Encoded e12 parameter
s15Fixed16Number
36..39
Encoded e20 parameter
s15Fixed16Number
40..43
Encoded e21 parameter
s15Fixed16Number
44..47
Encoded e22 parameter
s15Fixed16Number
48..m
Input tables
uInt8Number[]
m+1..n
CLUT values
uInt8Number[]
n+1..o
Output tables
uInt8Number[]

File Format for Color Profiles
© 2001 ICC
– 49 –
Spec ICC.1:2001-04
The color space used on the PCS side of a lut8Type tag (which may be either the input or output space, or
both in the case of an abstract profile) is identified by the Profile Connection Space field in the profile
header (see 6.1.6). This field does not distinguish between 8-bit and 16-bit PCS encodings. For the
lut8Type tag, the 'Lab' signature is defined to specify the 8-bit CIELAB encoding.  Note that this definition
only applies to the encoding used as the Profile Connection Space side of the tag.  It does NOT apply
when these signatures are used on the "Color Space of Data" field in the profile header (see 6.1.5), except
in the case of an abstract profile.
An 8-bit XYZ PCS has not been defined, so the interpretation of a lut8Type in a profile that uses the XYZ
PCS is implementation specific. Because of the resulting ambiguity and because an 8-bit linear quantiza-
tion of XYZ results in poor quality, it is recommended that the lut8Type tag not be used in profiles that
employ the XYZ PCS.
The matrix is organized as a 3 by 3 array. The dimension corresponding to the matrix rows varies least
rapidly and the dimension corresponding to the matrix columns varies most rapidly and is shown in matrix
form below.
 
When using the matrix of an output profile, and the input data is XYZ, we have
(19)
Each input X, Y or Z is an unsigned 1.15 number and each matrix entry is a signed 15.16 number. There-
fore, each multiplication in the matrix multiply is 1.15 * s15.16 = s16.31 and the final sum is also s16.31 (48
bits). From this sum we take bits 31..16 as the unsigned integer result for X', Y', or Z'. These are then
scaled to the range 0-255 and used as the inputs to the input tables of the multidimensional LUT. This nor-
malization is used since the number of fractional bits in the input data must be maintained by the matrix
operation. 
The matrix is mandated to be an identity matrix unless the input is in the XYZ color space.
The input tables are arrays of 8-bit unsigned values. Each input table consists of 256 one-byte integers.
Each input table entry is appropriately normalized to the range 0-255. The inputTable is of size
(InputChannels * 256) bytes. When stored in this tag, the one-dimensional lookup tables are assumed to
be packed one after another in the order described below.
The CLUT is organized as an n-dimensional array with a given number of grid points in each dimension,
where n is the number of input channels (input tables) in the transform. The dimension corresponding to
the first input channel varies least rapidly and the dimension corresponding to the last input channel varies
most rapidly. Each grid point value is an m-byte array, where m is the number of output channels. The first
sequential byte of the entry contains the function value for the first output function, the second sequential
byte of the entry contains the function value for the second output function, and so on until all the output
functions have been supplied. Each byte in the CLUT is appropriately normalized to the range 0 - 255. The
equation for computing the byte size of the CLUT is:
(20)
e00 e01 e02
e10 e11 e12
e20 e21 e22
X'
Y'
Z'
e00 e01 e02
e10 e11 e12
e20 e21 e22
X
Y
Z
=
CLUTSize
GridPointsInputChannels
OutputChannels
•
=

File Format for Color Profiles
© 2001 ICC
– 50 –
Spec ICC.1:2001-04
The output tables are arrays of 8-bit unsigned values. Each output table consists of 256 one-byte integers.
Each output table entry is appropriately normalized to the range 0 - 255. The outputTable is of size
(OutputChannels * 256) bytes.  When stored in this tag, the one-dimensional lookup tables are assumed to
be packed one after another in the order described in the following paragraph.
When using this type, it is necessary to assign each color space component to an input and output chan-
nel. The following table shows these assignments. The channels are numbered according to the order in
which their table occurs. Note that additional color spaces can be added simply by defining the signature,
channel assignments, and creating the tables.
6.5.9  measurementType
The measurementType information refers only to the internal profile data and is meant to provide profile
makers an alternative to the default measurement specifications. 
Table 50 — lut8Type channel encodings
Color Space
Channel 1
Channel 2
Channel 3
Channel 4
‘XYZ ’
X
Y
Z
‘Lab ’
L
a
b
‘Luv ’
L
u
v
‘Yxy ’
Y
x
y
‘YCbr’
Y
Cb
Cr
‘RGB ’
R
G
B
‘GRAY’
K
‘HSV ’
H
S
V
‘HLS ’
H
L
S
‘CMYK’
C
M
Y
K
‘CMY ’
C
M
Y
‘2CLR’
Ch. 1
Ch. 2
‘3CLR’
Ch. 1
Ch. 2
Ch. 3
‘4CLR’
Ch. 1
Ch. 2
Ch. 3
Ch. 4
Table 51 — measurementType structure
Byte 
Offset
Content
Encoded as...
0..3
‘meas’ (6D656173h) type signature
4..7
reserved, must be set to 0
8..11
encoded value for standard observer
see below
12..23
XYZ tristimulus values for measurement backing
XYZNumber
24..27
encoded value for measurement geometry
see below
28..31
encoded value for measurement flare
see below
32..35
encoded value for standard illuminant
see below