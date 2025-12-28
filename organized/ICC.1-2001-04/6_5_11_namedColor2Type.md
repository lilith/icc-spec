# 6.5.11 namedColor2Type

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

File Format for Color Profiles
© 2001 ICC
– 53 –
Spec ICC.1:2001-04
The namedColorType should no longer be used. 
6.5.12  profileSequenceDescType
This type is an array of structures, each of which contains information from the header fields and tags from
the original profiles which were combined to create the final profile. The order of the structures is the order
Table 57 — namedColor2Type encoding
Byte Offset
Content
Encoded as...
0..3
‘ncl2’ (6E636C32h) type signature
4..7
reserved, must be set to 0
8..11
vendor specific flag (least-significant 16 bits 
reserved for ICC use)
12..15
count of named colors
uInt32Number
16..19
number of device coordinates for each named 
color
uInt32Number
20..51
prefix for each color name (32-byte field includ-
ing null termination) 
7-bit ASCII
52..83
suffix for each color name (32-byte field includ-
ing null termination) 
7-bit ASCII
84..115
first color root name (32-byte field including null 
termination) 
7-bit ASCII
116..121
first named color’s PCS coordinates.   The 
encoding is the same as the encodings for the 
PCS color spaces as described in Annex A.  
Only 16-bit L*a*b* and XYZ are allowed.  The 
number of coordinates is consistent with the 
header’s PCS.
uInt16Number[]
122..y
first named color’s device coordinates.  For 
each coordinate, 0000h represents the mini-
mum value for the device coordinate and 
FFFFh represents the maximum value for the 
device coordinate.  The number of coordinates 
is given by the "number of device coordinates" 
field.  If the "number of device coordinates" field 
is 0, this field is not given.
uInt16Number[]
y+1..z
if count > 1 the remaining  count-1 colors are 
described in a manner consistent with the first 
named color.