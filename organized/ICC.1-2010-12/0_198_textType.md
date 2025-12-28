# 0.198  textType 

10.20 s15Fixed16ArrayType 
This type represents an array of generic 4-byte (32-bit) fixed point quantity. The number of values is 
determined from the size of the tag. 
When used the byte assignment and encoding shall be as given in Table 73. 
Table 73 — s15Fixed16ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘sf32’ (73663332h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of s15Fixed16Number values 
 
10.21 signatureType 
The signatureType contains a 4-byte sequence, such as those defined in Table 22. Sequences of less than 
four characters are padded at the end with spaces, 20h. Typically this type is used for registered tags that can 
be displayed on many development systems as a sequence of four characters.  
When used the byte assignment and encoding shall be as given in Table 74. 
Table 74 — signatureType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘sig ’ (73696720h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to 11 

4-byte signature 
 
10.22 textType 
The textType is a simple text structure that contains a 7-bit ASCII text string. The length of the string is 
obtained by subtracting 8 from the element size portion of the tag itself. This string shall be terminated with a 
00h byte. 
When used the byte assignment and encoding shall be as given in Table 75. 
Table 75 — textType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘text’ (74657874h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
A string of (element size 8) 7-bit ASCII characters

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