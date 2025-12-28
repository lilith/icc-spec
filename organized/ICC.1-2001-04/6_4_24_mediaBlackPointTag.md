# 6.4.24 mediaBlackPointTag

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