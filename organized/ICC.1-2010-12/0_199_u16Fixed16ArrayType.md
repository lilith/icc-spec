# 0.199 u16Fixed16ArrayType 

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