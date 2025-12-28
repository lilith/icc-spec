# 6.3.4.3 PCS encodings for white and black

In transforms for the media-relative colorimetric, perceptual, and saturation rendering intents (all intents other 
than ICC-absolute colorimetric), the white point of the medium is represented in PCSXYZ and PCSLAB formats 
as shown in Table 14. 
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
 
In transforms for the perceptual intent, the black point of the perceptual reference medium is defined in Table 16 
in PCSLAB and PCSXYZ. 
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
 
NOTE  Due to limited numerical precision, Y encoded as 114 (0072h) does not exactly match L* encoded as 8 (08h). 
Perceptual transforms developed to meet ICC specifications prior to version 4.0 frequently use zero to represent 
the black point, and thus do not conform to this specification. Such transforms should be adjusted by scaling 
the black point as needed. The white point should remain unchanged and all other values should be mapped 
linearly in XYZ. The following equations can be used for the adjustment of such a transform to the above PCS 
encoding. 
Xp = Xt.(1-Xb/Xi)+Xb 
Yp = Yt.(1-Yb/Yi)+Yb 
Zp = Zt.(1-Zb/Zi)+Zb 
where: Xt, Yt, Zt = original PCS XYZ value in the transform 
Xb, Yb, Zb = XYZ values for the PCS perceptual black point (X = 0,003357, Y = 0,003479, Z = 0,002869) 
Xi, Yi, Zi = XYZ values of the PCS white point (X = 0,9642, Y = 1,0000, Z = 0,8249) 
Xp, Yp, Zp = the adjusted PCS XYZ value