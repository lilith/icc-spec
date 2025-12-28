# 0.187  Future Expansion elements 

When used, the byte assignment and encoding for the CLUT shall be as given in Table 60. 
Table 60 — CLUT element encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘clut’ (636C7574h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to 27 

Number of grid points in each dimension. Only the first p entries 
are used, where p is the number of input channels. Unused 
entries shall be set to 00h. 
uInt8Number 
28 to end 
See 
Equation (22) 
CLUT data points (arranged as described in the text) 
float32Number[…] 
 
The input range for the CLUT is 0,0 to 1,0. For any input value outside this range, the nearest range limit 
value shall be the input value. The range of the Output Channels is the range of values that can be 
represented as float32Number. 
If the number of grid points in a particular dimension of the CLUT is two, the data for those points shall be set 
so that the correct results are obtained when linear interpolation is used to generate intermediate values. 
CLUT elements require a minimum of two grid points for each dimension. 
10.14.2.5 Future Expansion elements 
The ‘bACS’ and ‘eACS’ element types are provided as placeholders for future expansion. If present, these 
elements shall be considered as pass through elements with no modification of channel data. Their encoding 
shall be as shown in Table 61 and 62. 
Table 61 — bACS element encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘bACS‘ (62414353h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to 15 

Signature 
 
 
Table 62 — eACS element encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘eACS‘ (65414353h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to 15 

Signature

For both the ‘bACS’ and ‘eACS’ element types the number of input channels (p) shall be the same as the 
number of output channels (q). 
10.15 namedColor2Type 
The namedColor2Type is a count value and array of structures that provide colour coordinates for 7-bit ASCII 
colour names. For each named colour, a PCS and optional device representation of the colour are given. Both 
representations are 16-bit values and PCS values shall be relative colorimetric. The device representation 
corresponds to the header’s “data colour space” field. This representation should be consistent with the 
“number of device coordinates” field in the namedColor2Type. If this field is 0, device coordinates are not 
provided. The PCS representation corresponds to the header’s PCS field. The PCS representation is always 
provided. Colour names are fixed-length, 32-byte fields including null termination. In order to maintain 
maximum portability, it is strongly recommended that special characters of the 7-bit ASCII set not be used. 
When used the byte assignment and encoding shall be as given in Table 63. 
Table 63 — namedColor2Type encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘ncl2’ (6E636C32h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Vendor specific flag (least-significant 16 bits reserved 
for ICC use) 
 
12 to 15 

Count of named colours (n) 
uInt32Number 
16 to 19 

Number of device coordinates (m) for each named 
colour 
uInt32Number 
20 to 51 

Prefix for each colour name (32-byte field including 
null termination) 
7-bit ASCII 
52 to 83 

Suffix for each colour name (32-byte field including 
null termination) 
7-bit ASCII 
84 to 115 

First colour root name (32-byte field including null 
termination) 
7-bit ASCII 
116 to 121 

First named colour’s PCS coordinates. The encoding 
is the same as the encodings for the PCS colour 
spaces as described in 6.3.4.2 and 10.8. Only 
PCSXYZ and legacy 16-bit PCSLAB encodings are 
permitted. PCS values shall be relative colorimetric. 
uInt16Number [3] 
122 to 121+(2m) 
2m  
First named colour’s device coordinates. For each 
coordinate, 0000h represents the minimum value for 
the device coordinate and FFFFh represents the 
maximum value for the device coordinate. The 
number of coordinates is given by the “number of 
device coordinates” field. If the “number of device 
coordinates” field is 0, this field is not given. 
uInt16Number [...] 
122+(2m) to end 
(n−1) (38+2m) 
If n > 1 the remaining n−1 colours are described in a 
manner consistent with the first named colour, see 
byte offsets 84 to 121+(2m). 
 
 
For colour values that are in PCSLAB, this tag uses the legacy 16-bit PCSLAB encoding defined in 10.8 
(Tables 39 and 40), not the 16-bit PCSLAB encoding that is defined in 6.3.4.2 (Tables 12 and 13). This 
encoding is retained for backwards compatibility with profile version 2. The PCSLAB L* values have a different 
encoding than the PCSLAB a* and PCSLAB b* values. The 16-bit PCSLAB L* encoding shall be as shown in 
Table 39 and the PCSLAB a* and PCSLAB b* 16-bit encoding shall be as shown in Table 40. Note that though