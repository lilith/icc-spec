# 7.2.8 Data colour space field (Bytes 16 to 20)

This field shall contain the signature of the data colour space expected on the A side of the profile 
transforms. 
The names and signatures of the permitted data colour spaces shall be as shown in Table 15. 
Table 15 — Data colour space signatures 
Colour space type 
Signature 
Hexadecimal 
encoding 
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

LMS 
‘LMS ‘ 
4C4D5320h 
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
1 colour 
‘1CLR’ 
31434C52h 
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
N channel device data 
Represented as
“nc0001” – “ncFFFF” 
6e630001h – 
6e63FFFFh 
None 

00000000h 
a The signature 'XYZ ' refers to nCIEXYZ or PCSXYZ, depending upon the context.
b The signature 'Lab' refers to CIELAB or PCSLAB, depending upon the context.
NOTE 
Extended “N channel device data” signatures use a 32‐bit binary encoding (see 6.2.1) with a six‐character 
signature representation. 
Channel encoding order shall be associated with the order that channel names are identified in the 
signature (for example given signature ‘RGB’ the channel order shall be channel 1 – R, channel 2 – G, 
channel 3 – B) with the following exceptions: for the signature ‘GRAY’ there is only 1 channel; for the 
signature ‘YCbr’ the channel order shall be channel 1 – Y, channel 2 – Cb, channel 3 – Cr; for xCLR and N 
channel data the order shall be the same as the incoming device channel order. 
For abstract profiles the data colour space signature shall one of the signatures in Table 15. If set to zero 
the spectral PCS signature and spectral range fields shall be used to define the A side of the transform. 
For MultiplexLink and MultiplexVisualization profiles the data colour space signature shall be zero.