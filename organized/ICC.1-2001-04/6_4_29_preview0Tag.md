# 6.4.29 preview0Tag

File Format for Color Profiles
© 2001 ICC
– 34 –
Spec ICC.1:2001-04
6.4.24  mediaBlackPointTag
Tag Type:  XYZType
Tag Signature:  ‘bkpt’  (626B7074h)
This tag specifies the media black point. It is referenced to the profile connection space so that the media
black point as represented in the PCS is equivalent to this tag value. If this tag is not present, it is assumed
to be (0,0,0).
6.4.25  mediaWhitePointTag
Tag Type:  XYZType
Tag Signature:  ‘wtpt’  (77747074h)
This tag specifies the media white point and is used for generating ICC-absolute colorimetric intent.  See
Annex A for a more complete description of its use.
6.4.26  namedColorTag
Tag Type:  namedColorType
Tag Signature:   ‘ncol’  (6E636F6Ch)
NOTE: This tag is obsolete, and should not be used in new profiles.  Use namedColor2Tag instead.
Named color reference transformation for converting between named color sets and the profile connection
space or device color spaces.
6.4.27  namedColor2Tag
Tag Type:  namedColor2Type
Tag Signature:  ‘ncl2’  (6E636C32h)
Named color information providing a PCS and optional device representation for a list of named colors.
The namedColorTag should no longer be used.
6.4.28  outputResponseTag
Tag Type:  responseCurveSet16Type
Tag Signature:  ‘resp’  (72657370h)
Structure containing a description of the device response for which the profile is intended.  The content of
this structure is described in 6.5.13.
NOTE:  The user’s attention is called to the possibility that the use of this tag for device calibration may
require use of an invention covered by patent rights.  By publication of this specification, no position is
taken with respect to the validity of this claim or of any patent rights in connection therewith.  The patent
holder has, however, filed a statement of willingness to grant a license under these rights on reasonable
and nondiscriminatory terms and conditions to applicants desiring to obtain such a license.  Details may be
obtained from the publisher.
6.4.29  preview0Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘pre0’  (70726530h)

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