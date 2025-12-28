# 0.40  Perceptual intent reference medium gamu

n
Y
Y
 
is replaced by 
r
i
Y
Y  (or 
a
mw
Y
Y
) 
(8) 
n
Z
Z
 
is replaced by 
r
i
Z
Z  (or 
a
mw
Z
Z
) 
(9) 
6.3.3 Reference viewing environment and medium for the perceptual rendering intent 
6.3.3.1 
General 
Because perceptual rendering generally involves mapping the colours of a source to be well-suited for a 
destination medium (i.e. colour rendering and/or colour re-rendering), it is desirable that the perceptual intent 
PCS reference medium (PRM) and associated viewing conditions be well-defined. Then, the source profile 
can perceptually render from the source to the PRM, and the destination profile can perceptually render from 
the PRM to the destination medium. The PRM, in the PCS, serves as the common intermediate 
representation. Well-defined viewing conditions are required because they will affect the appearance of colour 
content represented on the PRM. 
Perceptual rendering remains a proprietary art, due both to the current state of perceptual rendering 
algorithms, and also to the fact that viewer and application specific preferences can affect the nature of a 
desired reproduction (when exact colour matching is not the objective). It is not practical or desirable to 
specify standard perceptual rendering algorithms. Consequently, it is also not practical or desirable to require 
that perceptual rendering intents match an exact perceptual intent reference medium gamut (PRMG). Gamut 
mapping could be applied to clip the results of a perceptual rendering algorithm to a specific target gamut, but 
that would result in a loss of information and invertiblility. Therefore, the reference medium white point, black 
point, and viewing conditions attributes of the PRM are defined precisely, and the PRM gamut is defined to be 
a fuzzy target that can be used as the aim of perceptual rendering transforms, but does not have to be exactly 
matched. 
6.3.3.2 
Perceptual intent reference medium (PRM) characteristics 
The reference medium is defined as a hypothetical print on a substrate specified to have a neutral reflectance 
of 89 %. The darkest printable colour on this medium is assumed to have a neutral reflectance of 0,309 11 %, 
which is 0,347 31 % of the substrate reflectance. These shall be assumed to be the white point and black 
point of the reference medium respectively. 
NOTE 
The reference medium therefore has a linear dynamic range of 287,9 : 1 and a density range of 2,459 3. 
6.3.3.3 
Perceptual intent reference medium gamut (PRMG) 
Perceptual rendering intent and saturation rendering intent transforms may optionally use the reflection colour 
gamut specified in ISO 12640-3, and provided in Table 9, as the PRMG. This colour gamut boundary 
description is intended only as an optional target for perceptual and saturation rendering intents, and these 
transforms should not clip to it. It is provided to enable improved interoperability of perceptual and saturation 
transforms.

Table 9 — Maximum chroma values 
 
*
ab
C
Maximum 
 for L* = 
*
ab
C
hab 
[°] 
3,1373 

109 100 

110 113 110 

112 117 120 123

109 112 112 

106 107 102 

102 101 

100 104

The L*, C* and h values specified in this table are relative to the reference medium white with a reflectance factor of 0,89. To calculate 
values relative to a perfect reflecting diffuser, it is necessary to convert the table values to X, Y and Z values, scale the resulting X, Y and 
Z values by a factor of 0,89, and convert back to L*, C* and h relative to the perfect reflecting diffuser. 
The values in this table are calculated for illuminant D50 and the CIE 1931, 2°, standard observer. 
NOTE 
If the resolution of the data needs to be finer it would normally be adequate to obtain it by linear interpolation of the quoted data. 
 
When the PRMG is used as the target colour gamut for perceptual and saturation transforms, this should be 
indicated with the corresponding profile tags as described in 9.2.37 and in 9.2.46. 
Furthermore, as several popular source-to-destination colour re-rendering algorithms are defined via 
transformations of primaries and secondaries, approximate locations for red, green, blue, cyan, magenta and 
yellow in the PRMG have also been specified. These coordinates are provided in Table 10.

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