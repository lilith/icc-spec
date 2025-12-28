# 0.132  gamutTag 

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

Out of gamut tag. The processing mechanisms are described in lut8Type or lut16Type or lutBToAType. 
This tag provides a table in which PCS values are the input and a single output value for each input value is 
the output. If the output value is 0, the PCS colour is in-gamut. If the output is non-zero, the PCS colour is 
out-of-gamut. 
9.2.29 grayTRCTag 
Tag signature: ‘kTRC’ (6B545243h) 
Permitted tag types: curveType or parametricCurveType 
This tag contains the grey tone reproduction curve. The tone reproduction curve provides the necessary 
information to convert between a single device channel and the PCSXYZ or PCSLAB encoding. The first 
element represents black and the last element represents white. The computational model supported by the 
grayTRC tag is defined in F.2. 
9.2.30 greenMatrixColumnTag 
Tag signature: ‘gXYZ’ (6758595Ah) 
Permitted tag type: XYZType 
This tag contains the second column in the matrix, which is used in matrix/TRC transforms. 
9.2.31 greenTRCTag 
Tag signature: ‘gTRC’ (67545243h) 
Permitted tag types: curveType or parametricCurveType 
This tag contains the green channel tone reproduction curve. The first element represents no colorant (white) 
or phosphor (black) and the last element represents 100 % colorant (green) or 100 % phosphor (green). 
9.2.32 luminanceTag 
Tag signature: ‘lumi’ (6C756D69h) 
Permitted tag type: XYZType 
This tag contains the absolute luminance of emissive devices in candelas per square metre as described by 
the Y channel. 
NOTE 
The X and Z values are set to zero. 
9.2.33 measurementTag 
Tag signature: ‘meas’ (6D656173h) 
Permitted tag type: measurementType 
This tag describes the alternative measurement specification, such as a D65 illuminant instead of the default 
D50. 
9.2.34 mediaWhitePointTag 
Tag signature: ‘wtpt’ (77747074h) 
Permitted tag type: XYZType