# 12.2.5.1 General

Structure Type Identifier: 'nmcl' (6e6d636ch). 
The namedColorStructure is used by the namedColorTag (see 9.2.99), which contains a namedColorArray 
(see 13.2.1) defined as a tagArrayType with a single tintZeroStructure followed by additional 
namedColorStructure elements. Publically defined element sub‐tag members of a namedColorStructure 
are shown in Table 137. Descriptions for each sub‐tag member can be found in 12.2.5.2.

Table 137 — namedColorStructure element sub‐tags 
Id 
Signature 
Description 
Sub‐tag type 
Use 
nmclBrdfColorimetricM
br 
‘bcol’ 
(62636f6ch) 
Functionally based 
colorimetric BRDF 
(see 12.2.5.2.1) 
multiProcessElementsType 
May be present
nmclBrdfColorimetricP
aramsMbr 
‘bcpr’ 
(62637072h) 
Colorimetric 
parametric BRDF 
specification (see 
12.2.5.2.2) 
tagStructType of type 
brdfTransformStructure 
May be present
nmclBrdfSpectralMbr 
‘bspc’ 
(62737063h) 
Functionally based 
spectral BRDF (see 
12.2.5.2.3) 
multiProcessElementsType 
May be present
nmclBrdfSpectralParam
sMbr 
‘bspr’ 
(62737072h) 
Spectral 
parametric BRDF 
specification (see 
12.2.5.2.4) 
tagStructType of type 
brdfTransformStructure 
May be present
nmclDeviceDataMbr 
'dev ' 
(64657620h) 
Device values used 
to reproduce 
colour (see 
12.2.5.2.7) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
May be present
nmclLocalizedNamesM
br 
'lcnm' 
(6c636e6dh) 
Localized names of 
named colour (see 
12.2.5.2.6) 
multiLocalizedUnicodeType 
May be present
nmclNameMbr 
'name' 
(6e616d65h) 
Name of named 
colour (see 
12.2.5.2.5) 
utf8Type 
May be present
nmclNormalMapMbr 
‘nmap’ 
(6e6d6170h) 
Surface normal 
map (see 
12.2.5.2.8) 
embeddedNormalImageTy
pe 
May be present
nmclPcsDataMbr 
'pcs ' 
(70637320h) 
PCS values 
associated with 
colour (see 
12.2.5.2.9) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
Shall be 
present if PCS 
field is non‐
zero in profile 
header 
nmclSpectralDataMbr 
'spec' 
(73706563h) 
Spectral values 
associated with 
colour (see 
12.2.5.2.10) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
sparseMatrixArrayType 
Shall be 
present if 
spectralPCS 
field is non‐
zero in profile 
header

Table 137 (continued) 
nmclSpectralOverBlack
DataMbr 
'spcb' 
(73706362h) 
Spectral values 
associated with 
colour overprinted 
on black medium 
(see 12.2.5.2.11) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
sparseMatrixArrayType 
May be present 
– if present 
spectralPCS 
field shall be 
non‐zero in 
profile header 
nmclSpectralOverGrayD
ataMbr 
'spcg' 
(73706367h) 
Spectral values 
associated with 
colour overprinted 
on gray medium 
(see 12.2.5.2.12) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
sparseMatrixArrayType 
May be present 
– if present 
spectralPCS 
field shall be 
non‐zero in 
profile header 
nmclTintValuesMbr 
'tint' 
(74696e74h) 
Tint values of 
named colour (see 
12.2.5.2.13) 
uInt8Number 
uInt16Number 
float32Number 
May be present
12.2.5.2 namedColorStructure sub‐tag member elements 
12.2.5.2.1 nmclBrdfColorimetricMbr 
Tag signature: ‘bcol’ (62636f6ch). 
Permitted tag types: multiProcessElementsType. 
The namedColorStructure nmclBrdfColorimetricMbr element defines a transform in relation to viewing 
and lighting angles. Specifically, it describes the colour transform from viewing angle, lighting angle and 
tint to the colorimetric‐based PCS specified by the PCS field in the profile header. 
The number of input channels to the multiProcessElementsType‐based tag shall be five. The order and 
encoding of the BRDF and device channels provided to the multiProcessElementsType are shown in 
Table 138. 
Table 138 — BRDF device channel encoding 
Input 
channel 
index 
Channel identification 
Encoding type 

