# 6.4 Tag descriptions

File Format for Color Profiles
© 2001 ICC
– 28 –
Spec ICC.1:2001-04
The combination of the PCS and device representations provides for flexibility with respect to accuracy
and portability.
6.4  Tag descriptions
This clause specifies the individual tags used to create all possible portable profiles in the ICC Profile For-
mat. The appropriate tag typing is indicated with each individual tag description. Note that the signature
indicates only the type of data and does not imply anything about the use or purpose for which the data is
intended.
In addition to the tags listed below, any of the previously defined tags in 6.3 can also be used as optional
tags if they are not used in the required set for a particular profile and are not specifically excluded in a pro-
file definition.
Table 32 — Tag list  (Part 1 of 2)
Tag Name
General Description
AToB0Tag
Multidimensional transformation structure
AToB1Tag
Multidimensional transformation structure
AToB2Tag
Multidimensional transformation structure
blueColorantTag
Relative XYZ values of blue phosphor or colorant
blueTRCTag
Blue channel tone reproduction curve
BToA0Tag
Multidimensional transformation structure
BToA1Tag
Multidimensional transformation structure
BToA2Tag
Multidimensional transformation structure
calibrationDateTimeTag
Profile calibration date and time
charTargetTag
Characterization target such as IT8/7.2
chromaticAdaptationTag
Multidimensional transform for non-D50 adaptation
chromaticityTag
Set of phosphor/colorant chromaticity
copyrightTag
7-bit ASCII profile copyright information
crdInfoTag
Names of companion CRDs to the profile
deviceMfgDescTag
Displayable description of device manufacturer
deviceModelDescTag
Displayable description of device model
deviceSettingsTag
Specifies the device settings for which the profile is valid
gamutTag
Out of gamut: 8-bit or 16-bit data 
grayTRCTag
Gray tone reproduction curve
greenColorantTag
Relative XYZ values of green phosphor or colorant
greenTRCTag
Green channel tone reproduction curve
luminanceTag
Absolute luminance for emissive device
measurementTag
Alternative measurement specification information
mediaBlackPointTag
Media XYZ black point 
mediaWhitePointTag
Media XYZ white point

File Format for Color Profiles
© 2001 ICC
– 29 –
Spec ICC.1:2001-04
6.4.1  AToB0Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘A2B0’  (41324230h)
Device to PCS: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8.
6.4.2  AToB1Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘A2B1’  (41324231h)
Device to PCS: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8. 
6.4.3  AToB2Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘A2B2’  (41324232h)
outputResponseTag
Description of the desired device response
preview0Tag
Preview transformation: 8-bit or 16-bit data
preview1Tag
Preview transformation: 8-bit or 16-bit data
preview2Tag
Preview transformation: 8-bit or 16-bit data
profileDescriptionTag
Profile description for display
profileSequenceDescTag
Profile sequence description from source to destination
ps2CRD0Tag
PostScript Level 2 color rendering dictionary: perceptual
ps2CRD1Tag
PostScript Level 2 color rendering dictionary: colorimetric
ps2CRD2Tag
PostScript Level 2 color rendering dictionary: saturation
ps2CRD3Tag
PostScript Level 2 color rendering dictionary: ICC-absolute
ps2CSATag
PostScript Level 2 color space array
ps2RenderingIntentTag
PostScript Level 2 Rendering Intent
redColorantTag
Relative XYZ values of red phosphor or colorant
redTRCTag
Red channel tone reproduction curve
screeningDescTag
Screening attributes description 
screeningTag
Screening attributes such as frequency, angle and spot 
shape 
technologyTag
Device technology information such as LCD, CRT, Dye Sub-
limation, etc.
ucrbgTag
Under color removal and black generation description
viewingCondDescTag
Viewing condition description
viewingConditionsTag
Viewing condition parameters
Table 32 — Tag list  (Part 2 of 2)