# 0.45  PCS encodings for white and black 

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

In transforms for all intents the perfect absorber (a theoretical medium that reflects absolutely no light) is 
represented in PCSXYZ and PCSLAB formats as shown in Table 15. Other reflectance values are mapped 
linearly to PCSXYZ. 
Table 15 — Perfect absorber encodings 
Component 
Value 
8-bit encoding 
16-bit encoding 
PCSLAB L* 
0,0 
00h 
0000h 
PCSLAB a* 
0,0 
80h 
8080h 
PCSLAB b* 
0,0 
80h 
8080h 
PCSXYZ X 
0,0 
— 
0000h 
PCSXYZ Y 
0,0 
— 
0000h 
PCSXYZ Z 
0,0 
— 
0000h 
 
In transforms for the perceptual intent, the black point of the perceptual reference medium is defined in 
Table 16 in PCSLAB and PCSXYZ. 
Table 16 — Encodings of the perceptual reference medium black point 
Component 
Value 
8-bit encoding 
16-bit encoding 
PCSLAB L* 
3,137 3 
08h 
0808h 
PCSLAB a* 
0,0 
80h 
8080h 
PCSLAB b* 
0,0 
80h 
8080h 
PCSXYZ X 
0,003 357 
— 
006Eh 
PCSXYZ Y 
0,003 479 
— 
0072h 
PCSXYZ Z 
0,002 869 
— 
005Eh 
NOTE 
Due to limited numerical precision, PCSXYZ Y might not exactly 
match PCSLAB L*. 
 
6.4 Converting between PCSXYZ and PCSLAB encodings 
Conversions between the PCSXYZ and PCSLAB encodings shall use the equations of the form specified in 
ISO 13655 with appropriate adjustments for the range. 
When converting to integer-based encodings, any colours in the PCSXYZ encoding range that are outside of 
the PCSLAB encoding range shall be clipped on a per-component basis to the outside limits of the range of 
PCSLAB when transforming from PCSXYZ into PCSLAB. Conversely, any colours that occur in the PCSLAB 
encoding range that are outside of the encoding range of PCSXYZ shall be clipped on a per-component basis 
to the PCSXYZ range when transforming from PCSLAB into PCSXYZ. 
When converting to float32Number-based encodings, conversion between PCSXYZ and PCSLAB is 
performed and encoded using the float32Number encoding of PCS values as defined in 6.3.4.2. No clipping is 
performed. In order to calculate PCSLAB values from negative PCSXYZ values, the straight line portion of the 
PCSLAB colour component transfer function below 0,008 856 shall be extended linearly below zero. 
6.5 Device encoding 
The specification of device value encoding is determined by the device. Normally, device values in the range 
of 0,0 to 1,0 are encoded using a 0 to 255 (FFh) range when using 8 bits and are encoded using a 0 to 65 535 
(FFFFh) range when using 16 bits. When encoding using float32Number values in DToBx and BToDx tags, 
device values may be outside the 0,0 to 1,0 range.