# 0.201  uInt32ArrayType 

10.23 u16Fixed16ArrayType 
This type represents an array of generic 4-byte (32-bit) quantity. The number of values is determined from the 
size of the tag. 
When used the byte assignment and encoding shall be as given in Table 76. 
Table 76 — u16Fixed16ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘uf32’ (75663332h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of u16Fixed16Number values 
 
10.24 uInt16ArrayType 
This type represents an array of generic 2-byte (16-bit) quantity. The number of values is determined from the 
size of the tag. 
When used the byte assignment and encoding shall be as given in Table 77. 
Table 77 — uInt16ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui16’ (75693136h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 16bit integers 
 
10.25 uInt32ArrayType 
This type represents an array of generic 4–byte (32-bit) quantity. The number of values is determined from the 
size of the tag. 
When used the byte assignment and encoding shall be as given in Table 78. 
Table 78 — uInt32ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui32’ (75693332h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 32-bit integers

10.26 uInt64ArrayType 
This type represents an array of generic 8–byte (64-bit) quantity. The number of values is determined from the 
size of the tag. 
When used the byte assignment and encoding shall be as given in Table 79. 
Table 79 — uInt64ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui64’ (75693634h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 64-bit integers 
 
10.27 uInt8ArrayType 
This type represents an array of generic 1–byte (8-bit) quantity. The number of values is determined from the 
size of the tag. 
When used the byte assignment and encoding shall be as given in Table 80. 
Table 80 — uInt8ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui08’ (75693038h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 8-bit integers 
 
10.28 viewingConditionsType 
This type represents a set of viewing condition parameters. When used the byte assignment and encoding 
shall be as given in Table 81. 
Table 81 — viewingConditionsType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘view’ (76696577h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 19 

Un-normalized CIEXYZ values for illuminant (in which Y is in 
cd/m2) 
XYZNumber 
20 to 31 

Un-normalized CIEXYZ values for surround (in which Y is in 
cd/m2) 
XYZNumber 
32 to 35 

Illuminant type 
As described in 
measurementType