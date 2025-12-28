# 0.191 profileSequenceIdentifierType 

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