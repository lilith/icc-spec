# 0.37  Reference viewing environment and mediu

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