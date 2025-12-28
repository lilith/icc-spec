# 9.2.1 AToB0Tag

Tag signature: ‘A2B0’ (41324230h). 
Permitted tag types: lutAToBType or multiProcessElementsType. 
This tag defines a colour transform from Device, Colour Encoding or colorimetric PCS, to colorimetric 
PCS, or a colour transform from Device 1 to Device 2, using lookup table tag element structures or a 
multiProcessElementsType transform. For most profile classes it defines the transform to achieve 
colorimetric‐based perceptual rendering (see Table 25). The processing mechanisms are described in 
lutAToBType or multiProcessElementsType (see 10.2.12 and 10.2.16). 
Table 25 — Profile classes and defined AToBx rendering intents 
Profile class 
AToB0Tag 
AToB1Tag 
AToB2Tag 
AToB3Tag 
Input 
Device to 
colorimetric PCS: 
perceptual 
Device to 
colorimetric PCS: 
media relative 
Device to 
colorimetric PCS: 
saturation 
Device to 
colorimetric PCS: 
absolute 
Display 
Device to 
colorimetric PCS: 
perceptual 
Device to 
colorimetric PCS: 
media relative 
Device to 
colorimetric PCS: 
saturation 
Device to 
colorimetric PCS: 
absolute 
Output 
Device to 
colorimetric PCS: 
perceptual 
Device to 
colorimetric PCS: 
media relative 
Device to 
colorimetric PCS: 
saturation 
Device to 
colorimetric PCS: 
absolute 
ColorSpace 
Colour encoding 
to colorimetric 
PCS: perceptual 
Colour encoding 
to colorimetric 
PCS: media 
relative 
Colour encoding 
to colorimetric 
PCS: saturation 
Colour encoding 
to colorimetric 
PCS: absolute 
Abstract 
Colorimetric PCS 
to colorimetric 
PCS 
Undefined 
Undefined 
Undefined 
DeviceLink 
Device 1 to 
Device2 
Undefined 
Undefined 
Undefined

Table 25 (continued) 
Profile class 
AToB0Tag 
AToB1Tag 
AToB2Tag 
AToB3Tag 
NamedColor 
Undefined 
Undefined 
Undefined 
Undefined 
ColorEncodingSpace 
Undefined 
Undefined 
Undefined 
Undefined 
MultiplexIdentification 
Undefined 
Undefined 
Undefined 
Undefined 
MultiplexLink 
Undefined 
Undefined 
Undefined 
Undefined 
MultiplexVisualization 
Undefined 
Undefined 
Undefined 
Undefined