# 9.2.103 MToS3Tag

Tag signature: ‘M2S3’ (4d325333h). 
Permitted tag type: multiProcessElementsType. 
This tag provides a transformation using a multiProcessElementsType (see 10.2.16) tag that converts 
from multiplex channel values to spectral PCS values for the absolute rendering intent. 
The number of data channels provided to the transform shall match the number of channels associated 
with the MCS field in the Profile header. MCS connection shall result in multiplex channel values for 
channels with matching multiplex type identifications (see 9.2.85). Channels that have no multiplex type 
identification match with the source MCS shall be processed with the value as input from the associated 
channel in the multiplexDefaultValuesTag (see 9.2.84) or a zero multiplex channel value if this tag is not 
present. 
The number of data channels resulting from the transform shall match the number of channels defined 
by the spectralPCS field in the Profile header.

If this tag is not present then absolute spectral processing shall be performed by using the relative 
MToB1Tag and then adjusting the PCS values by the media white point. 
9.2.104 namedColorTag 
Tag signature: ‘nmcl’ (6e6d636ch). 
Permitted tag type: tagArrayType as a namedColorArray. 
Named colour information is provided as a namedColorArray (see 13.2.1) defined as a tagArrayType of 
tintZeroStructure and namedColorStructure elements. Information related to a named colour can include 
PCS and as optional device representation for a list of named colours. The first element in the array shall 
be a tintZeroStructure which corresponds to colour values when a zero tint of any named colour is used. 
See 12.2.7 for a complete description of contents and usage of a tintZeroStructure. Succeeding elements 
shall be defined as a namedColorStructure. See 12.2.5 for a complete description of contents and usage 
of a namedColorStructure. 
 
9.2.105  perceptualRenderingIntentGamutTag 
Tag signature: ‘rig0’ (72696730h). 
Permitted tag type: signatureType. 
There is only one standard reference medium gamut, defined according to ISO 12640‐3. When the 
signature is present, the specified gamut is defined to be the reference medium gamut for the PCS side of 
both the AToB0 and BToA0 tags, if they are present. If this tag is not present the perceptual rendering 
intent reference gamut is unspecified. 
The standard PCS reference medium gamut signatures that shall be used are listed in Table 35: 
Table 35 — Perceptual rendering intent gamut 
Name 
Signature 
Hexadecimal 
encoding 
Perceptual reference medium gamut 
‘prmg’ 
70726D67h 
Because the perceptual intent is the typical default rendering intent, the PRMG should be considered for 
this rendering intent. 
NOTE 
It is possible that the ICC will define other signature values in the future. 
9.2.106  profileDescriptionTag 
Tag signature: ‘desc’ (64657363h). 
Permitted tag type: multiLocalizedUnicodeType. 
Structure containing invariant and localizable versions of the profile description for display. The content 
of this structure is described in 10.2.15. This invariant description has no fixed relationship to the actual 
profile disk file name. 
NOTE 
It is helpful if an identification of the characterization data that was used in the creation of the profile is 
included in the profileDescriptionTag (e.g. "based on CGATS TR 001"[3]). 
9.2.107  profileSequenceInformationTag 
Tag signature: ‘psin’ (7073696eh). 
Permitted tag type: tagArrayType with an array type identifier of 'pinf' (70696e66h).

