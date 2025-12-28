# 0.51  General requirements 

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

7.2.2 Profile size field (bytes 0 to 3) 
The value in the profile size field shall be the exact size obtained by combining the profile header, the tag 
table, and the tagged element data, including the pad bytes for the last tag. It shall be encoded as a 
ulnt32Number. 
7.2.3 Preferred CMM type field (bytes 4 to 7) 
This field may be used to identify the preferred CMM to be used. If used, it shall match a CMM type signature 
registered in the ICC registry (see Clause 5). If no preferred CMM is identified, this field shall be set to zero 
(00000000h). 
7.2.4 Profile version field (bytes 8 to 11) 
The profile version with which the profile is compliant shall be encoded as binary-coded decimal in the profile 
version field. The first byte (byte 8) shall identify the major version and byte 9 shall identify the minor version 
and bug fix version in each 4-bit half of the byte. Bytes 10 and 11 are reserved and shall be set to zero. The 
major and minor versions are set by the International Color Consortium. The profile version number consistent 
with this 
 is “4.3.0.0” (encoded as 04300000h). 
ICC specification
NOTE 
A major version number change occurs only when changes made to the specification require that both CMMs 
and profile generating software be upgraded in order to correctly use or produce profiles conforming to the revised 
specification. A minor version number change will occur when profiles conforming to the revised specification can be 
processed by existing CMMs. For example, adding a required tag would require a major revision to the specification, 
whereas adding an optional tag would only require a minor revision. 
7.2.5 Profile/device class field (bytes 12 to15) 
This field shall contain one of the profile class signatures shown in Table 18. 
There are three basic classes of device profiles, which are Input, Display and Output. In addition to the three 
basic device profile classes, four additional colour processing profiles are defined. These profiles provide a 
standard implementation for use by the CMM in general colour processing, or for the convenience of CMMs 
which may use these types to store calculated transforms. These four additional profile classes are 
DeviceLink, ColorSpace, Abstract and NamedColor. 
Table 18 — Profile classes 
Profile class 
Signature 
Hex encoding 
Input device profile 
‘scnr’ 
73636E72h 
Display device profile 
‘mntr’ 
6D6E7472h 
Output device profile 
‘prtr’ 
70727472h 
DeviceLink profile 
‘link’ 
6C696E6Bh 
ColorSpace profile 
‘spac’ 
73706163h 
Abstract profile 
‘abst’ 
61627374h 
NamedColor profile 
‘nmcl’ 
6E6D636Ch 
 
7.2.6 Data colour space field (bytes 16 to 20) 
This field shall contain the signature of the data colour space expected on the A side (device side) of the 
profile transforms. The names and signatures of the permitted data colour spaces are shown in Table 19. 
Signatures are left justified.