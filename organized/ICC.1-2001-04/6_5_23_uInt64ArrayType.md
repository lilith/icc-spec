# 6.5.23 uInt64ArrayType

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

File Format for Color Profiles
© 2001 ICC
– 63 –
Spec ICC.1:2001-04
6.5.24  uInt8ArrayType
This type represents an array of generic 1-byte/8-bit quantity. The number of values is determined from the
size of the tag.
6.5.25  viewingConditionsType
This type represents a set of viewing condition parameters including: absolute illuminant white point tri-
stimulus values and absolute surround tristimulus values.
6.5.26  XYZType
The XYZType contains an array of three encoded values for the XYZ tristimulus values. The number of
sets of values is determined from the size of the tag. The byte stream is given below. Tristimulus values
must be non-negative.  The signed encoding allows for implementation optimizations by minimizing the
number of fixed formats.
Table 76 — uInt8ArrayType encoding
Byte 
Offset
Content
0..3
‘ui08’ (75693038h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 8-bit integers
Table 77 — viewingConditionsType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘view’ (76696577h) type signature
4..7
reserved, must be set to 0
8..19
absolute XYZ value for illuminant in cd/m2
XYZNumber
20..31
absolute XYZ value for surround in cd/m2
XYZNumber
32..35
illuminant type
as described in 
measurementType
Table 78 — XYZType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘XYZ ’ (58595A20h) type signature
4..7
reserved, must be set to 0
8..end
an array of XYZ numbers
XYZNumber