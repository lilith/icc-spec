# 6.4.17 deviceSettingsTag

File Format for Color Profiles
© 2001 ICC
– 32 –
Spec ICC.1:2001-04
The data and type of phosphor/colorant chromaticity set.
6.4.13  copyrightTag
Tag Type:  textType
Tag Signature:  ‘cprt’  (63707274h)
This tag contains the 7-bit ASCII text copyright information for the profile.
6.4.14  crdInfoTag
Tag Type:  crdInfoType
Tag Signature:  ‘crdi’  (63726469h)
This tag contains the PostScript product name to which this profile corresponds and the names of the com-
panion CRDs.  Recall that a single profile can generate multiple CRDs.
See C.1 for information about using this tag.
6.4.15  deviceMfgDescTag
Tag Type:  textDescriptionType
Tag Signature:  ‘dmnd’  (646D6E64h)
Structure containing invariant and localizable versions of the device manufacturer for display. The content
of this structure is described in 6.5.17.
6.4.16  deviceModelDescTag
Tag Type:  textDescriptionType
Tag Signature:  ‘dmdd’  (646D6464h)
Structure containing invariant and localizable versions of the device model for display. The content of this
structure is described in 6.5.17.
6.4.17  deviceSettingsTag
Tag Type:  deviceSettingsType
Tag Signature:  ‘devs’  (64657673h)
This tag specifies the device settings for which the profile is valid.
These settings are usually specific to a platform, so they are specified for each platform separately. The
profile creator decides which platforms need to be supported.
The profile may be valid only for certain combination of settings like a specific media type with a specific
resolution with a specific halftone. Therefore, for each platform there are groupings or combinations of set-
tings.
Under each grouping, multiple values can be specified for each setting. For example, if the profile is valid
for resolutions a and b with media type c and halftone style d, then “resolution” will have two values, while
the other two settings have one value each in the combination.
The content of this structure is described in 6.5.6.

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