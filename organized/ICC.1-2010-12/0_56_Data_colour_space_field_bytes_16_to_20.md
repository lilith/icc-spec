# 0.56  Data colour space field (bytes 16 to 20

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

Table 19 — Data colour space signatures 
Colour space type 
Signature 
Hex encoding 
nCIEXYZ or PCSXYZa 
‘XYZ ’ 
58595A20h 
CIELAB or PCSLABb 
‘Lab ’ 
4C616220h 
CIELUV 
‘Luv ’ 
4C757620h 
YCbCr 
‘YCbr’ 
59436272h 
CIEYxy 
‘Yxy ’ 
59787920h 
RGB 
‘RGB ’ 
52474220h 
Gray 
‘GRAY’ 
47524159h 
HSV 
‘HSV ’ 
48535620h 
HLS 
‘HLS ’ 
484C5320h 
CMYK 
‘CMYK’ 
434D594Bh 
CMY 
‘CMY ’ 
434D5920h 
2 colour 
‘2CLR’ 
32434C52h 
3 colour (other than those listed above) 
‘3CLR’ 
33434C52h 
4 colour (other than CMYK) 
‘4CLR’ 
34434C52h 
5 colour  
‘5CLR’ 
35434C52h 
6 colour 
‘6CLR’ 
36434C52h 
7 colour 
‘7CLR’ 
37434C52h 
8 colour 
‘8CLR’ 
38434C52h 
9 colour 
‘9CLR’ 
39434C52h 
10 colour 
‘ACLR’ 
41434C52h 
11 colour 
‘BCLR’ 
42434C52h 
12 colour 
‘CCLR’ 
43434C52h 
13 colour 
‘DCLR’ 
44434C52h 
14 colour 
‘ECLR’ 
45434C52h 
15 colour 
‘FCLR’ 
46434C52h 
a 
The signature 'XYZ' refers to nCIEXYZ or PCSXYZ depending upon the context. 
b 
The signature 'Lab' refers to CIELAB or PCSLAB depending upon the context. 
 
7.2.7 PCS field (bytes 20 to 23) 
For all profile classes (see Table 18), other than a DeviceLink profile, the PCS encoding shall be either 
PCSXYZ or PCSLAB and the signature shall be as defined in Table 19. When the profile/device class is a 
DeviceLink profile, the value of the PCS shall be the appropriate data colour space from Table 19. The field 
represents the colour space on the B side (PCS side) of the transform. 
7.2.8 Date and time field (bytes 24 to 35) 
This header field shall contain the date and time that the profile was first created, encoded as a 
dateTimeNumber.