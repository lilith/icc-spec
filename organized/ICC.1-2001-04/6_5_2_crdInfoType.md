# 6.5.2 crdInfoType

File Format for Color Profiles
© 2001 ICC
– 40 –
Spec ICC.1:2001-04
The encoding for the phosphor or colorant type field is such that:.
When the encoded value is 0000h, the actual set of chromaticity values shall be described. Otherwise, the
chromaticity values shall match the table values for the given phosphor type.
6.5.2  crdInfoType
This type contains the PostScript product name to which this profile corresponds and the names of the
companion CRDs.  Recall that a single profile can generate multiple CRDs.
If a companion CRD is not available for a given profile, then the character count field is zero and there is
no string.
Table 35 — Phosphor or colorant encoding
Phosphor or
Colorant Type
Encoded
Value
Channel 1 x,y
Channel 2 x,y
Channel 3 x,y
unknown
0000h
any
any
any
ITU-R BT.709
0001h
(0.640, 0.330)
(0.300, 0.600) 
(0.150, 0.060)
SMPTE RP145-1994
0002h
(0.630, 0.340)
(0.310, 0.595)
(0.155, 0.070)
EBU Tech.3213-E
0003h
(0.64 0.33)
(0.29, 0.60)
(0.15, 0.06)
P22
0004h
(0.625, 0.340)
(0.280, 0.605)
(0.155, 0.070)
Table 36 — crdInfoType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘crdi’ (63726469h) type signature
4..7
reserved, must be set to 0
8..11
PostScript product name character count, including termi-
nating null
uInt32Number
12..m-1
PostScript product name string
7-bit ASCII
m..m+3
Rendering intent 0 CRD character count, including termi-
nating null
uInt32Number
m+4
..n-1
Rendering intent 0 CRD name string
7-bit ASCII
n..n+3
Rendering intent 1 CRD character count, including termi-
nating null
uInt32Number
n+4..p-1
Rendering intent 1 CRD name string
7-bit ASCII
p..p+3
Rendering intent 2 CRD character count, including termi-
nating null
uInt32Number
p+4..q-1
Rendering intent 2 CRD name string 
7-bit ASCII
q..q+3
Rendering intent 3 CRD character count, including termi-
nating null
uInt32Number
q+4..r
Rendering intent 3 CRD name string
7-bit ASCII

File Format for Color Profiles
© 2001 ICC
– 41 –
Spec ICC.1:2001-04
See C.1 for more information.
Note: It has been found that crdInfoType can contain misaligned data (see 4.1 for the definition of
“aligned”).  Because the CRD character counts immediately follow variable-length ASCII strings, their
alignment is not correct when the length of any of the preceding strings is not a multiple of four.  Profile
reading and writing software must be written carefully in order to handle these alignment problems.
6.5.3  curveType
The curveType contains a 4-byte count value and a one-dimensional table of 2-byte values. The byte
stream is given below.
The count value specifies the number of entries in the curve table except as follows:
when count is 0, then a linear response (slope equal to 1.0) is assumed, 
when count is 1, then the data entry is interpreted as a simple gamma value encoded as a
u8Fixed8Number.  Gamma is interpreted canonically and not as an inverse.
Otherwise, the 16-bit unsigned integers in the range 0 to 65535 linearly map to curve values in the interval
[0.0, 1.0].
6.5.4  dataType
The dataType is a simple data structure that contains either 7-bit ASCII or binary data, i.e. textType data or
transparent 8-bit bytes. The length of the string is obtained by subtracting 12 from the element size portion
of the tag itself. If this type is used for ASCII data, it must be terminated with a 00h byte.
Table 37 — curveType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘curv’ (63757276h) type signature
4..7
reserved, must be set to 0
8..11
count value specifying number of entries that follow
uInt32Number
12..end
actual curve values starting with the zeroth entry and 
ending with the entry count-1.
uInt16Number[]
Table 38 — dataType encoding
Byte 
Offset
Content
0..3
‘data’ (64617461h) type signature
4..7
reserved, must be set to 0
8..11
data flag, 00000000h represents ASCII data, 00000001h represents binary data, 
other values are reserved for future use
12..end
a string of (element size - 12) ASCII characters or (element size - 12) bytes