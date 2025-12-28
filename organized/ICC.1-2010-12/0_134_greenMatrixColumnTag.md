# 0.134 greenMatrixColumnTag 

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