# 0.105  AToB0Tag 

The DToBxTags and BToDxTags represent colour transforms that operate on a range of values encoded by 
32-bit IEEE 754 floating-point numbers. The processing model is described in detail in 10.14. These tags are 
optional for all profile classes. 
The “D” space represents a 32-bit IEEE 754 floating-point-encoded Device Space. In this space, negative as 
well as positive values (including values greater than 1,0) are allowed when such values are supported by the 
device. 
The “B” space represents the PCS, identical to the “B” space in the AToBxTags and BToAxTags. The 
encoding range of the “B” space in the DToBxTags and BToDxTags is defined in 6.3.4, as is the case with the 
“B” space in AToBxTags and BToAxTags. (See 6.3.4.) 
The DToB3 and BToD3 tags allow the ability to directly encode the absolute rendering intent in a profile. The 
PCS for DToB3 and BToD3 represents ICC-absolute colorimetry with the values encoded as float32Number. 
The mediaWhitePoint tag is NOT used in the calculation of ICC-absolute colorimetry from the data in the 
DToB3 and BToD3 tags. 
9.2 Tag listing 
9.2.1 AToB0Tag 
Tag signature: ‘A2B0’ (41324230h) 
Permitted tag types: lut8Type or lut16Type or lutAToBType 
This tag defines a colour transform from Device, Colour Encoding or PCS, to PCS, or a colour transform from 
Device 1 to Device 2, using lookup table tag element structures. For most profile classes it defines the 
transform to achieve perceptual rendering (see Table 25). The processing mechanisms are described in 
lut8Type or lut16Type or lutAToBType (see 10.8, 10.9 and 10.10). 
Table 25 — Profile type/profile tag and defined rendering intents 
Profile class 
AToB0Tag 
AToB1Tag 
AToB2Tag 
TRC/matrix 
& GrayTRC 
BToA0Tag 
BToA1Tag 
BToA2Tag 
Input 
Device to 
PCS: 
perceptual 
Device to 
PCS: 
colorimetric 
Device to 
PCS: 
saturation 
Colorimetric  
PCS to 
device: 
perceptual 
PCS to 
device: 
colorimetric 
PCS to 
device: 
saturation 
Display 
Device to 
PCS: 
perceptual  
Device to 
PCS: 
colorimetric  
Device to 
PCS: 
saturation  
Colorimetric  
PCS to 
device: 
perceptual 
PCS to 
device: 
colorimetric 
PCS to 
device: 
saturation 
Output 
Device to 
PCS: 
perceptual 
Device to 
PCS: 
colorimetric 
Device to 
PCS: 
saturation 
Undefined 
PCS to 
device: 
perceptual 
PCS to 
device: 
colorimetric 
PCS to 
device: 
saturation 
ColorSpace 
Colour 
encoding to 
PCS: 
perceptual  
Colour 
encoding to 
PCS: 
colorimetric 
Colour 
encoding to 
PCS: 
saturation 
Undefined 
PCS to 
colour 
encoding: 
perceptual  
PCS to 
colour 
encoding: 
colorimetric  
PCS to 
colour 
encoding: 
saturation 
Abstract 
PCS to PCS 
Undefined 
Undefined 
Undefined 
Undefined 
Undefined 
Undefined 
DeviceLink 
Device1 to 
device2 
rendering 
intent defined 
according to 
Table 22 
Undefined 
Undefined 
Undefined 
Undefined 
Undefined 
Undefined 
NamedColor 
Undefined 
Undefined 
Undefined 
Undefined 
Undefined 
Undefined 
Undefined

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