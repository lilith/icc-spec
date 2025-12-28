# 0.147 profileSequenceIdentifierTag 

9.2.38 preview0Tag 
Tag signature: ‘pre0’ (70726530h) 
Permitted tag types: lut8Type or lut16Type or lutAToBType or lutBToAType 
This tag contains the preview transformation from PCS to device space and back to the PCS. This tag 
contains the combination of tag B2A0 and tag A2B1, or equivalent transforms. The processing mechanisms 
are described in lut8Type or lut16Type or lutAToBType or lutBToAType (see 10.8, 10.9, 10.10 and 10.11). 
9.2.39 preview1Tag 
Tag signature: ‘pre1’ (70726531h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
This tag defines the preview transformation from PCS to device space and back to the PCS. This tag contains 
the combination of tag B2A1 and tag A2B1, or equivalent transforms. The processing mechanisms are 
described in lut8Type or lut16Type or lutAToBType or lutBToAType (see 10.8, 10.9, 10.10 and 10.11). 
9.2.40 preview2Tag 
Tag signature: ‘pre2’ (70726532h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
This tag contains the preview transformation from PCS to device space and back to the PCS. This tag 
contains the combination of tag B2A2 and tag A2B1, or equivalent transforms. The processing mechanisms 
are described in lut8Type or lut16Type or lutAToBType or lutBToAType (see 10.8, 10.9, 10.10 and 10.11). 
9.2.41 profileDescriptionTag 
Tag signature: ‘desc’ (64657363h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the profile description for 
display. The content of this structure is described in 10.13. This invariant description has no fixed relationship 
to the actual profile disk file name. 
NOTE 
It is helpful if an identification of the characterization data that was used in the creation of the profile is 
included in the profileDescriptionTag (e.g. “based on CGATS TR 001”)[10]. See also 8.2.11. 
9.2.42 profileSequenceDescTag 
Tag signature: ‘pseq’ (70736571h) 
Permitted tag type: profileSequenceDescType 
This tag describes the structure containing a description of the profile sequence from source to destination, 
typically used with the DeviceLink profile. The content of this structure is described in 10.17. 
9.2.43 profileSequenceIdentifierTag 
Tag signature: ‘psid’ (70736964h) 
Permitted tag type: profileSequenceIdentifierType

This tag describes the structure containing information for identification of the profiles used in a sequence. 
This tag is typically used in DeviceLink profiles to identify the original profiles that were combined to create the 
final profile. 
9.2.44 redMatrixColumnTag 
Tag signature: ‘rXYZ’ (7258595Ah) 
Permitted tag type: XYZType 
This tag contains the first column in the matrix, which is used in matrix/TRC transforms. 
9.2.45 redTRCTag 
Tag signature: ‘rTRC’ (72545243h) 
Permitted tag types: curveType or parametricCurveType 
This tag contains the red channel tone reproduction curve. The first element represents no colorant (white) or 
phosphor (black) and the last element represents 100 % colorant (red) or 100 % phosphor (red).  
9.2.46 saturationRenderingIntentGamutTag 
Tag signature: ‘rig2’ (72696732h) 
Permitted tag type: signatureType 
There is only one standard reference medium gamut, as defined in ISO 12640-3. When the signature is 
present, the specified gamut is defined to be the reference medium gamut for the PCS side of both the A2B2 
and B2A2 tags, if they are present. If this tag is not present, the saturation rendering intent reference gamut is 
unspecified. The standard PCS reference medium gamut signatures that shall be used are listed in Table 28. 
Table 28 — Saturation rendering intent gamut 
PCS reference medium gamut 
Signature 
Hex encoding 
Perceptual reference medium gamut 
‘prmg’ 
70726D67h 
 
NOTE 
It is possible that the ICC will define other signature values in the future. 
9.2.47 technologyTag 
Tag signature: ‘tech’ (74656368h) 
Permitted tag type: signatureType 
The device technology signatures that shall be used are listed in Table 29.