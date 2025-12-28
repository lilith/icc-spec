# 6.4.33 profileSequenceDescTag

File Format for Color Profiles
© 2001 ICC
– 35 –
Spec ICC.1:2001-04
Preview transformation from PCS to device space and back to the PCS: 8-bit or 16-bit data.   The process-
ing mechanisms are described in 6.5.7 and 6.5.8.
6.4.30  preview1Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘pre1’  (70726531h)
Preview transformation from the PCS to device space and back to the PCS: 8-bit or 16-bit data.   The pro-
cessing mechanisms are described in 6.5.7 and 6.5.8.
6.4.31  preview2Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘pre2’  (70726532h)
Preview transformation from PCS to device space and back to the PCS: 8-bit or 16-bit data.   The process-
ing mechanisms are described in 6.5.7 and 6.5.8.
6.4.32  profileDescriptionTag
Tag Type:  textDescriptionType
Tag Signature:  ‘desc’  (64657363h)
Structure containing invariant and localizable versions of the profile description for display. The content of
this structure is described in 6.5.17. This invariant description has no fixed relationship to the actual profile
disk file name.
6.4.33  profileSequenceDescTag
Tag Type:  profileSequenceDescType
Tag Signature:  ‘pseq’  (70736571h)
Structure containing a description of the profile sequence from source to destination, typically used with
the DeviceLink profile. The content of this structure is described in 6.5.12.
6.4.34  ps2CRD0Tag
Tag Type:  dataType
Tag Signature:  ‘psd0’  (70736430h)
PostScript Level 2 Type 1 color rendering dictionary (CRD) for the Perceptual rendering intent. This tag
provides the dictionary operand to the setcolorrendering operator. This tag can be used in conjunction with
the setcolorrendering operator on any PostScript Level 2 device.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.35  ps2CRD1Tag
Tag Type:  dataType
Tag Signature:  ‘psd1’  (70736431h)