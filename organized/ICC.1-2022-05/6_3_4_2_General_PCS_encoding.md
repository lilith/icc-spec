# 6.3.4.2 General PCS encoding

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
1,0  (32 767,0 / 32 768,0) 
FFFFh 
0001FFFEh 
1,999 969 482 421 875 
NOTE 
1,999 969 482 421 875 is 1,0  32 767,0 / 32 768,0 expressed as a float32Number. 
 
For the PCSLAB encodings, the PCSLAB L* values have a different encoding than the PCSLAB a* and PCSLAB 
b* values. The PCSLAB L* encoding is shown in Table 12. 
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

128,0 
00h 
0000h 
128,0 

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
Both the lut16Type and the namedColor2Type tag types (and only those tag types) use a legacy 16-bit encoding 
of PCSLAB L*, PCSLAB a* and PCSLAB b* which is retained for backwards compatibility with an earlier profile version 
(version 2). To avoid confusion this encoding is specified in 10.8 “lut16Type”. 
NOTE 4 
PCSXYZ values can be negative in certain situations, and where used it is possible to encode them using an 
s15Fixed16Number or a float32Number. On conversion to PCSLAB, negative PCSXYZ values are typically clipped on a 
per-component basis to values in the PCSLAB range.