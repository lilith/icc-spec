# 12.2.2.1 General

Structure Type signature identifier: ‘cinf’ (63696e66h). 
A colorInfoStructure is used by the colorantTableTag and colorantOutTableTag to define relevant 
information about the colorants used by the profile. Publically defined elements for sub‐tag members of 
a colorantInfoStructure are shown in Table 130. Descriptions for each sub‐tag member can be found in 
12.2.2.2. 
Table 130 — colorantInfoStructure element sub‐tags 
Member 
Signature 
Description 
Sub‐tag type 
Use 
cinfNameMbr 
'name' 
(6e616d65h) 
Name of named 
colour (see 
12.2.2.2.1) 
utf8Type 
Shall be present 
cinfLocalizedNames
Mbr 
'lcnm' 
(6c636e6dh) 
Localized names of 
Named colour (see 
12.2.2.2.2) 
multiLocalizedUnicodeT
ype 
May be present 
cinfPcsDataMbr 
'pcs ' 
(70637320h) 
PCS values 
associated with 
colour (see 
12.2.2.2.3) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
May be present 
cinfSpectralDataMbr 
'spec' 
(73706563h) 
Spectral values 
associated with 
colour (see 
12.2.2.2.4) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
sparseMatrixArrayType 
May be present 
when non‐zero 
spectralPCS defined 
in profile header 
12.2.2.2 colorantInfoStructure sub‐tag member elements 
12.2.2.2.1 cinfNameMbr 
Tag element signature: 'name' (6e616d65h). 
Permitted tag element types: utf8Type. 
Element usage: required. 
The colorantInfoStructure cinfNameMbr element contains the unique name of the colour to associate with 
the structure data.

12.2.2.2.2 cinfLocalizedNameMbr 
Tag element signature: 'lcnm' (6c636e6dh). 
Permitted tag element types: multiLocalizedUnicodeType. 
Element usage: optional. 
The colorantInfoStructure cinfLocalizedNameMbr element contains the localized versions of the name of 
the colour to associate with the structure data that can be used to display the name for various locales. 
12.2.2.2.3 cinfPcsDataMbr 
Tag element signature: 'pcs ' (70637320h). 
Permitted tag element types: uInt8Number, uInt16Number, float16Number, or float32Number. 
Element usage: required if PCS values defined in profile header. 
The colorantInfoStructure cinfPcsDataMbr element shall contain a set of colorimetric PCS values to 
associate with the colorantInfoStructure. The number of entries and encoding of the values in the pcsData 
element tag shall agree with the number of entries and encoding implied by the pcsColorSpace entry in 
the profile header. If either the pcsColorSpace is zero or the profile is a DeviceLink profile then the 
number of entries shall be three and the encoding shall be assumed to be PCSLAB for the 1931 standard 
observer under D50 illumination. 
12.2.2.2.4 cinfSpectralDataMbr 
Tag element signature: 'spec' (73706563h). 
Permitted tag element types: uInt8Number, uInt16Number, float16Number, float32Number or 
sparseMatrixArrayType. 
Element usage: required if spectralPCS value is defined in profile header. 
The colorantInfoStructure cinfSpectralDataMbr element shall contain a set of spectral values to associate 
with 
the 
colorantInfoStructure. 
If 
the 
spectralPCS 
entry 
in 
the 
profile 
header 
is 
a 
sparseMatrixReflectanceData colour space then the element type shall be a sparseMatrix. Otherwise, the 
number of entries in the cinfSpectralDataMbr element tag shall be the same as the number of entries 
implied by the spectralPCS entry in the profile header. 
12.2.3 colorEncodingParamsStructure