# 0.41  Perceptual intent reference medium view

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