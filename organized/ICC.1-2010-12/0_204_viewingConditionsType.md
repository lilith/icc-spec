# 0.204 viewingConditionsType 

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

The viewing condition described in this tag is the actual viewing condition assumed for the media for which the 
profile is defined, specified in un-normalized CIEXYZ values. Note that the luminanceTag shall be the same 
as the Y value given in this tag. 
10.29 XYZType 
The XYZType contains an array of three encoded values for PCSXYZ, CIEXYZ, or nCIEXYZ values. The 
number of sets of values is determined from the size of the tag. When used the byte assignment and encoding 
shall be as given in Table 82. Tristimulus values shall be non-negative. The signed encoding allows for 
implementation optimizations by minimizing the number of fixed formats. 
Table 82 — XYZType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘XYZ ’ (58595A20h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to end 
Variable 
An array of PCSXYZ, CIEXYZ, or nCIEXYZ values 
XYZNumber