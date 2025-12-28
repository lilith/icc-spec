# 0.47  Device encoding 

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