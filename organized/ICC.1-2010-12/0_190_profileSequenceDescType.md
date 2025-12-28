# 0.190 profileSequenceDescType 

The order of the parameters in the tag data, Table 64, follows the left-to-right order of the parameters in 
Table 65. 
The domain and range of each function shall be [0,0 1,0]. Any function value outside the range shall be 
clipped to the range of the function. When unsigned integer data is supplied as input, it shall be converted to 
the domain by dividing it by a factor of (2N)−1, where N is the number of bits used to represent the input data. 
When unsigned integer data is required as output, it shall be converted from the range by multiplying it by a 
factor of (2M)−1, where M is the number of bits used to represent the output data. 
If the input is PCSXYZ, the PCSXYZ X, Y, or Z value 1+ (32 767/32 768) shall be mapped to the function input 
value 1,0. If the output is PCSXYZ, the function output value 1,0 shall be mapped to the PCSXYZ X, Y, or Z 
value 1+(32 767/32 768). 
NOTE  
The parameters selected for a parametric curve can result in complex or undefined values for the input range 
used. This can occur, for example, if d < −b/a. In such cases the behaviour of the curve is undefined. 
10.17 profileSequenceDescType 
This type is an array of structures, each of which contains information from the header fields and tags from the 
original profiles which were combined to create the final profile. The order of the structures is the order in 
which the profiles were combined and includes a structure for the final profile. This provides a description of 
the profile sequence from source to destination, typically used with the DeviceLink profile. 
When used the byte assignment and structure shall be as given in Table 66. 
Table 66 — profileSequenceDescType structure 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘pseq’ (70736571h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to 11 

Count value specifying number of description structures in the array 
12 to end 
Variable 
Count profile description structures, see Table 67 
 
Each profile description structure has the format shown in Table 67. 
Table 67 — Profile description structure 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

Device manufacturer signature (from corresponding profile’s header) 
4 to 7 

Device model signature (from corresponding profile’s header) 
8 to 15 

Device attributes (from corresponding profile’s header) 
16 to 19 

Device technology information such as CRT, dye sublimation, etc. (corresponding to 
profile’s technology signature) 
20 to m 
Variable 
Displayable description of device manufacturer (profile’s deviceMfgDescTag) 
m+1 to n 
Variable 
Displayable description of device model (profile’s deviceModelDescTag) 
 
If the deviceMfgDescTag and/or deviceModelDescTag is not present in a component profile, then a 
“placeholder” tag should be inserted. This tag should have a 0 in the number of names field in the 
multiLocalizedUnicodeType structure with no name record or strings.

Also note that the entire tag, including the tag type, should be stored. 
If the technologyTag is not present, bytes 16 to 19 should be 00000000h. 
10.18 profileSequenceIdentifierType 
10.18.1 General 
This type is an array of structures, each of which contains information for identification of a profile used in a 
sequence. 
When used, the byte assignment and encoding shall be as given in Table 68. 
Table 68 — profileSequenceIdentifierType structure 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘psid’ (70736964h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Count (n), specifying number of structures in the array 
uInt32Number 
12 to 11+8n 
8n 
Positions table for profile identifiers 
positionNumber[…] 
12+8n to end 
 
Profile identifier structures, see Table 69 
 
 
The offsets stored in the positions table shall be relative to the start of the tag. 
It is permitted for profile identifier structures to be shared. So it is possible that a positionNumber in the 
positions table is identical to another positionNumber in the positions table. 
Each profile identifier structure shall start on a 4-byte boundary. To achieve this, each structure shall be 
followed by up to three 00h pad bytes as needed. 
Each profile identifier structure has the format shown in Table 69. 
Table 69 — Profile identifier structure 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 15 

Profile ID (see below) 
See 7.2.18 
16 to end 
variable 
Profile Description (see below) 
multiLocalizedUnicodeType 
 
10.18.2 Profile ID 
If a profile contains a Profile ID in the Profile Header, it shall be used in the Profile Identifier structure. If a 
profile does not contain a Profile ID in the Profile Header, either an all-zero Profile ID or a computed Profile ID 
shall be used in the Profile Identifier structure. 
10.18.3 Profile Description 
For profiles conforming to ICC Profile Specification ICC.1:2001-12 (ICC V4.0.0) and later, the entire 
multiLocalizedUnicodeType contents of the Profile Description Tag shall be included in the Profile Identifier 
structure. For profiles conforming to ICC Profile Specification ICC.1:2001-04 (ICC V2.4.0) and earlier, the