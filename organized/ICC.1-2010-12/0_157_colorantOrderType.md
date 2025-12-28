# 0.157  colorantOrderType 

When using this type, it is necessary to assign each colour component to a device channel. Table 38 
“lut16Type channel encodings” shows these assignments. 
The encoding for byte positions 10 and 11 is shown in Table 31. If the value is 0001h to 0004h, the number of 
channels shall be three and the phosphor chromaticities in byte positions 12 to 35 shall match those listed in 
the appropriate row of Table 31. 
Table 31 — Colorant and phosphor encoding 
Phosphor or colorant 
type as defined in: 
Encoded 
value 
Channel 1 
(x, y) 
Channel 2 
(x, y) 
Channel 3 
(x, y) 
Unknown 
0000h 
Any 
Any 
Any 
ITU-R BT.709-2 
0001h 
(0,640,  0,330) 
(0,300,  0,600) 
(0,150,  0,060) 
SMPTE RP145 
0002h 
(0,630,  0,340) 
(0,310,  0,595) 
(0,155,  0,070) 
EBU Tech. 3213-E 
0003h 
(0,640  0,330) 
(0,290,  0,600) 
(0,150,  0,060) 
P22 
0004h 
(0,625,  0,340) 
(0,280,  0,605) 
(0,155,  0,070) 
 
When the encoded value in byte position 10 and 11 is 0000h, the actual set of chromaticity values shall be 
described. 
10.3 colorantOrderType 
This is an optional tag which specifies the laydown order in which colorants will be printed on an n-colorant 
device. The laydown order may be the same as the channel generation order listed in the colorantTableTag or 
the channel order of a colour encoding type such as CMYK, in which case this tag is not needed. When this is 
not the case (for example, ink-towers sometimes use the order KCMY), this tag may be used to specify the 
laydown order of the colorants. When used the byte assignments shall be as given in Table 32. 
Table 32 — colorantOrderType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘clro’ (636c726fh) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Count of colorants (n) 
uInt32Number 

Number of the colorant to be printed first. 
uInt8Number 
13 to 
(11+n) 
n−1 
The remaining n−1 colorants are described in a manner 
consistent with the first colorant 
uInt8Number 
 
The size of the array is the same as the number of colorants. The first position in the array contains the 
number of the first colorant to be laid down, the second position contains the number of the second colorant to 
be laid down, and so on, until all colorants are listed. 
When this tag is used, the “count of colorants” shall be in agreement with the data colour space signature of 
7.2.6. 
10.4 colorantTableType 
The purpose of this tag is to identify the colorants used in the profile by a unique name and set of PCSXYZ or 
PCSLAB values to give the colorant an unambiguous value. The first colorant listed is the colorant of the first 
device channel of a LUT tag. The second colorant listed is the colorant of the second device channel of a LUT 
tag, and so on. When used the byte assignment shall be as given in Table 33.