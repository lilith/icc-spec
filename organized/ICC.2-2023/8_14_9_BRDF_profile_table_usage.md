# 8.14.9 BRDF profile table usage

For input, display, output or colour space profile types that provide BRDF function tags which are desired 
to be used, the precedence order of the tag usage for PCSXYZ or PCSLAB connection for a designated 
rendering intent shall be: 
a) use the brdfBToA0Tag, brdfBToA1Tag, brdfBToA2Tag, brdfBToA3, brdfAToB0Tag, brdfAToB1Tag, 
brdfAToB2Tag or brdfAToB3Tag designated for the rendering intent if present; 
b) use the brdfBToA0Tag or brdfAToB0Tag if present, when the tags in 1 are not used; 
c) use the brdfBToA1Tag or brdfAToB1Tag if present, when the tags in 1 and 2 are not used; 
d) use the brdfBToA3Tag or brdfAToB3Tag if present, when the tags in 1 to 3 are not used. 
When spectrally‐based PCS connection is used and the spectralPCS header field is non‐zero, for input, 
display, output or colour space profile types that provide BRDF tags which are desired to be used, the 
precedence order of the tag usage for a designated rendering intent shall be: 
1) use 
the 
brdfBToD0Tag, 
brdfBToD1Tag, 
brdfBToD2Tag, 
brdfBToD3Tag, 
brdfDToB0Tag, 
brdfDToB1Tag, brdfDToB2Tag or brdfDToB3Tag designated for the rendering intent if the tag is 
present; 
2) use the brdfBToD0Tag or brdfDToB0Tag when the tags in 1 are not used; 
3) use the brdf BToD1Tag or brdfDToB1Tag when the tags in 1 and 2 are not used; 
4) use the brdfBToA3Tag or brdfDToB3Tag if present, when the tags in 1 to 3 are not used.