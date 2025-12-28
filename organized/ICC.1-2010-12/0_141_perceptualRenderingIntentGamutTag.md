# 0.141 perceptualRenderingIntentGamutTag 

This tag, which is used for generating the ICC-absolute colorimetric intent, specifies the chromatically adapted 
nCIEXYZ tristimulus values of the media white point. When the measurement data used to create the profile 
were specified relative to an adopted white with a chromaticity different from that of the PCS adopted white, 
the media white point nCIEXYZ values shall be adapted to be relative to the PCS adopted white chromaticity 
using the chromaticAdaptationTag matrix, before recording in the tag. For capture devices, the media white 
point is the encoding maximum white for the capture encoding. For displays, the values specified shall be 
those of the PCS illuminant as defined in 7.2.16. 
See Clause 6 and Annex A for a more complete description of the use of the media white point. 
9.2.35 namedColor2Tag 
Tag signature: ‘ncl2’ (6E636C32h) 
Permitted tag type: namedColor2Type 
This tag contains the named colour information providing a PCS and optional device representation for a list of 
named colours. 
9.2.36 outputResponseTag 
Tag signature: ‘resp’ (72657370h) 
Permitted tag type: responseCurveSet16Type 
This tag describes the structure containing a description of the device response for which the profile is 
intended. The content of this structure is described in 10.19. 
NOTE 
The user’s attention is called to the possibility that the use of this tag for device calibration can require use of 
an invention covered by patent rights. By publication of this 
, no position is taken with respect to the 
validity of this claim or of any patent rights in connection therewith. The patent holder has, however, filed a statement of 
willingness to grant a license under these rights on reasonable and non-discriminatory terms and conditions to applicants 
desiring to obtain such a license. Details can be obtained from the International Color Consortium (1899 Preston White 
Drive, Reston, Virginia 20191-4367, USA). See Introduction. 
ICC specification
9.2.37 perceptualRenderingIntentGamutTag 
Tag signature: ‘rig0’ (72696730h) 
Permitted tag type: signatureType 
There is only one standard reference medium gamut, as defined in ISO 12640-3. When the signature is 
present, the specified gamut is defined to be the reference medium gamut for the PCS side of both the A2B0 
and B2A0 tags, if they are present. If this tag is not present, the perceptual rendering intent reference gamut is 
unspecified. 
The standard PCS reference medium gamut signatures that shall be used are listed in Table 27: 
Table 27 — Perceptual rendering intent gamut 
PCS reference medium gamut 
Signature 
Hex encoding 
Perceptual reference medium gamut 
‘prmg’ 
70726D67h 
 
NOTE 1 
Because the perceptual intent is the typical default rendering intent, it is most important to use the PRMG for 
this rendering intent. 
NOTE 2 
It is possible that the ICC will define other signature values in the future.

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