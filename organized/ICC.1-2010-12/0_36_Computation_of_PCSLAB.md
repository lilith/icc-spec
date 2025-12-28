# 0.36  Computation of PCSLAB 

The PCS colour space encodings shall be based on media-relative colorimetry in which tristimulus values are 
relative to the values in the mediaWhitePointTag. For the perceptual rendering intent the medium for 
calculation of the media-relative colorimetry shall be the reference medium defined in 6.3.3. 
6.3.2.2 
Translation between media-relative colorimetric data and ICC-absolute colorimetric data  
The translation from ICC-absolute colorimetric data to media-relative colorimetry data is given by 
Equations (1) to (3). 
i
r
a
mw
X
X
X
X
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(1) 
i
r
a
mw
Y
Y
Y
Y
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(2) 
i
r
a
mw
Z
Z
Z
Z
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(3) 
where 
Xr, Yr, Zr 
are the media-relative colorimetric data (i.e. PCSXYZ); 
Xa, Ya, Za 
are the ICC-absolute colorimetric data (i.e. nCIEXYZ); 
Xmw, Ymw, Zmw 
are the nCIEXYZ values of the media white point as specified in the 
mediaWhitePointTag; 
Xi, Yi, Zi 
are the PCSXYZ values of the PCS white point defined in 6.3.4.3. 
The translation from media-relative colorimetry data to ICC-absolute colorimetric data is given by 
Equations (4) to (6): 
mw
a
r
i
X
X
X
X
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(4) 
mw
a
r
i
Y
Y
Y
Y
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(5) 
mw
a
r
i
Z
Z
Z
Z
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(6) 
where 
X, Y, Z 
are the CIE tristimulus values; 
Xn, Yn, Zn 
are the CIE values of the illuminant white point. 
6.3.2.3 
Computation of PCSLAB 
When values are encoded as PCSLAB, these shall be computed from the PCSXYZ tristimulus values as 
specified in Annex A, noting that: 
n
X
X
 is replaced by 
r
i
X
X  (or 
a
mw
X
X
) 
(7)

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