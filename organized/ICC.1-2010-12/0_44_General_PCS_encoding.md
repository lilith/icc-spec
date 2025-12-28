# 0.44  General PCS encoding 

Table 10 — PRMG “primary and secondary” colours 
Colour 
coordinate 
Red 
Yellow 
Green 
Cyan 
Blue 
Magenta 
*
ab
L
 

*
ab
C
 

hab 

6.3.3.4 
Perceptual intent reference medium viewing conditions 
The reference viewing environment shall be based on standard viewing condition P2, as specified for graphic 
arts and photography in ISO 3664, but extended to include an “average” surround, i.e. the illumination of the 
image shall be assumed to be similar to the illumination of the rest of the environment. The surfaces 
immediately surrounding the image shall be assumed to be a uniform matt grey with a reflectance of 20 %. 
The reference viewing environment shall also be assumed to have a level of viewing flare of 0,007 5 (3/4 %) 
of the luminance of the reference medium in the reference viewing environment (1,06 cd/m2). If the actual 
viewing environment differs from the reference viewing environment perceptual transforms shall be used to 
compensate for the difference in viewing environments. 
NOTE 
ISO 3664 describes the appropriate illumination level for practical appraisal of prints as 500 lx (P2), which is 
specified to be typical of the level found in actual home and office viewing environments. This was deemed to be most 
appropriate for the reference viewing environment. 
6.3.4 Colour space encodings for the PCS 
6.3.4.1 
General 
The colorimetric data defined in 6.3.2 and 6.3.3 may be specified either as PCSXYZ or PCSLAB data. When 
specified as PCSXYZ data they shall be encoded using 16 bits per component while when specified as 
PCSLAB data they shall be encoded as either 8 bits per component or 16 bits per component. Additionally, 
within the context of DToBx and BToDx tags PCSXYZ or PCSLAB data shall be encoded using 
float32Number values that directly express PCSXYZ or PCSLAB colorimetry. 
When converting from float32Number-based to integer-based encoding, component-wise clipping shall be 
applied if the floating-point value is outside the range that can be encoded as integers. 
NOTE 1 
These alternative methods are provided in order to satisfy conflicting requirements for accuracy and storage 
space. The profile header specifies which encoding method has been used. While supporting multiple encodings 
increases the complexity of colour management, it provides flexibility in addressing different user requirements such as 
colour accuracy and memory footprint. 
NOTE 2 
It is important to understand that the PCS encodings do not represent a quantization of the connection space. 
The purpose of the encodings is to allow points within the space to be specified. Since the processing models benefit from 
interpolation between table entries, the interpolated AToB results need to be used as the inputs to the BToA transforms. 
The AToB results are not rounded to the nearest encoding value. (AToB and BToA transforms are defined in 10.10 and 
10.11) 
6.3.4.2 
General PCS encoding 
For the 16-bit integer based PCSXYZ encoding, each component (PCSXYZ X, PCSXYZ Y, and PCSXYZ Z) is 
encoded as a u1Fixed15Number. This encoding was chosen to allow for PCSXYZ values that have an X or Z 
greater than 1,0. 
For the XYZNumber based PCSXYZ encoding, each component (PCSXYZ X, PCSXYZ Y, and PCSXYZ Z) is 
encoded as a s15Fixed16Number. For the float32Number-based PCS encodings the actual PCSXYZ or 
PCSLAB values are directly encoded. The relationship between PCSXYZ encodings is shown in Table 11.

Table 11 — PCSXYZ X, Y or Z encoding 
Value (X, Y or Z) 
u1Fixed15Number 
s15Fixed16Number 
float32Number 
0,0 
0000h 
00000000h 
0,0 
1,0 
8000h 
00010000h 
1,0 
1,0 + (32 767,0 / 32 768,0) 
FFFFh 
0001FFFEh 
1,999 969 482 421 875 
NOTE 
1,999 969 482 421 875 is 1,0 + 32 767,0 / 32 768,0 expressed as a float32Number. 
 
For the PCSLAB encodings, the PCSLAB L* values have a different encoding than the PCSLAB a* and 
PCSLAB b* values. The PCSLAB L* encoding is shown in Table 12. 
Table 12 — PCSLAB L* encoding 
Value (PCSLAB L*) 
uInt8Number 
uInt16Number 
float32Number 

00h 
0000h 
0,0 
100,0 
FFh 
FFFFh 
100,0 
 
The PCSLAB a* and PCSLAB b* encoding is shown in Table 13. 
Table 13 — PCSLAB a* or PCSLAB b* encoding 
Value (PCSLAB a* or PCSLAB b*) 
uInt8Number 
uInt16Number 
float32Number 
−128,0 
00h 
0000h 
−128,0 

80h 
8080h 
0,0 
127,0 
FFh 
FFFFh 
127,0 
 
NOTE 1 
The integer encoding is not “two’s complement” encoding, but a linear scaling after an offset of 128. This 
encoding was chosen to prevent discontinuities in CLUTs when going from negative to positive values. 
NOTE 2 
It is possible to convert between the 8-bit and 16-bit encodings by multiplying or dividing by 257. (See A.4.) 
NOTE 3 
Both the lut16Type and the namedColor2Type tag types (and only those tag types) use a legacy 16-bit 
encoding of PCSLAB L*, PCSLAB a* and PCSLAB b* which is retained for backwards compatibility with an earlier profile 
version (version 2). To avoid confusion this encoding is specified in 10.8 “lut16Type”. 
6.3.4.3 
PCS encodings for white and black 
In transforms for the media-relative colorimetric, perceptual, and saturation rendering intents (all intents other 
than ICC-absolute colorimetric), the white point of the medium is represented in PCSXYZ and PCSLAB 
formats as shown in Table 14. 
NOTE 
For the perceptual intent, the medium is the perceptual reference medium. 
Table 14 — Encodings of PCS white point 
Component 
Value 
8-bit encoding 
16-bit encoding 
PCSLAB L* 

FFh 
FFFFh 
PCSLAB a* 

80h 
8080h 
PCSLAB b* 

80h 
8080h 
PCSXYZ X 
0,964 2 
— 
7B6Bh 
PCSXYZ Y 
1,000 0 
— 
8000h 
PCSXYZ Z 
0,824 9 
— 
6996h