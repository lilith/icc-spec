# 8.14.8 MCS to parameter‐based BRDF profile table usage

For the MultiplexVisualization profile type, when a MCS to parameter‐based BRDF colorimetric transform 
is desired with PCSXYZ or PCSLAB connection for a designated rendering intent, the precedence order of 
the tag usage shall be: 
a) use the brdfMToB0Tag, brdfMToB1Tag, brdfMToB2Tag or brdfMToB3Tag designated for the 
rendering intent if present; 
b) use the brdfMToB0Tag if present, when the tags in 1 are not used; 
c) use the brdfMToB1Tag if present, when the tags in 1 and 2 are not used; 
d) use the brdfMToB3Tag if present, when the tags in 1 to 3 are not used. 
For the MultiplexVisualization profile type, when a MCS to parameter‐based BRDF spectral transform is 
desired with a spectrally‐based PCS connection for a designated rendering intent and the spectralPCS 
header field is non‐zero, the precedence order of the tag shall be: 
1) use the brdfMToS0Tag, brdfMToS1Tag, brdfMToS2Tag or brdfMToS3Tag designated for the 
rendering intent if the tag is present; 
2) use the brdfMToS0Tag when the tags in 1 are not used; 
3) use the brdfMToS1Tag when the tags in 1 and 2 are not used; 
4) use the brdfMToS3Tag if present, when the tags in 1 to 3 are not used.