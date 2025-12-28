# 0.196 s15Fixed16ArrayType 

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