# 8.14.2 Input, display, output or colour space profile types

For input, display, output or colour space profile types, the precedence order of the tag usage for PCSXYZ 
or PCSLAB connection for a designated rendering intent shall be: 
a) use the BToA0Tag, BToA1Tag, BToA2Tag, BToA3, AToB0Tag, AToB1Tag, AToB2Tag, or AToB3Tag 
designated for the rendering intent if present; 
b) use the BToA0Tag or AToB0Tag if present, when the tags in 1 are not used; 
c) use the BToA1Tag or AToB1Tag if present, when the tags in 1 and 2 are not used; 
d) use the BToA3Tag or AToB3Tag if present, when the tags in 1 to 3 are not used. 
See Table 25. 
When spectrally‐based PCS connection is used and the spectralPCS header field is non‐zero, for input, 
display, output or colour space profile types, the precedence order of the tag usage for a designated 
rendering intent shall be: 
1) use the BToD0Tag, BToD1Tag, BToD2Tag, BToD3Tag, DToB0Tag, DToB1Tag, DToB2Tag or 
DToB3Tag designated for the rendering intent if the tag is present; 
2) use the BToD0Tag or DToB0Tag if present, when the tags in 1 are not used; 
3) use the BToD1Tag or DToB1Tag if present, when the tags in 1 and 2 are not used; 
4) use the BToD3Tag or DToB3Tag if present, when the tags in 1 to 3 are not used. 
See Table 25. 
When MCS connection is used for input profile types, the precedence order of the tag usage for a 
designated rendering intent shall be: use the AToM0Tag. 
When extended range to non‐extended range PCS conversion is selected in conjunction with the 
transform for input, display, output, or colour space profile types, the precedence order of the tag usage 
for PCS range conversion for a designated rendering intent shall be: 
1) 
Use the HdrToSdr0Tag, HdrToSdr1Tag, HdrToSdr2Tag, or HdrToSdr3Tag designated for the 
rendering intent if present;

2) 
Use the HdrToSdr0Tag if present, when the tags in 1 are not used;  
3) 
Use the HdrToSdr1Tag if present, when the tags in 1 and 2 are not used; 
4) 
Use the HdrToSdr3Tag if present, when the tags in 1 through 3 are not used;