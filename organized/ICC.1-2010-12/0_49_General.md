# 0.49  General 

Profile requirements 
7.1 General 
7.1.1 
An ICC profile shall include the following elements, in the order shown, as a single file: 
a) 
a 128-byte profile header as defined in 7.2; 
b) 
a profile tag table as defined in 7.3; 
c) 
a profile tagged element data as defined in 7.4. 
This is illustrated in Figure 6. 
 
 
Figure 6 — Profile structure 
7.1.2 
The required tags for each profile type are tabulated in Clause 8. The definition of all publicly available 
tags and their signatures is contained in Clause 9 along with the permitted tag types for each tag. Tag types 
are defined in Clause 10.

Within the profile structure: 
a) 
all profile data shall be encoded as big-endian; 
b) 
the first set of tagged element data shall immediately follow the tag table; 
c) 
all tagged element data, including the last, shall be padded by no more than three following pad bytes to 
reach a 4-byte boundary; 
d) 
all pad bytes shall be NULL (as defined in ISO/IEC 646, character 0/0). 
NOTE 1 
This implies that the length is required to be a multiple of four. 
NOTE 2 
The above restrictions result in two key benefits. First, the likelihood of two profiles which contain the same tag 
data, yet have different checksum values, is reduced. Second, all profiles are reduced to a minimum size. 
7.2 Profile header 
7.2.1 General requirements 
The profile header provides the necessary information to allow a receiving system to properly search and sort 
ICC profiles. The profile header is 128 bytes in length and contains 18 fields. Table 17 gives the byte position, 
field length, and content of each element in the profile header. The encoding of the field contents shall be as 
defined in 7.2.2 to 7.2.19. 
NOTE 1 
Having a fixed length header allows for performance enhancements in profile searching and sorting 
applications. 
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

Profile flags to indicate various options for the CMM such as 
distributed processing and caching options 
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