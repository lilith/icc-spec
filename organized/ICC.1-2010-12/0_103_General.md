# 0.103  General 

8.10.2 Input, display, output, or colour space profile types 
For input, display, output, or colour space profile types, the precedence order of the tag usage for a 
designated rendering intent shall be the following. 
a) 
Use the BToD0Tag, BToD1Tag, BToD2Tag, BToD3Tag, DToB0Tag, DToB1Tag, DToB2Tag, or 
DToB3Tag designated for the rendering intent if the tag is present, except where this tag is not needed or 
supported by the CMM (if a particular processing element within the tag is not supported the tag is not 
supported). 
b) 
Use the BToA0Tag, BToA1Tag, BToA2Tag, AToB0Tag, AToB1Tag, or AToB2Tag designated for the 
rendering intent if present, when the tag in a) is not used. 
c) 
Use the BToA0Tag or AToB0Tag if present, when the tags in a) and b) are not used. 
d) 
Use 
TRCs 
(redTRCTag, 
greenTRCTag, 
blueTRCTag, 
or 
grayTRCTag) 
and 
colorants 
(redMatrixColumnTag, greenMatrixColumnTag, blueMatrixColumnTag) when tags in a), b), and c) are not 
used. 
See Table 25. 
8.10.3 DeviceLink or Abstract profile types 
For DeviceLink or Abstract profile types, the precedence order of the tag usage shall be: 
a) 
Use the DToB0Tag if present, except where this tag is not needed or supported by the CMM (if a 
particular processing element within the tag is not supported the tag is not supported). 
b) 
Use the AToB0Tag if the DToB0Tag is not used. 
See Table 25. 

Tag definitions 
9.1 General 
The public tags currently defined by the ICC are listed in 9.2 in alphabetical order. All tags, including private 
tags, have as their first four bytes a tag signature to identify to profile readers what kind of data is contained 
within a tag. Each entry in 9.2 contains the tag signatures that shall be used for that tag, the permitted tag 
types for each tag (see Clause 10), and a brief description of the purpose of each tag. A short form tabular 
listing of all publicly available tags is given in Table G.13. 
These individual tags are used to create all possible profiles. The tag signature indicates only the type of data 
and does not imply anything about the use or purpose for which the data is intended. Clause 8 specifies the 
tags that shall be included for each type of profile. Any other tag in 9.2 may be used as an optional tag as long 
as they are not specifically excluded in the definition of a profile class. 
The interpretation of some tags is context dependent. This dependency is described in Table 25 which 
provides a useful summary of the rendering intent associated with each of the main profile classes and 
models. The term “undefined” means that the use of the tag in that situation is not specified by the ICC. The 
ICC recommends that such tags not be included in profiles. If the tag is present, its use is implementation 
dependent. In general, the BToAxTags represent the inverse operation of the AToBxTags. Note that the 
AToB1Tag and BToA1Tag are used to provide both of the colorimetric intents. 
The AToBxTags and BToAxTags represent a model that can include a multi-dimensional lookup table. These 
models are described in detail in 10.8, 10.9, 10.10 and 10.11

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