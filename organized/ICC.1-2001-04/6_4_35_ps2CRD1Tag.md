# 6.4.35 ps2CRD1Tag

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

File Format for Color Profiles
© 2001 ICC
– 36 –
Spec ICC.1:2001-04
PostScript Level 2 Type 1 CRD for the media-relative Colorimetric rendering intent. This tag provides the
dictionary operand to the setcolorrendering operator. This tag can be used in conjunction with the
setcolorrendering operator on any PostScript Level 2 device.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.36  ps2CRD2Tag
Tag Type:  dataType
Tag Signature:  ‘psd2’  (70736432h)
PostScript Level 2 Type 1 CRD for the Saturation rendering intent. This tag provides the dictionary oper-
and to the setcolorrendering operator. This tag can be used in conjunction with the setcolorrendering oper-
ator on any PostScript Level 2 device.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.37  ps2CRD3Tag
Tag Type:  dataType
Tag Signature:  ‘psd3’  (70736433h)
PostScript Level 2 Type 1 CRD for the ICC-Absolute Colorimetric rendering intent. This tag provides the
dictionary operand to the setcolorrendering operator. This tag can be used in conjunction with the
setcolorrendering operator on any PostScript Level 2 device.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.38  ps2CSATag
Tag Type:  dataType
Tag Signature:  ‘ps2s’  (70733273h)
PostScript Level 2 color space array. This tag provides the array operand to the setcolorspace operator.
For color spaces that fit within the original PostScript Level 2 device independent color model no operator
verification need be performed. For color spaces that fit only within extensions to this model, operator veri-
fication is first required. An example of this would be for Calibrated CMYK input color spaces which are
supported via an extension. In such cases where the necessary PostScript Level 2 support is not available,
PostScript Level 1 color spaces, such as DeviceCMYK, can be used, or the colors can be converted on the
host using a CMS. In the latter case, the PostScript Level 1 color operators are used to specify the device
dependent (pre-converted) colors. The PostScript contained in this tag expects the associated color values
instantiated either through setcolor or image to be in the range [0, 1].
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.39  ps2RenderingIntentTag
Tag Type:  dataType
Tag Signature:  ‘ps2i’  (70733269h)
PostScript Level 2 rendering intent. This tag provides the operand to the findcolorrendering operator.
findcolorrendering is not necessarily supported on all PostScript Level 2 devices, hence its existence must
first be established. Standard values for ps2RenderingIntentTag are media-relative colorimetric, ICC-abso-