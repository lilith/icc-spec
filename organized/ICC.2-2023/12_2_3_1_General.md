# 12.2.3.1 General

Structure Type signature identifier: ‘cept’ (63657074h). 
A colorEncodingParametersStructure is used by the colorEncodingParametersTag to define encoding 
parameters for the three component colour space. Publically defined element sub‐tag members of a 
colorEncodingParametersStructure are shown in Table 131. Descriptions for each sub‐tag member can 
be found in 12.2.3.2.

Table 131 — colorEncodingParamsStructure element sub‐tags 
Id 
Signature 
Description 
Sub‐tag type 
ceptBluePrimaryXYZMbr 
'bXYZ' 
(6258595ah) 
nCIEXYZ values of blue colour 
space encoding primary 
float32Number 
array 
ceptGreenPrimaryXYZMbr 
'gXYZ' 
(6758595ah) 
nCIEXYZ values of green colour 
space encoding primary 
float32Number 
array 
ceptRedPrimaryXYZMbr 
'rXYZ' 
(7258595ah) 
nCIEXYZ values of red colour 
space encoding primary 
float32Number 
array 
ceptTransferFunctionMbr 
‘func’ 
(66756e63h) 
colour component transfer 
function 
segmentedCurve 
Type 
ceptLumaChromaMatrixMbr 
'lmat' 
(6c6d6174h) 
matrix that converts RGB values 
to luma‐chroma values 
float32Number 
array 
ceptWhitePointLuminanceMbr 
'wlum' 
(776c756dh) 
colour space white point 
luminance in cd/m2 
float32Number 
ceptWhitePointChromaticityMbr 
'wXYZ' 
(7758595ah) 
colour space white point 
chromaticity 
float32Number 
array 
ceptEncodingRangeMbr 
'eRng' 
(65526e67h) 
Describes the range of the 
encoding data 
float32Number 
array 
ceptBitDepthMbr 
'bits' 
(62697473h) 
bit depths for encoding 
uInt8Number 
array 
ceptImageStateMbr 
'imst' 
(696d7374h) 
image state associated with the 
encoding 
signature 
ceptImageBackgroundMbr 
'ibkg' 
(69626b67h) 
reference viewing environment 
image background (proximal 
field) in cd/m2 
float32Number 
ceptViewingSurroundMbr 
'srnd' 
(73726e64h) 
reference viewing environment 
viewing surround in cd/m2 
float32Number 
ceptAmbientIlluminanceMbr 
'ailm' 
(61696c6dh) 
reference viewing environment 
ambient illuminance in lux 
float32Number 
ceptAmbientWhitePointLuminanceMbr 
'awlm' 
(61776c6dh) 
reference viewing environment 
adapted white point luminance 
in cd/m2 
float32Number 
ceptAmbientWhitePointChromaticityMbr 
'awpc' 
(61777063h) 
reference medium white point 
chromaticity 
float32Number 
array 
ceptViewingFlareMbr 
‘flar’ 
(666c6172h) 
Viewing Flare as percent of 
white point luminance 
(excluding viewing flare and 
veiling flare 
float32Number 
ceptValidRelativeLuminanceRangeMbr 
‘lrng’ 
(6c726e67h) 
Describes the valid relative 
luminance range 
float32Number 
array 
ceptMediumWhitePointLuminanceMbr 
'mwpl' 
(6d77706ch) 
reference medium white point 
luminance in cd/m2 
float32Number 
ceptMediumWhitePointChromaticityMbr 
'mwpc' 
(6d777063h) 
reference medium adapted 
white point chromaticity 
float32Number 
array 
ceptMediumBlackPointLuminanceMbr 
'mbpl' 
(6d62706ch) 
reference medium black point 
luminance in cd/m2 
float32Number 
ceptMediumBlackPointChromaticityMbr 
'mbpc' 
(6d627063h) 
reference medium black point 
chromaticity 
float32Number 
array 
12.2.3.2 colorEncodingParamsStructure sub‐tag member elements 
12.2.3.2.1 ceptBluePrimaryXYZMbr 
Tag Element Signature: 'bXYZ' (6258595ah).

Permitted tag type: float32Number array. 
Element usage: optional. 
The colorEncodingParamsStructure ceptBluePrimaryXYZMbr element represents the nCIEXYZ values of 
blue colour space encoding primary encoded using either 2 or 3 numbers. The first value represents the 
x chromaticity. The second value represents the y chromaticity. The third value (if present) represents 
the z chromaticity. If only two numbers are present the z chromaticity is assumed to be the value of one 
minus the sum of the two numbers. If three values are present the sum of the three values shall be 1,0. 
12.2.3.2.2 ceptGreenPrimaryXYZMbr 
Tag Element Signature: 'gXYZ' (6758595ah) 
Permitted tag type: float32Number array 
The colorEncodingParamsStructure ceptGreenPrimaryXYZMbr element represents the nCIEXYZ values of 
green colour space encoding primary encoded using either two or three numbers. The first value 
represents the x chromaticity. The second value represents the y chromaticity. The third value (if 
present) represents the z chromaticity. If only two numbers are present the z chromaticity is assumed to 
be the value of one minus the sum of the two numbers. If three values are present the sum of the three 
values shall be 1,0. 
12.2.3.2.3 ceptRedPrimaryXYZMbr 
Tag Element Signature: 'rXYZ' (7258595ah). 
Permitted tag types: float32Number array. 
The colorEncodingParamsStructure ceptRedPrimaryXYZMbr element represents the nCIEXYZ values of 
blue colour space encoding primary encoded using either two or three numbers. The first value 
represents the x chromaticity. The second value represents the y chromaticity. The third value (if 
present) represents the z chromaticity. If only two numbers are present the z chromaticity is assumed to 
be the value of one minus the sum of the two numbers. If three values are present the sum of the three 
values shall be 1,0. 
12.2.3.2.4 ceptTransferFunctionMbr 
Tag Element Signature: ‘func’ (66756e63h). 
Permitted tag type: segmentedCurveType. 
The colorEncodingParamsStructure ceptTransferFunctionMbr element describes the colour component 
transfer function. 
12.2.3.2.5 ceptLumaChromaMatrixMbr 
Tag Element Signature: 'lmat' (6c6d6174h). 
Permitted tag type: float32Number array. 
The colorEncodingParamsStructure ceptLumaChromaMatrixMbr element contains nine float32Number 
values that define a matrix that converts RGB values to luma‐chroma values. 
12.2.3.2.6 ceptWhitePointLuminanceMbr 
Tag Element Signature: 'wlum' (776c756dh). 
Permitted tag type: float32Number.

The colorEncodingParamsStructure ceptWhitePointLuminanceMbr element describes the white point 
luminance in cd/m2. 
12.2.3.2.7 ceptWhitePointChromaticityMbr 
Tag Element Signature: 'wXYZ' (7758595ah). 
Permitted tag type: float32Number array. 
The colorEncodingParamsStructure ceptWhitePointChromaticityMbr element value describes the white 
point chromaticity encoded using either two or three numbers. The first value represents the x 
chromaticity. The second value represents the y chromaticity. The third value (if present) represents the 
z chromaticity. If only two numbers are present the z chromaticity is assumed to be the value of one minus 
the sum of the two numbers. If three values are present the sum of the three values shall be 1,0. 
12.2.3.2.8 ceptEncodingRangeMbr 
Tag Element Signature: 'eRng' (65526e67h). 
Permitted tag types: float32Number array. 
The colorEncodingParamsStructure ceptEncodingRangeMbr element contains two floating point 
numbers describing the range of the encoding data where the first number defines the minimum range 
value and the second number defines the maximum range value. 
12.2.3.2.9 ceptBitDepthMbr 
Tag Element Signature: 'bits' (62697473h). 
Permitted tag types: uInt8Number array. 
The colorEncodingParamsStructure ceptBitDepthMbr element contains one or more bit depths for 
encoding. A value of zero indicates floating point support. 
12.2.3.2.10 
ceptImageStateMbr 
Tag Element Signature: 'imst' (696d7374h). 
Permitted tag types: signatureType. 
The colorEncodingParamsStructure ceptImageStateMbr element describes the image state associated 
with the encoding. The signature values shall be any of the valid signatures defined for the 
colorimetricIntentImageStateTag defined in 9.2.54 with the addition of signatures defined in Table 132. 
Table 132 — imageStateData element signatures 
Image state 
Signature 
Hexadecimal encoding
Display output referred colorimetry 
‘dorc’ 
646f7263h 
12.2.3.2.11 
ceptImageBackgroundMbr 
Tag Element Signature: 'ibkg' (69626b67h). 
Permitted tag types: float32Number. 
The colorEncodingParamsStructure ceptImageBackgroundMbr element describes the image background 
(proximal field) in cd/m2 of the reference viewing environment.

12.2.3.2.12 
ceptViewingSurroundMbr 
Tag Element Signature: 'srnd' (73726e64h). 
Permitted tag types: float32Number. 
The colorEncodingParamsStructure ceptViewingSurroundMbr element describes the viewing surround 
in cd/m2 of the reference viewing environment. 
12.2.3.2.13 
ceptAmbientIlluminanceMbr 
Tag Element Signature: 'ailm' (61696c6dh). 
Permitted tag types: float32Number. 
The colorEncodingParamsStructure ceptAmbientIlluminanceMbr element describes the ambient 
illuminance in lux of the reference viewing environment. 
12.2.3.2.14 
ceptAmbientWhitePointLuminanceMbr 
Tag Element Signature: 'awlm' (61776c6dh). 
Permitted tag types: float32Number. 
The colorEncodingParamsStructure ceptAmbientWhitePointLuminanceMbr element describes the 
adapted white point luminance in cd/m2 of the reference viewing environment. 
12.2.3.2.15 
ceptAmbientWhitePointChromaticityMbr 
Tag Element Signature: 'awpc' (61777063h). 
Permitted tag types: float32Number array. 
The colorEncodingParamsStructure ceptAmbientWhitePointChromaticityMbr element describes the 
white point chromaticity of the reference medium, encoded using either two or three numbers. The first 
value represents the x chromaticity. The second value represents the y chromaticity. The third value (if 
present) represents the z chromaticity. If only two numbers are present the z chromaticity is assumed to 
be the value of one minus the sum of the two numbers. If three values are present the sum of the three 
values shall be 1,0. 
12.2.3.2.16 
ceptMediumWhitePointLuminanceMbr 
Tag Element Signature: 'mwpl' (6d77706ch). 
Permitted tag types: float32Number. 
The colorEncodingParamsStructure ceptMediumWhitePointLuminanceMbr element describes the white 
point luminance in cd/m2 of the reference medium. 
12.2.3.2.17 
ceptMediumWhitePointChromaticityMbr 
Tag Element Signature: 'mwpc' (6d777063h). 
Permitted tag types: float32Number array. 
The colorEncodingParamsStructure ceptMediumWhitePointChromaticityMbr element describes the 
adapted white point chromaticity of the reference medium, encoded using either two or three numbers. 
The first value represents the x chromaticity. The second value represents the y chromaticity. The third 
value (if present) represents the z chromaticity. If only two numbers are present the z chromaticity is 
assumed to be the value of one minus the sum of the two numbers. If three values are present the sum of 
the three values shall be 1,0.

12.2.3.2.18 
ceptMediumBlackPointLuminanceMbr 
Tag Element Signature: 'mbpl' (6d62706ch). 
Permitted tag types: float32Number. 
The colorEncodingParamsStructure ceptMediumBlackPointLuminanceMbr element describes the 
reference medium’s black point luminance in cd/m2. 
12.2.3.2.19 
ceptMediumBlackPointChromaticityMbr 
Tag Element Signature: 'mbpc' (6d627063h). 
Permitted tag types: float32Number array. 
The colorEncodingParamsStructure ceptMediumBlackPointChromaticityMbr element describes the black 
point chromaticity of the reference medium, encoded using either two or three numbers. The first value 
represents the x chromaticity. The second value represents the y chromaticity. The third value (if 
present) represents the z chromaticity. If only two numbers are present the z chromaticity is assumed to 
be the value of one minus the sum of the two numbers. If three values are present the sum of the three 
values shall be 1,0. 
12.2.4 measurementInfoStructure