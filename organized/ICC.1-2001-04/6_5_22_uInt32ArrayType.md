# 6.5.22 uInt32ArrayType

File Format for Color Profiles
© 2001 ICC
– 62 –
Spec ICC.1:2001-04
6.5.21  uInt16ArrayType
This type represents an array of generic 2-byte/16-bit quantity. The number of values is determined from
the size of the tag.
6.5.22  uInt32ArrayType
This type represents an array of generic 4-byte/32-bit quantity. The number of values is determined from
the size of the tag.
6.5.23  uInt64ArrayType
This type represents an array of generic 8-byte/64-bit quantity. The number of values is determined from
the size of the tag.
Table 73 — uInt16ArrayType encoding
Byte 
Offset
Content
0..3
‘ui16’ (75693136h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 16-bit integers
Table 74 — uInt32ArrayType encoding
Byte 
Offset
Content
0..3
‘ui32’ (75693332h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 32-bit integers
Table 75 — uInt64ArrayType encoding
Byte 
Offset
Content
0..3
‘ui64’ (75693634h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 64-bit integers