The profileSequenceInformationTag shall contain a profileInfoArray (see 13.2.2) which contains an array 
of profileInfoStructure structures that each contain information about a profile. The successive elements 
of the array provide a description of the successive profiles in a sequence from source to destination. The 
profileSequenceInformation tag is typically used with the DeviceLink profile. See 12.2.6 for a complete 
description of contents and usage of a profileInfoStructure. 
9.2.108  referenceNameTag 
Tag Signature: ‘rfnm’ (72666e6dh). 
Tag Type: utf8Type. 
This text shall contain the Reference name for the three component encoding. This may correspond to 
the Reference Name field in the 3‐component colour encoding registry on the ICC website 
(http://www.color.org). 
When the three component colour encoding profile utilizes a standardized colour space encoding, the 
elements of the colorEncodingParamsTag can be assumed and any elements existing in the 
colorEncodingParamsTag shall be considered as overrides of the default values. 
If the referenceName tag solely contains the text “ISO 22028‐1” (quotes excluded) then the profile shall 
uniquely define the necessary parameters in the colorEncodingParamsTag. In this case the 
colorEncodingParamsTag shall be included and all elements shall be fully defined for the colour space. 
Additionally, the colorSpaceNameTag shall exist and define the assumed reference name for the colour 
space encoding. 
9.2.109  saturationRenderingIntentGamutTag 
Tag signature: ‘rig2’ (72696732h). 
Permitted tag type: signatureType. 
This tag is fully specified by ISO 15076‐1. 
9.2.110 sourcePccTag 
Tag signature: ‘sPCC’ (73504343h). 
Permitted tag types: tagStructType of type pccStructure. 
This tag defines a structure containing default sub‐tag overrides of the default PCC data and tags used for 
connecting the source PCS (associated with the data header field) of an abstract profile.  
These overrides shall be used when a CMM does not use external PCC overrides for the source PCS 
connection, and all requirements related to PCC processing shall equally apply to members of the 
pccStructure. 
Overrides provided by the pccStructure include: a definition of the illuminant colorimetry (normally 
provided by the profile header), spectralViewingConditions (providing definitions of the observer and 
illuminant), the customToStandardPCC transform, and the standardToCustomPCC transform. 
When this tag is not present in an abstract profile then default PCC data and tags associated with the PCS 
field of the profile header shall be used for PCS connection as needed. 
9.2.111  spectralViewingConditionsTag 
Tag signature: ‘svcn’ (7376636eh). 
Permitted Tag types: spectralViewingConditionsType. 
The reference colorimetric observer and the reference illuminant are defined in this tag. When this tag is 
present it describes the viewing conditions associated with both the colorimetric and spectral PCS. The 
content of this structure is described in 10.2.21.

The colorimetric observer type and illuminant type fields of this structure provide information that shall 
be used for the purposes of matching viewing conditions of profiles and determining the PCS conversion 
transforms to use for PCS processing. The correlated colour temperature field is also used for the 
purposes of matching viewing conditions when the illuminant type value is “Black body defined by CCT “ 
(00000009h) or “Daylight defined by CCT “ (0000000Ah). 
9.2.112  spectralWhitePointTag 
Tag signature: ‘swpt’ (73777074h). 
Permitted tag type: float16ArrayType, float32ArrayType, uInt16ArrayType. 
This tag is required when the spectral PCS is non‐zero to define the PCS for the white point associated 
with the data in the profile. The number of entries in the array shall match the number of entries implied 
by the spectral PCS that is being used. 
This tag is used when converting absolute spectral measurement data to relative spectral measurement 
data or relative spectral measurement data to absolute spectral measurement data. 
9.2.113  standardToCustomPccTag 
Tag signature: 's2cp' (73326370h). 
Permitted Tag types: multiProcessElementsType. 
This tag provides the transform needed to convert from the colorimetry defined by the1931 standard 
colorimetric observer with a D50 illuminant to the colorimetry defined by the observer and illuminant 
defined in the spectralViewingConditionsTag. The multiProcessElementsType structure shall define a 
sequence of one or more transforms that performs this conversion. 
The number of both the input and output channels of the transform shall be three. 
9.2.114  surfaceMapTag 
Tag signature: ‘smap’ (736d6170h). 
Permitted tag type: embeddedNormalImageType or embeddedHeightImageType. 
This tag allows a normal map or height map to be associated with surface characteristics of all colours 
specified by the encapsulating profile. 
9.2.115  technologyTag 
Tag signature: ‘tech’ (74656368h). 
Permitted tag type: signatureType. 
Values for this tag are specified by either ISO 15076‐1 or separate profile class specifications.