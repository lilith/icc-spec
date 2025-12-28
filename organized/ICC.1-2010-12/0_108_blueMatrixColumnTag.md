# 0.108  blueMatrixColumnTag 

9.2.2 AToB1Tag 
Tag signature: ‘A2B1’ (41324231h) 
Permitted tag types: lut8Type or lut16Type or lutAToBType 
This tag describes the colour transform from Device or Colour Encoding to PCS using lookup table tag 
element structures. For most profile classes, it defines the transform to achieve colorimetric rendering (see 
Table 25). The processing mechanisms are described in lut8Type or lut16Type or lutAToBType (see 10.8, 
10.9 and 10.10).  
9.2.3 AToB2Tag 
Tag signature: ‘A2B2’ (41324232h) 
Permitted tag types: lut8Type or lut16Type or lutAToBType 
This tag describes the colour transform from Device or Colour Encoding to PCS using lookup table tag 
element structures. For most profile classes it defines the transform to achieve saturation rendering (see 
Table 25). The processing mechanisms are described in lut8Type or lut16Type or lutAToBType (see 10.8, 
10.9 and 10.10). 
9.2.4 blueMatrixColumnTag 
Tag signature: ‘bXYZ’ (6258595Ah) 
Permitted tag type: XYZType 
This tag contains the third column in the matrix used in matrix/TRC transforms. 
9.2.5 blueTRCTag 
Tag signature: ‘bTRC’ (62545243h) 
Permitted tag types: curveType or parametricCurveType 
This tag contains the blue channel tone reproduction curve. The first element represents no colorant (white) or 
phosphor (black) and the last element represents 100 % colorant (blue) or 100 % phosphor (blue). 
9.2.6 BToA0Tag 
Tag signature: ‘B2A0’ (42324130h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
This tag defines a colour transform from PCS to Device or Colour Encoding using the lookup table tag 
element structures. For most profile classes, it defines the transform to achieve perceptual rendering (see 
Table 25). The processing mechanisms are described in lut8Type or lut16Type or lutBToAType (see 10.8, 
10.9 and 10.11). 
9.2.7 BToA1Tag 
Tag signature: ‘B2A1’ (42324131h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
This tag defines a colour transform from PCS to Device or Colour Encoding using the lookup table tag 
element structures. For most profile classes it defines the transform to achieve colorimetric rendering (see 
Table 25). The processing mechanisms are described in lut8Type or lut16Type or lutBToAType (see 10.8, 
10.9 and 10.11).