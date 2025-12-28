# 7.2.1 General requirements

The profile header provides the necessary information to allow a receiving system to properly search and sort 
ICC profiles. The profile header is 128 bytes in length and contains 18 fields. Table 17 gives the byte position, 
field length, and content of each element in the profile header. The encoding of the field contents shall be as 
defined in 7.2.2 to 7.2.19. 
NOTE 1 
Having a fixed length header allows for performance enhancements in profile searching and sorting applications. 
NOTE 2 
For ColorSpace and Abstract profiles (see 8.7 and 8.8) some of these fields are not relevant and can be set to 
zero. 
Table 17 — Profile header fields 
Byte 
position 
Field length 
bytes 
Field contents 
Encoded as 
0 to 3 

Profile size 
Ulnt32Number 
4 to 7 

Preferred CMM type 
See 7.2.3 
8 to 11 

Profile version number 
See 7.2.4 
12 to 15 

Profile/Device class 
See 7.2.5 
16 to 19 

Colour space of data (possibly a derived space) 
See 7.2.6 
20 to 23 

PCS 
See 7.2.7 
24 to 35 

Date and time this profile was first created 
dateTimeNumber 
36 to 39 

‘acsp’ (61637370h) profile file signature 
See 7.2.9 
40 to 43 

Primary platform signature  
See 7.2.10 
44 to 47 

Profile flags to indicate various options for the CMM such as distributed 
processing and caching options 
See 7.2.11 
48 to 51 

Device manufacturer of the device for which this profile is created 
See 7.2.12 
52 to 55 

Device model of the device for which this profile is created 
See 7.2.13 
56 to 63 

Device attributes unique to the particular device setup such as media 
type 
See 7.2.14 
64 to 67 

Rendering Intent 
See 7.2.15 
68 to 79 

The nCIEXYZ values of the illuminant of the PCS 
XYZNumber 
80 to 83 

Profile creator signature 
See 7.2.17 
84 to 99 

Profile ID 
See 7.2.18 
100 to 127 

Bytes reserved for future expansion and shall be set to zero (00h)