Viewing azimuth angle Φr 
azimuthNumber 

Viewing zenith angle θr 
zenithNumber 

Lighting azimuth angle Φi 
azimuthNumber 

Lighting zenith angle θi 
zenithNumber 

Tint 
  
The domain of Tint values input to this multiProcessElementsType based tag shall include the tint value 
of zero. There shall therefore be no reference or use of a tnt0BrdfColorimetricMbr subtag [i.e a sub‐tag 
with a tag signature of ‘bcol’ (62636f6ch)] in the tintZeroStructure. 
The output channels are defined by the encoding implied by the PCS field in the profile header. 
12.2.5.2.2 nmclColorimetricParametersMbr 
Tag signature: ‘bcpr’ (62637072h). 
Permitted tag types: tagStructType of type brdfTransformStructure.

The namedColorStructure nmclColorimetricParametersMbr element defines colorimetric BRDF 
parameters. Specifically, it specifies a transform from tint to colorimetric BRDF parameters. See 12.2.1 
for a description of the brdfTransformStructure. A monochrome brdfTransformStructure shall use the 
nmclPcsDataMbr sub‐tag as the source of PCS colour. A monochrome brdfTransformStructure shall not 
be encoded in the profile if the nmclPcsDataMbr sub‐tag is not present. 
12.2.5.2.3 nmclBrdfSpectralMbr 
Tag signature: ‘bspc’ (62737063h). 
Permitted tag types: multiProcessElementsType. 
The namedColorStructure nmclBrdfSpectralMbr element defines a transform in relation to viewing and 
lighting angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and tint 
to the spectrally‐based PCS specified by the spectralPCS field in the profile header. 
The number of input channels to the multiProcessElementsType‐based tag shall be five. The order and 
encoding of the BRDF and device channels provided to the multiProcessElementsType are shown in 
Table 138. 
The domain of Tint values input to this multiProcessElementsType based tag shall include the tint value 
of zero. There shall therefore be no reference or use of a tnt0BrdfSpectralMbr sub‐tag (i.e a sub‐tag with 
a tag signature of ‘bcpr’ (62637072h)) in the tintZeroStructure. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
12.2.5.2.4 nmclBrdfSpectralParamsMbr 
Tag signature: ‘bspr’ (62737072h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
The namedColorStructure nmclBrdfSpectralMbr element defines spectral BRDF parameters. Specifically, 
it specifies a transform from tint to spectral BRDF parameters. See 12.2.1 for a description of the 
brdfTransformStructure. A monochrome brdfTransformStructure shall use the namedColorStructure 
nmclSpectralDataMbr sub‐tag as the source of PCS colour. A monochrome brdfTransformStructure shall 
not be encoded in the profile if the namedColorStructure nmclSpectralDataMbr sub‐tag is not present. 
12.2.5.2.5 nmclNameMbr 
Tag element signature: 'name' (6e616d65h). 
Permitted tag element types: utf8Type. 
Element usage: required. 
The namedColorStructure nmclNameMbr element contains the unique name of the colour to associate 
with the structure data. 
12.2.5.2.6 nmclLocalizedNameMbr 
Tag element signature: 'lcnm' (6c636e6dh). 
Permitted tag element types: multiLocalizedUnicodeType. 
Element usage: optional. 
The namedColorStructure nmclLocalizedNameMbr element contains the localized versions of the name 
of  the  colour  to  associate  with  the  structure  data  that  can  be  used  to  display  the  name  for  various 
locales.

12.2.5.2.7 nmclDeviceDataMbr 
Tag element signature: 'dev ' (64657620h). 
Permitted tag element types: uInt8Number or uInt16Number, float16Numbmer, or float32Number. 
Element usage: optional. 
The namedColorStructure nmclDeviceDataMbr element shall contain a tint array of device values for each 
non‐zero tint used to produce the named colour. The number of entries in the deviceData element tag 
shall agree with the number of entries implied by the dataColorSpace entry in the profile header 
multiplied by the number of tints being defined. If no namedColorStructure nmclTintValuesMbr element 
member is present then tints are assumed to be equally spaced. Otherwise, tint spacing values for each 
nmclDeviceDataMbr vector are provided in the namedColorStructure nmclTintValuesMbr element. 
Intermediate device tint values can be determined using linear interpolation. The value for the 
deviceData zero tint is defined in the associated tintZeroStructure of first element of the containing 
tagArrayType. Linear interpolation is assumed between the zero tint (defined in the tintZeroStructure 
tnt0DeviceDataMbr sub‐tag in 12.2.7.2.1) and the first tint vector in the namedColorStructure 
nmclrDeviceDataMbr sub‐tag. 
12.2.5.2.8 nmclNormalMapMbr 
Tag element signature: 'nmap ' (6e6d6170h). 
Permitted tag element type: embeddedNormalImageType. 
Element usage: optional. 
The namedColorStructure nmclNormalMapMbr element provides a normal map image that can be 
associated with the named colour. 
12.2.5.2.9 nmclPcsDataMbr 
Tag element signature: 'pcs ' (70637320h). 
Permitted tag element types: uInt8Number, uInt16Number, float16Number, or float32Number. 
Element usage: required if PCS values defined in profile header. 
The namedColorStructure nmclPcsDataMbr element shall contain a tint array of pcsData values for each 
non‐zero tint used to produce the named colour. The number of entries in the pcsData element tag shall 
agree with the number of entries implied by the PCS entry in the profile header multiplied by the number 
of tints being defined. If no namedColorStructure nmclrTintValuesMbr element is present then tints are 
assumed to be equally spaced. Otherwise, tint spacing values for each nmclPcsDataMbr vector are 
provided in the namedColorStructure nmclrTintValuesMbr (See 12.2.5.2.13) element. Intermediate 
pcsData tint values can be determined using linear interpolation. The value for the pcsData zero tint is 
defined in the associated tintZeroStructure of the containing tagArrayType. Linear interpolation is 
assumed between the zero tint (defined in the tintZeroStructure tnt0PcsDataMbr sub‐tag in 12.2.7.2.2) 
and the first tint vector in the namedColorStructure nmclPcsDataMbr sub‐tag. 
12.2.5.2.10 nmclSpectralDataMbr 
Tag element signature: 'spec' (73706563h). 
Permitted tag element types: uInt8Number, uInt16Number, float16Number, float32Number, or 
sparseMatrixArrayType. 
Element usage: required if spectralPCS value is non‐zero in profile header. 
The namedColorStructure nmclSpectralDataMbr element shall contain a tint array of spectralData values 
for each non‐zero tint used to produce the named colour. If the spectralPCS entry in the profile header

is a sparseMatrixReflectanceData colour space then the element type shall be sparseMatrixArrayType 
array. Otherwise, the number of entries in the spectralData element tag shall be the same as the number 
of entries implied by the spectralPCS entry in the profile header multiplied by the number of tints being 
defined. If no namedColorStructure nmclTintValuesMbr element member is present then tints shall be 
assumed to be equally spaced. Otherwise, tint spacing values for each nmclSpectralDataMbr vector shall 
be provided in the namedColorStructure nmclTintValuesMbr (See 12.2.5.2.13) element. Intermediate 
spectralData tint values can be determined using linear interpolation. The value for the spectralData zero 
tint is defined in the associated tintZeroStructure of the containing tagArrayType. Linear interpolation is 
assumed between the zero tint (defined in the tintZeroStructure tnt0SpectralDataMbr sub‐tag in 
12.2.7.2.3) and the first tint vector in the namedColorStructure nmclSpectralDataMbr sub‐tag. 
12.2.5.2.11 nmclSpectralOverBlackDataMbr 
Tag element signature: 'spcb' (73706362h). 
Permitted tag element types: uInt8Number, uInt16Number, float16Number, float32Number, or 
sparseMatrixArrayType. 
Element usage: option – when used, spectralPCS value shall be non‐zero in profile header. 
The namedColorStructure nmclSpectralOverBlackDataMbr element shall contain a tint array of 
spectralOverBlackData values for each non‐zero tint used to produce the named colour over a black 
medium. If the spectralPCS entry in the profile header is a sparseMatrixReflectanceData colour space then 
the element type shall be sparseMatrixArrayType array. Otherwise, the number of entries in the 
nmclSpectralOverBlackDataMbr element tag shall be the same as the number of entries implied by the 
spectralPCS entry in the profile header multiplied by the number of tints being defined. If no 
namedColorStructure nmclTintValuesMbr element member is present, then tints are assumed to be 
equally spaced. Otherwise, tint spacing values for each nmclSpectralOverBlackDataMbr vector are 
provided in the namedColorStructure nmclrTintValusMbr (see 12.2.5.2.13) element. Intermediate 
spectralOverBlackData tint values can be determined using linear interpolation. The value for the 
spectralOverBlackData zero tint is defined in the associated tintZeroStructure of the containing 
tagArrayType. Linear interpolation is assumed between the zero tint (defined in the tintZeroStructure 
tnt0SpectralOverBlackDataMbr sub‐tag in 12.2.7.2.4) and the first tint vector in the namedColorStructure 
nmclSpectralOverBlackDataMbr Sub‐tag. 
12.2.5.2.12 nmclSpectralOverGrayDataMbr 
Tag element signature: 'spcg' (73706367h). 
Permitted tag element types: uInt8Number, uInt16Number, float16Number, float32Number, or 
sparseMatrixArrayType. 
Element usage: option – when used, spectralPCS value shall be non‐zero in profile header. 
The namedColorStructure nmclSpectralOverGrayDataMbr element shall contain a tint array of 
spectralOverGrayData values for each non‐zero tint used to produce the named colour over a gray 
medium. If the spectralPCS entry in the profile header is a sparseMatrixReflectanceData colour space then 
the element type shall be sparseMatrixArrayType array. Otherwise, the number of entries in the 
nmclSpectralOverGrayDataMbr element tag shall be the same as the number of entries implied by the 
spectralPCS entry in the profile header multiplied by the number of tints being defined. If no 
namedColorStructure nmclTintValuesMbr element is present, then tints are assumed to be equally 
spaced. Otherwise, tint spacing values for each spectralOverBlackData vector are provided in the 
namedColorStructure nmclTintValuesMbr (see 12.2.5.2.13) element. Intermediate spectralOverGrayData 
tint values can be determined using linear interpolation. The value for the spectralOverGrayData zero tint 
is defined in the associated tintZeroStructure of the containing tagArrayType. Linear interpolation is 
assumed between the zero tint (defined in the tintZeroStructure tnt0SpectralOverGrayDataMbr sub‐tag 
in 12.2.7.2.5) and the first tint vector in the namedColorStructure nmclSpectralOverGrayDataMbr sub‐tag.

12.2.5.2.13 nmclTintValuesMbr 
Tag element signature: 'tint' (74696e74h). 
Permitted tag element types: uInt8Number or uInt16Number or float32Number. 
Element usage: optional. 
The namedColorStructure nmclTintValuesMbr element can contain an array of tint values for each tint 
defined for a named colour. Each element in the array defines the associated tint value for each position 
in the vector arrays of sub‐tag elements in a namedColorStructure. 
The number of values this array shall correspond to the number of vector entries in the 
nmclDeviceDataMbr (12.2.5.2.7), nmclPcsDataMbr (12.2.5.2.9), nmclSpectralDataMbr (12.2.5.2.10) 
nmclSpectralOverBlackDataMbr (12.2.5.2.11), or nmclSpectralOverGrayDataMbr (12.2.5.2.12) sub‐tags (if 
they exist). If the namedColorStructure nmclTintValuesMbr element is not present for a named colour 
then equal spacing of tint values is assumed for the nmclDeviceDataMbr, nmclPcsDataMbr, 
nmclSpectralDataMbr, nmclSpectralOverBlackDataMbr, and nmclSpectralOverGrayDataMbr sub‐tags. 
The nmclTintValuesMbr array shall be a monotonically increasing array that represents tint values for the 
first non‐zero tint through a maximum amount of the named colour. The named colour tint can ranging 
from 1 to 255 for uInt8Number encoding, 1 to 65 535 for uInt16Number encoding or greater than 0,0 to 
1,0 for float16Number and float32Number encoding. The zero tint value shall be defined in the associated 
tintZeroStructure of the containing tagArrayType. 
12.2.6 pccStructure