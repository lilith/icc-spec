# 12.2.8.1 General

Structure Type Identifier: 'tnt0' (746e7430h). 
The tintZeroStructure is used by the namedColorTag (see 9.2.57), which contains a namedColorArray 
(see 13.2.1) defined as a tagArrayType with a single tintZeroStucture followed by additional 
namedColorStructure elements. Publically defined element sub‐tag members of a tintZeroStructure are 
shown in Table 140. Descriptions for each sub‐tag member can be found in 12.2.7.2. 
Table 140 — tintZeroStructure element sub‐tags 
Id 
Signature 
Description 
Sub‐tag type 
Use 
tnt0DeviceDataMbr 
'dev ' 
(64657620h) 
Device values 
used to reproduce 
zero tint (see 
12.2.7.2.1) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
May be present 
tnt0PcsDataMbr 
'pcs ' 
(70637320h) 
PCS values 
associated with 
zero tint (see 
12.2.7.2.2) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
Shall be present if 
PCS field is non‐
zero in profile 
header 
tnt0SpectralDataMbr 
'spec' 
(73706563h) 
Spectral values 
associated with 
zero tint (see 
12.2.7.2.3) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
sparseMatrixArrayType 
Shall be present if 
spectralPCS field is 
non‐zero in profile 
header 
tnt0SpectralOverBlack
DataMbr 
'spcb' 
(73706362h) 
Spectral values 
associated with 
colour 
overprinted on 
black medium 
(see 12.2.7.2.4) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
sparseMatrixArrayType 
May be present – if 
present, 
spectralPCS field 
shall be non‐zero 
in profile header 
tnt0SpectralOverGray
DataMbr 
'spcg' 
(73706367h) 
Spectral values 
associated with 
colour 
overprinted on 
gray medium (see 
12.2.7.2.5) 
uInt8Number 
uInt16Number 
float16Number 
float32Number 
sparseMatrixArrayType 
May be present – if 
present, 
spectralPCS field 
shall be non‐zero 
in profile header 
12.2.8.2 tintZeroStructure sub‐tag member elements 
12.2.8.2.1 tnt0DeviceDataMbr 
Tag element signature: 'dev' (64657620h). 
Permitted tag element types: uInt8Number or uInt16Number, float16Number or float32Number. 
Element usage: optional. 
The tintZeroStructure tnt0DeviceDataMbr element shall contain an array of deviceData sample values 
used to define the zero tint used to estimate named colour tints. The number of entries in the 
tnt0DeviceDataMbr element tag shall agree with the number of entries implied by the dataColorSpace 
entry in the profile header. Near zero tint deviceData values are determined using the tnt0DeviceDataMbr

sub‐tag element in the tintZeroStructure in combination with the nmclDeviceDataMbr sub‐tag element in 
namedColorStructure (see 12.2.5.2.7). 
12.2.8.2.2 tnt0PcsDataMbr 
Tag element signature: 'pcs ' (70637320h). 
Permitted tag element types: uInt8Number or uInt16Number, float16Number, or float32Number. 
Element usage: required if PCS values defined in profile header. 
The tintZeroStructure tnt0PcsDataMbr element shall contain an array of pcsData sample values used to 
define the zero tint used to estimate named colour tints. The number of entries in the tnt0PcsDataMbr 
element tag shall agree with the number of entries implied by the PCS entry in the profile header. Near 
zero tint pcsData values are determined using the tnt0PcsDataMbr sub‐tag element in the 
tintZeroStructure in combination with the nmclPcsDataMbr sub‐tag element in a namedColorStructure 
(See 12.2.5.2.9). 
12.2.8.2.3 tnt0SpectralDataMbr 
Tag element signature: 'spec' (73706563h). 
Permitted tag element types: uInt8Number or uInt16Number or float16number or float32Number or 
sparseMatrixArrayType. 
Element usage: required if spectralPCS value is non‐zero in profile header. 
The tintZeroStructure tnt0SpectralDataMbr element shall contain the array of spectralData sample values 
used to define the zero tint used to estimate named colour tints. If the spectralPCS entry in the profile 
header is a sparseMatrixReflectanceData colour space then the element type shall be 
sparseMatrixArrayType. Otherwise, the number of entries in the tnt0SpectralDataMbr element tag shall 
be the same as the number of entries implied by the spectralPCS entry in the profile header. Near zero 
tint spectralData values are determined using the tnt0SpectralDataMbr sub‐tag element in the 
tintZeroStructure 
in 
combination 
with 
the 
nmclSpectralDataMbr 
sub‐tag 
element 
in 
a 
namedColorStructure (see 12.2.5.2.10). 
12.2.8.2.4 tnt0SpectralOverBlackDataMbr 
Tag element signature: 'spcb' (73706362h). 
Permitted tag element types: uInt8Number or uInt16Number or float16number or float32Number or 
sparseMatrixArrayType. 
Element usage: Optional – required when nmclSpectralOverBlackDataMbr sub‐tags are used in other 
namedColorStructures in the namedColorArray. 
The 
tintZeroStructure 
tnt0SpectralOverBlackDataMbr 
element 
shall 
contain 
the 
array 
of 
spectralOverBlackData sample values used to define the zero tint used to estimate named colour tints 
over a black medium. When this tag is used the spectralPCS value shall be defined in the profile header. 
If the spectralPCS entry in the profile header is a sparseMatrixReflectanceData colour space then the 
element type shall be sparseMatrixArrayType. Otherwise, the number of entries in the 
tnt0SpectralOverBlackDataMbr element tag shall agree with the number of entries implied by the 
spectralPCS entry in the profile header. Near zero tint spectralOverBlackData values are determined 
using the tnt0SpectralOverBlackDataMbr sub‐tag element in the tintZeroStructure in combination with 
the nmclSpectralOverBlackDataMbr sub‐tag element in a namedColorStructure (See 12.2.5.2.11). 
 
12.2.8.2.5 tnt0SpectralOverGrayDataMbr 
Tag element signature: 'spcg' (73706367h).

Permitted tag element types: uInt8Number or uInt16Number or float16number or float32Number or 
sparseMatrixArrayType. 
Element usage: Optional – required when nmSpectralOverGrayDataMbr sub‐tags are used in other 
namedColorStructures in the namedColorArray. 
The 
tintZeroStructure 
tnt0SpectralOverGrayDataMbr 
element 
shall 
contain 
the 
array 
of 
spectralOverGrayData sample values used to define the zero tint used to estimate named colour tints over 
a gray medium. When this tag is used the spectralPCS value shall be defined in the profile header. If the 
spectralPCS entry in the profile header is a sparseMatrixReflectanceData colour space then the element 
type shall be sparseMatrix array. Otherwise, the number of entries in the tnt0SpectralOverGrayDataMbr 
element tag shall agree with the number of entries implied by the spectralPCS entry in the profile header. 
Near zero tint spectralOverGrayData values are determined using the tnt0SpectralOverGrayDataMbr sub‐
tag element in the tintZeroStructure in combination with the nmclSpectralOverGrayDataMbr sub‐tag 
element in a namedColorStructure (see 12.2.5.2.12).