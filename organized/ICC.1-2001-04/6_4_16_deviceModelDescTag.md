# 6.4.16 deviceModelDescTag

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