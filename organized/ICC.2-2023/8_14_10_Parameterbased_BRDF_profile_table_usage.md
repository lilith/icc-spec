# 8.14.10 Parameter‐based BRDF profile table usage

For input, display, output or colour space profile types that provide colorimetric parameter‐based BRDF 
tags which are desired to be used, the precedence order of the tag usage for a designated rendering intent 
shall be: 
a) use 
the 
brdfColorimetricParameter0Tag, 
brdfColorimetricParameter1Tag, 
brdfColorimetricParameter2Tag, brdfColorimetricParameter3Tag, designated for the rendering 
intent if present; 
b) use the brdfColorimetricParameter0Tag if present, when the tags in 1 are not used; 
c) use the brdfColorimetricParameter1Tag if present, when the tags in 1 and 2 are not used; 
d) use the brdfColorimetricParameter3Tag if present, when the tags in 1 to 3 are not used. 
For input, display, output or colour space profile types that provide spectral parameter‐based BRDF tags 
which are desired to be used and the spectralPCS header field is non‐zero, the precedence order of the 
tag usage for a designated rendering intent shall be: 
1) use the brdfSpectralParameter0Tag, brdfSpectralParameter1Tag, brdfSpectralParameter2Tag, 
brdfSpectralParameter3Tag designated for the rendering intent if the tag is present; 
2) use the brdfSpectralParameter0Tag when the tags in 1 are not used; 
3) use the brdfSpectralParameter1Tag when the tags in 1 and 2 are not used; 
4) use the brdfSpectralParameter3Tag if present, when the tags in 1 to 3 are not used.