# 10.20.1 General

This type is an array of structures, each of which contains information for identification of a profile used in a 
sequence. 
When used, the byte assignment and encoding shall be as given in Table 71. 
Table 71 — profileSequenceIdentifierType structure 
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
12 to 118n 
8n 
Positions table for profile identifiers 
positionNumber[]

128n to end 
 
Profile identifier structures, see Table 72 
 
 
The offsets stored in the positions table shall be relative to the start of the tag. 
It is permitted for profile identifier structures to be shared. So it is possible that a positionNumber in the positions 
table is identical to another positionNumber in the positions table. 
Each profile identifier structure shall start on a 4-byte boundary. To achieve this, each structure shall be followed 
by up to three 00h pad bytes as needed. 
Each profile identifier structure has the format shown in Table 72. 
Table 72 — Profile identifier structure 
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