# 6.3.3.3 Perceptual intent reference medium gamut (PRMG)

Perceptual rendering intent and saturation rendering intent transforms may optionally use the reflection colour 
gamut specified in ISO 12640-3, and provided in Table 9, as the PRMG. This colour gamut boundary description 
is intended only as an optional target for perceptual and saturation rendering intents, and these transforms 
should not clip to it. It is provided to enable improved interoperability of perceptual and saturation transforms. 
Table 9 — Maximum chroma values 
*
ab
C
 
hab 
[°] 
Maximum 
*
ab
C
 for L*  
3,1373 

104 107 109 100 

103 107 110 113 110

101 106 112 117 120

100 106 109 112 112

100 103 106 107 102

101 102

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