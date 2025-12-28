# 6.5.9 measurementType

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

File Format for Color Profiles
© 2001 ICC
– 51 –
Spec ICC.1:2001-04
The encoding for the standard observer field is such that:
The encoding for the measurement geometry field is such that:
The encoding for the measurement flare value is shown below and is equivalent to the basic numeric type
u16Fixed16Number in 5.3.4.
The encoding for the standard illuminant field is such that:
Table 52 — Standard observer encodings
Standard Observer
Encoded Value
unknown
00000000h
1931 2 degree Observer
00000001h
1964 10 degree Observer
00000002h
Table 53 — Measurement geometry encodings
Geometry
Encoded Value
unknown
00000000h
0/45 or 45/0
00000001h
0/d or d/0
00000002h
Table 54 — Measurement flare encodings
Flare
Encoded Value
0 (0%)
00000000h
1.0 (or 100%)
00010000h
Table 55 — Standard illuminant encodings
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

File Format for Color Profiles
© 2001 ICC
– 52 –
Spec ICC.1:2001-04
6.5.10  namedColorType
NOTE: This type is obsolete, and should not be used in new profiles.  Use namedColor2Type instead.
The namedColorType is a count value and array of structures that provide color coordinates for 7-bit ASCII
color names. This provides users the ability to create a logo color dictionary between a named color set
and a space color specification. The color space is identified by the “color space of data” field of the profile
header. In order to maintain maximum portability it is strongly recommended that special characters of the
7-bit ASCII set not be used. 
6.5.11  namedColor2Type
The namedColor2Type is a count value and array of structures that provide color coordinates for 7-bit
ASCII color names.  For each named color, a PCS and optional device representation of the color are
given.  Both representations are 16-bit values.  The device representation corresponds to the header’s
“color space of data” field.  This representation should be consistent with the “number of device compo-
nents” field in the namedColor2Type.  If this field is 0, device coordinates are not provided.  The PCS rep-
resentation corresponds to the header’s PCS field.  The PCS representation is always provided.  Color
names are fixed-length, 32-byte fields including null termination.  In order to maintain maximum portability,
it is strongly recommended that special characters of the 7-bit ASCII set not be used.
Table 56 — namedColorType encoding
Byte Offset
Content
Encoded as...
0..3
‘ncol’ (6E636F6Ch) type signature
4..7
reserved, must be set to 0
8..11
vendor specific flag (least-significant 16 bits 
reserved for ICC use)
12..15
count of named colors
uInt32Number
16..t
prefix for each color name (maximum of 32 
bytes) 7-bit ASCII, null terminated
t+1..u
suffix for each color name (maximum of 32 
bytes) 7-bit ASCII, null terminated
u+1..v
first color root name (maximum of 32 bytes) 
7-bit ASCII, null terminated
v+1..w
first name’s color  coordinates. Color space of 
data
w+1..x
second color root name (maximum of 32 bytes) 
7-bit ASCII, null terminated
x+1..y
second name’s color coordinates. Color space 
of data
y+1..z
the remaining count-2 name structures as 
described in the first two name structures 
(assuming count > 2)