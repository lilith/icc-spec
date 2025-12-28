# 9.2.39 BToA1Tag

Tag signature: ‘B2A1’ (42324131h). 
Permitted tag types: lutBToAType or multiProcessElementsType. 
This tag defines a colour transform from a colorimetric‐based PCS to Device or Colour Encoding using the 
lookup table tag element structures or multiProcessElementsType transforms. For most profile classes, 
it defines the transform to achieve relative colorimetric rendering (see Table 29). The processing 
mechanisms are described in lutBToAType or multiProcessElementsType (see 10.2.13 and 10.2.16). 
If this tag is not present then relative colorimetric processing shall be performed by adjusting the 
colorimetric PCS values by the media white point and then using the absolute colorimetric BToA3Tag.