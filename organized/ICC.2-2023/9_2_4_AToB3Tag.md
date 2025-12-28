# 9.2.4 AToB3Tag

Tag signature: ‘A2B3’ (41324233h). 
Permitted tag types: lutAToBType or multiProcessElementsType. 
This tag describes the colour transform from Device or Colour Encoding to colorimetric‐based PCS using 
lookup table tag element structures. For most profile classes, it defines the transform to achieve absolute 
colorimetric rendering (see Table 25). The processing mechanisms are described in lutAToBType or 
multiProcessElementsType (see 10.2.12 and 10.2.16). 
If this tag is not present then absolute colorimetric processing shall be performed by using the relative 
colorimetric AToB1Tag and then adjusting the colorimetric PCS values by the media white point.