# 6.4.23 measurementTag

File Format for Color Profiles
© 2001 ICC
– 33 –
Spec ICC.1:2001-04
6.4.18  gamutTag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘gamt’  (67616D74h)
Out of gamut tag: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8.
This tag takes PCS values as its input and produces a single channel of output. If the output value is 0, the
PCS color is in-gamut. If the output is non-zero, the PCS color is out-of-gamut, with the number “n+1”
being at least as far out of gamut as the number “n”.
6.4.19  grayTRCTag
Tag Type:  curveType
Tag Signature:  ‘kTRC’  (6B545243h)
Gray tone reproduction curve.  The tone reproduction curve provides the necessary information to convert
between a single device channel and the CIEXYZ encoding of the profile connection space.  The first ele-
ment represents no colorant (white) or phosphors (black) and the last element represents 100 percent col-
orant (black) or 100 percent phosphor (white).
6.4.20  greenColorantTag
Tag Type:  XYZType
Tag Signature:  ‘gXYZ’  (6758595Ah)
Relative XYZ values of green phosphor or colorant.
6.4.21  greenTRCTag
Tag Type:  curveType
Tag Signature:  ‘gTRC’  (67545243h)
Green channel tone reproduction curve.  The first element represents no colorant (white) or phosphors
(black) and the last element represents 100 percent colorant (green) or 100 percent phosphor (green). 
6.4.22  luminanceTag 
Tag Type:  XYZType
Tag Signature:  ‘lumi’  (6C756D69h)
Absolute luminance of emissive devices in candelas per square meter as described by the Y channel. The
X and Z channels are ignored in all cases.
6.4.23  measurementTag
Tag Type:  measurementType
Tag Signature:  ‘meas’  (6D656173h)
Alternative measurement specification such as a D65 illuminant instead of the default D50.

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