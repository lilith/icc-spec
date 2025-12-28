# 0.57  PCS field (bytes 20 to 23) 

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