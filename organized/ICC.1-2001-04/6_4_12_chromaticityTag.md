# 6.4.12 chromaticityTag

File Format for Color Profiles
© 2001 ICC
– 31 –
Spec ICC.1:2001-04
original device performance. The tag embeds the exact data file format defined in the ANSI or ISO stan-
dard which is applicable to the device being characterized. 
Examples are the data formats described in ANSI IT8.7/1-1993 section 4.10 and ANSI IT8.7/2-1993 sec-
tion 4.10.  Each of these file formats contains an identifying character string as the first few bytes of the for-
mat, allowing an external parser to determine which data file format is being used. This provides the
facilities to include a wide range of targets using a variety of measurement specifications in a standard
manner.
Note: The IT8 specifications do not currently have a keyword which identifies the set as being ref-
erence data as opposed to device response data. An addition to enable this additional data set is
being considered by the IT8 committee.
6.4.11  chromaticAdaptationTag
Tag Type:  s15Fixed16ArrayType
Tag Signature:   'chad'  (63686164h)
This tag converts the input XYZ color, measured at a device's specific viewing conditions, to the output
XYZ color in the PCS viewing conditions after complete adaptation.
The tag reflects the survey of the currently used methods of conversion, all of which can be formulated as
a matrix transformation. Such a 3 by 3 chromatic adaptation matrix is organized as a 9-element array of
signed 15.16 numbers (s15Fixed16ArrayType tag). Similarly as in the other occurrences of a 3 by 3 matrix
in the ICC tags, the dimension corresponding to the matrix rows varies least rapidly while the one corre-
sponding to the matrix columns varies most rapidly.
 
(15)
 
(16)
Where XYZsrc represents the value in the actual device viewing condition and XYZpcs represents the
chromatically adapted value in the reference viewing condition.
The chromatic adaptation matrix is a combination of three separate conversions:
1)  Conversion of source CIE XYZ tristimulus values to cone response tristimulus values.
2)  Adjustment of the cone response values for an observer’s chromatic adaptation. 
3)  Conversion of the adjusted cone response tristimulus back to CIE XYZ values.
6.4.12  chromaticityTag
Tag Type:  chromaticityType
Tag Signature:  ‘chrm’  (6368726Dh)
array
a0 a1 a2 a3 a4 a5 a6 a7 a8
=
Xpcs
Ypcs
Zpcs
a0 a1 a2
a3 a4 a5
a6 a7 a8
Xsrc
Ysrc
Zsrc
=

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