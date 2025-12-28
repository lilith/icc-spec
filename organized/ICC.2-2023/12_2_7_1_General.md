# 12.2.7.1 General

Structure Type Identifier: 'pinf' (70696e66h). 
The profileInfoStructure is used by the profileSequenceInfoTag (see 9.2.102) which contains a 
tagArrayType of profileInfoStructure elements as a profileInfoArray (see 13.2.2). Each entry in the array 
contains information about a profile used in a sequence of profiles. This provides a description of the 
profile sequence from source to destination, typically used with the DeviceLink profile. Each element is 
optional and each has an assumed value defined for each sub‐tag if not present. Publically‐defined 
element sub‐tag members of a profileInfoStructure are shown in Table 139. Descriptions for each sub‐
tag member can be found in 12.2.6.2. 
Table 139 — profileInfoStructure element sub‐tags 
Id 
Signature 
Description 
Sub‐tag type 
Use 
pinfAttributesMbr 
'attr' 
(61747472h) 
Device 
attributes (see 
12.2.6.2.1) 
uInt64Number
May be 
present 
pinfProfileDescMbr 
'pdsc' 
(70647363h) 
Profile 
description (see 
12.2.6.2.2) 
multiLocalizedUnicodeType 
May be 
present 
pinfProfileIDMbr 
'pid ' 
(70696420h) 
Profile ID (see 
12.2.6.2.3) 
uInt8Number array 
May be 
present 
pinfManufacturerDescMbr
'dmnd ' 
(646d6e64h) 
Device 
manufacturer 
description (see 
12.2.6.2.4) 
multiLocalizedUnicodeType 
May be 
present 
pinfManufacturerSigMbr 
'dmns ' 
(646d6e73h) 
Device 
manufacturer 
signature (see 
12.2.6.2.5) 
signatureType
May be 
present 
pinfModelDescMbr 
'dmdd ' 
(646d6464h) 
Device model 
description (see 
12.2.6.2.6) 
multiLocalizedUnicodeType 
May be 
present

Table 139 (continued) 
Id 
Signature 
Description 
Sub‐tag type 
Use 
pinfModelSigMbr 
'mod ' 
(6d6f6420h) 
Device model 
signature (see 
12.2.6.2.7) 
signatureType
May be 
present 
pinfRenderTransformMbr
‘rtrn’ 
(7274726eh) 
Rendering 
intent 
transform ID 
(see 12.2.6.2.8) 
uInt32Number
May be 
present 
pinfTechnologyMbr 
'tech' 
(74656368h) 
Device 
technology (see 
12.2.6.2.9) 
signatureType
May be 
present 
12.2.7.2 profileInfoStructure sub‐tag member elements 
12.2.7.2.1 pinfAttributesMbr 
Tag element signature: 'attr' (61747472h). 
Permitted tag element types: uInt64Number. 
Element usage: optional. 
The profileInfoStructure pinfAttributesMbr element contains information from the device attributes from 
the header of the corresponding profile. Assumed to be zero if element is not present. 
12.2.7.2.2 pinfProfileDescMbr 
Tag element signature: 'pdsc' (70647363h). 
Permitted tag element types: multiLocalizedUnicodeType. 
Element usage: optional. 
The profileInfoStructure pinfProfileDescMbr element contains the contents of the profileDescriptionTag 
from the corresponding profile. If element not present then an empty description is assumed. 
12.2.7.2.3 pinfProfileIDMbr 
Tag element signature: 'pid' (70696420h). 
Permitted tag element types: uInt8Number array of 16 bytes. 
Element usage: optional. 
The profileInfoStructure pinfProfileIDMbr element contains the Profile ID from the header of the 
corresponding profile. If the corresponding profile contains a Profile ID in the Profile Header, it shall be 
used in the Profile Identifier structure. If the profile does not contain a Profile ID in the Profile Header, 
then either this element can be excluded, or an all‐zero Profile ID or a computed Profile ID shall be used. 
The ProfileID is assumed to be zero filled if the element is not present. 
12.2.7.2.4 pinfManufacturerDescMbr 
Tag element signature: 'dmnd' (646d6e64h). 
Permitted tag element types: multiLocalizedUnicodeType. 
Element usage: optional. 
The profileInfoStructure pinfManufacturerDescMbr element contains contents of the deviceMfgDescTag 
from the corresponding profile. If the element not present then an empty description is assumed.

12.2.7.2.5 pinfManufacturerSigMbr 
Tag element signature: 'dmns' (646d6e73h). 
Permitted tag element types: signatureType. 
Element usage: optional. 
The profileInfoStructure pinfManufacturerSigMbr element contains information from the device model 
from the header of the corresponding profile. Assumed to be zero if the element is not present. 
12.2.7.2.6 pinfModelDescMbr 
Tag element signature: 'dmdd' (646d6464h). 
Permitted tag element types: multiLocalizedUnicodeType. 
Element usage: optional. 
The profileInfoStructure pinfoModelDescMbr element contains the contents of the deviceModelDescTag 
from the corresponding profile. If the element not present then an empty description shall be assumed. 
12.2.7.2.7 pinfModelSigMbr 
Tag element signature: 'mod' (6d6f6420h). 
Permitted tag element types: signatureType. 
Element usage: optional. 
The profileInfoStructure pinfModelSigMbr element contains information from the device model from the 
header of the corresponding profile. Assumed to be zero if the element is not present. 
12.2.7.2.8 pinfRenderingTransformMbr 
Tag element signature: ‘rtrn’ (7274726eh). 
Permitted tag element types: uInt32Number. 
Element usage: optional. 
The profileInfoStructure pinfRenderingTransformMbr element defines the rendering intent transform 
from the corresponding profile that was used to establish the combined transform. The value of the 
uInt32Number shall be one of the values in Table 20. 
If this sub‐tag is not present then the rendering intent transform shall be defined by the rendering intent 
field in the profile header (see 7.2.17). 
12.2.7.2.9 pinfTechnologyMbr 
Tag element signature: 'tech' (74656368h). 
Permitted tag element types: signatureType. 
Element usage: optional. 
The profileInfoStructure pinfTechnologyMbr element contains contents of the technologyTag from the 
corresponding profile. If not present, then a zero technology signature shall be assumed.

12.2.8 tintZeroStructure