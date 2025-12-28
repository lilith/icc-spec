# 0.127 deviceModelDescTag 

9.2.23 deviceModelDescTag 
Tag signature: ‘dmdd’ (646D6464h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the device model for display. 
The content of this structure is described in 10.13. 
9.2.24 DToB0Tag 
Tag signature ‘D2B0’ (44324230h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB0Tag. As with the AToB0Tag, it 
defines a transform to achieve a perceptual rendering. The processing mechanism is described in 
multiProcessElementsType (see 10.14). 
9.2.25 DToB1Tag 
Tag signature ‘D2B1’ (44324231h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB1Tag. As with the AToB1Tag, it 
defines a transform to achieve a media-relative colorimetric rendering. The processing mechanism is 
described in multiProcessElementsType (see 10.14). 
9.2.26 DToB2Tag 
Tag signature ‘D2B2’ (44324232h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB2Tag. As with the AToB2Tag, it 
defines a transform to achieve a saturation rendering. The processing mechanism is described in 
multiProcessElementsType (see 10.14). 
9.2.27 DToB3Tag 
Tag signature ‘D2B3’ (44324233h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB1Tag with associated ICC-absolute 
colorimetric rendering intent processing. As with the AToB1Tag and associated ICC-absolute colorimetric 
rendering intent processing, it defines a transform to achieve an ICC-absolute colorimetric rendering. The 
processing mechanism is described in multiProcessElementsType (see 10.14). 
9.2.28 gamutTag 
Tag signature: ‘gamt’ (67616D74h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType