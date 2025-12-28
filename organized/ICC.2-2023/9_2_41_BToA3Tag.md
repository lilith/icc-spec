# 9.2.41 BToA3Tag

Tag signature: ‘B2A3’ (42324133h). 
Permitted tag types: lutBToAType or multiProcessElementsType. 
This tag defines a colour transform from a colorimetric‐based PCS to Device or Colour Encoding using the 
lookup table tag element structures or multiProcessElementsType transforms. For most profile classes, 
it defines the transform to achieve absolute colorimetric rendering (see Table 29). The processing 
mechanisms are described in lutBToAType or multiProcessElementsType (see 10.2.13 and 10.2.16). 
If this tag is not present then absolute colorimetric processing shall be performed by adjusting the 
colorimetric PCS values by the media white point and then using the relative colorimetric BToA1Tag.