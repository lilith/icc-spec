# 6.5.10 namedColorType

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