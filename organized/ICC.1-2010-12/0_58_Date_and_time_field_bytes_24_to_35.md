# 0.58  Date and time field (bytes 24 to 35) 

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

7.2.9 Profile file signature field (bytes 36 to 39) 
The profile file signature field shall contain the value “acsp” (61637379h) as a profile file signature. 
7.2.10 Primary platform field (bytes 40 to 43) 
This field may be used to identify the primary platform/operating system framework for which the profile was 
created. The primary platforms that have been identified, and the signatures that shall be used are shown in 
Table 20. If there is no primary platform identified, this field shall be set to zero (00000000h). 
Table 20 — Primary platforms 
Primary platform 
Signature 
Hex encoding 
Apple Computer, Inc. 
‘APPL’ 
4150504Ch 
Microsoft Corporation 
‘MSFT’ 
4D534654h 
Silicon Graphics, Inc. 
‘SGI ’ 
53474920h 
Sun Microsystems, Inc. 
‘SUNW’ 
53554E57h 
 
7.2.11 Profile flags field (bytes 44 to 47) 
The profile flags field shall contain flags to indicate various hints for the CMM such as distributed processing 
and caching options. The least-significant 16 bits are reserved for the ICC. Flags in bit positions 0 and 1 shall 
be used as indicated in Table 21. Annex B describes embedding device profiles within EPS, TIFF, JFIF and 
GIF image files. 
Table 21 — Profile flags 
Bit 
position 
Field length 
bits 
Field contents 

Embedded profile (0 if not embedded, 1 if embedded in file) 

Profile cannot be used independently of the embedded colour data 
(set to 1 if true, 0 if false) 
 
7.2.12 Device manufacturer field (bytes 48 to 51) 
This field may be used to identify a device manufacturer. If used the signature shall match the signature 
contained in the appropriate section of the ICC signature registry found at www.color.org (see Clause 5). If not 
used this field shall be set to zero (00000000h). 
7.2.13 Device model field (bytes 52 to 55) 
This field may be used to identify a device model. If used the signature shall match the signature contained in 
the appropriate section of the ICC signature registry found at www.color.org (see Clause 5). If not used this 
field shall be set to zero (00000000h). 
7.2.14 Device attributes field (bytes 56 to 63) 
The device attributes field shall contain flags used to identify attributes unique to the particular device setup 
for which the profile is applicable. The least-significant 32 bits of this 64-bit value are defined by the ICC. Bit 
usage shall be used as shown in Table 22.