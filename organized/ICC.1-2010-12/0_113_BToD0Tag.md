# 0.113  BToD0Tag 

9.2.8 BToA2Tag 
Tag signature: ‘B2A2’ (42324132h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
This tag defines a colour transform from PCS to Device or Colour Encoding using the lookup table tag 
element structures. For most profile classes it defines the transform to achieve saturation rendering (see 
Table 25). The processing mechanisms are described in lut8Type or lut16Type or lutBToAType (see 10.8, 
10.9 and 10.11). 
9.2.9 BToD0Tag 
Tag signature ‘B2D0’ (42324430h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from PCS to Device. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the BToA0Tag. As with the BToA0Tag, it 
defines a transform to achieve a perceptual rendering. The processing mechanism is described in 
multiProcessElementsType (see 10.14). 
9.2.10 BToD1Tag 
Tag signature ‘B2D1’ (42324431h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from PCS to Device. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the BToA1Tag. As with the BToA1Tag, it 
defines a transform to achieve a media-relative colorimetric rendering. The processing mechanism is 
described in multiProcessElementsType (see 10.14). 
9.2.11 BToD2Tag 
Tag signature ‘B2D2’ (42324432h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from PCS to Device. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the BToA2Tag. As with the BToA2Tag, it 
defines a transform to achieve a saturation rendering. The processing mechanism is described in 
multiProcessElementsType (see 10.14). 
9.2.12 BToD3Tag 
Tag signature ‘B2D3’ (42324433h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from PCS to Device. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the BToA1Tag and associated ICC-absolute 
colorimetric rendering intent processing. As with the BToA1Tag and associated ICC-absolute colorimetric 
rendering intent processing, it defines a transform to achieve an ICC-absolute colorimetric rendering. The 
processing mechanism is described in multiProcessElementsType (see 10.14).