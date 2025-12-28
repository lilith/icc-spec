# 8.14.7 MultiplexVisualization profile types

For the MultiplexVisualization profile type, when a multiplex channel to colorimetric PCS transform is 
desired with PCSXYZ or PCSLAB connection for a designated rendering intent, the precedence order of 
the tag usage shall be: 
a) use the MToB0Tag, MToB1Tag, MToB2Tag, MToB3Tag designated for the rendering intent if present; 
b) use the MToB0Tag if present, when the tags in 1 are not used; 
c) use the MToB1Tag if present, when the tags in 1 and 2 are not used; 
d) use the MToB3Tag if present, when the tags in 1 to 3 are not used. 
For the MultiplexVisualization profile type, when a multiplex channel to spectral PCS transform is desired 
using a spectrally‐based PCS connection for a designated rendering intent and the spectralPCS header 
field is non‐zero, the precedence order of the tag usage shall be: 
1) use the MToS0Tag, MToS1Tag, MToS2Tag, MToS3Tag designated for the rendering intent if present; 
2) use the MToS0Tag if present, when the tags in 1 are not used; 
3) use the MToS1Tag if present, when the tags in 1 and 2 are not used; 
4) use the MToS3Tag if present, when the tags in 1 to 3 are not used. 
When extended range to non‐extended range PCS conversion is selected in conjunction with the 
transform for a MaterialVisualization profile type, the precedence order of the tag usage for PCS range 
conversion for a designated rendering intent shall be: 
1) Use the HdrToSdr0Tag, HdrToSdr1Tag, HdrToSdr2Tag, or HdrToSdr3Tag designated for the 
rendering intent if present;

2) Use the HdrToSdr0Tag if present, when the tags in 1 are not used;  
3) Use the HdrToSdr1Tag if present, when the tags in 1 and 2 are not used; 
4) Use the HdrToSdr3Tag if present, when the tags in 1 through 3 are not used