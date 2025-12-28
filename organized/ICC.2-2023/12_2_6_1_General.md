# 12.2.6.1 General

Structure Type Identifier: 'pcc ' (70636320h). 
The pccStructure is used by the sourcePccTag (see 9.2.X) to define alternate default profile conditions for 
the source PCS of abstract profiles. Publicly defined element sub‐tag members of a pccStructure are 
shown in Table Y. Descriptions for each sub‐tag member can be found in 12.2.Z.2. 
Table 139 — pccStructure element tags 
Id 
Signature 
Description 
Sub‐tag type 
Use 
pccCustomToStandardPcc
Mbr 
‘c2sp’ 
(63327370h) 
Alternate transform to 
convert custom (PCC) 
colorimetry to standard 
colorimetry (see 
12.2.Z.2.1) 
multiProcessElements
Type 
Required if 
pccCustom
ToStandard
PCCMbr 
defines 
non‐
standard 
PCS 
pccIlluminantMbr 
‘iXYZ’ 
(6958595ah) 
Alternate illuminant XYZ 
colorimetry (see 
12.2.Z.2.2) 
XYZNumber 
Required 
pccMediaWhitePointMbr 
‘mwpt’ 
(6d777074h) 
Alternate Media White 
Point XYZ (see 
12.2.Z.2.3) 
XYZNumber 
Required 
pccSpectralViewingConditi
onsMbr 
‘svcn’ 
(7376636eh) 
Alternate spectral 
viewing conditions (see 
12.2.Z.2.4) 
spectralViewindCondi
tionsType 
May be 
present 
pccStandardToCustomPcc
Mbr 
‘s2cp’ 
(73326370h) 
Alternate transform to 
convert standard 
colorimetry to custom 
multiProcessElements
Type 
Required if 
pccCustom
ToStandard
PCCMbr

(PCC) colorimetry (see 
12.2.Z.2.5) 
defines 
non‐
standard 
PCS 
 
12.2.6.2 pccStructure sub‐tag member elements 
12.2.6.2.1 pccCustomToStandardPccMbr 
Tag signature: ‘c2sp’ (63327370h). 
Permitted tag types: multiProcessElementsType. 
The alternate pccCustomToStandardPccMember element shall provide an alternate default transform 
needed to convert from the colorimetry defined by the observer and illuminant defined in the 
pccSpectralViewingConditionsMbr element to the colorimetry defined by the CIE 1931 Standard 
Colorimetric Observer with a D50 illuminant. The multiProcessElementsType structure shall define a 
sequence of one or more transforms that performs this conversion. 
The number of both the input and output channels of the transform shall be three. 
12.2.6.2.2 pccIlluminantMbr 
Tag signature: ‘iXYZ’ (6958595ah). 
Permitted tag types: XYZNumber. 
The pccIlluminantMbr element shall contain the nCIEXYZ values of an alternate PCS illuminant. If the 
alternate PCS illuminant is D50, the values shall be X = 0,964 2, Y = 1,0 and Z = 0,824 9 encoded as an 
XYZNumber. If the alternate PCS illuminant is not D50, the values shall correspond to the colorimetry of 
the illuminant as computed using the illuminant and observer values specified in the 
pccSpectralViewingConditionsMbr element, as described in 12.2.Z.4. 
See Annex A for further details. 
NOTE 
These values are the nCIEXYZ values of CIE illuminant D50. 
The precise value of the alternate PCS illuminant depends on the precision and method of computation. 
CIE Publication 15[11] gives a different value for Z, which corresponds to an nCIEXYZ value of 0,825 1. 
Such close approximations should be considered as D50. 
12.2.6.2.3 pccMediaWhitePointMbr 
Tag signature: ‘mwpt’ (6d777074h). 
Permitted tag types: XYZNumber. 
The pccMediaWhitePointMbr element shall be used for generating the ICC‐absolute colorimetric intent, 
conversion when an alternate PCC structure is used.  This member specifies the chromatically adapted 
nCIEXYZ tristimulus values of the media white point based on the observer and illuminant of the 
pccSpectralViewingConditionsMbr element. The pccMediaWhitePointMbr is used for generating either 
the ICC‐absolute colorimetric intent using an ICC‐relative intent tag when an ICC‐absolute colorimetric 
intent tag is not used or the ICC‐relative colorimetric intent using an ICC‐absolute intent tag when an ICC‐
relative colorimetric intent tag is not used.  
12.2.6.2.4 pccSpectralViewingConditionsMbr 
Tag signature: ‘svcn’ (7376636eh). 
Permitted tag types: spectralViewingConditionsType. 
The pccIlluminantMbr element shall define the reference colorimetric observer and the reference 
illuminant for alternate PCS definition. When this element is present it describes the viewing conditions

associated with both an alternate colorimetric and spectral PCS. The content of this structure is described 
in 10.2.21. 
The colorimetric observer type and illuminant type fields of this structure provide information that shall 
be used for the purposes of matching viewing conditions of profiles and determining the alternate PCS 
conversion transforms to use for alternate PCS processing. The correlated colour temperature field is also 
used for the purposes of matching viewing conditions when the illuminant type value is “Black body 
defined by CCT “ (00000009h) or “Daylight defined by CCT “ (0000000Ah). 
12.2.6.2.5 pccStandardToCustomPccMbr 
Tag signature: ‘s2cp’ (73326370h). 
Permitted tag types: multiProcessElementsType. 
The pccStandardToCustomPccMember element shall provide an alternate default transform needed to 
convert from the colorimetry defined by the1931 standard colorimetric observer with a D50 illuminant 
to 
the 
colorimetry 
defined 
by 
the 
observer 
and 
illuminant 
defined 
in 
the 
pccSpectralViewingConditionsMbr element. The multiProcessElementsType structure shall define a 
sequence of one or more transforms that performs this conversion. 
The number of both the input and output channels of the transform shall be three. 
12.2.7 profileInfoStructure