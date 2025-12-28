# 6.5.3 curveType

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