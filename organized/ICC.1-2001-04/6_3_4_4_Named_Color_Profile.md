# 6.3.4.4 Named Color Profile

File Format for Color Profiles
© 2001 ICC
– 27 –
Spec ICC.1:2001-04
6.3.4.3  Abstract Profile
This profile represents abstract transforms and does not represent any device model. Color transforma-
tions using abstract profiles are performed from PCS to PCS.  Abstract profiles cannot be embedded in
images.
The AToB0Tag represents a PCS to PCS model described by the lut8Type or lut16Types. This tag provides
the parameter data for an algorithm that includes a 3x3 matrix, a set of non-interdependent per-channel
tone reproduction curves, a multidimensional lookup table and a set of non-interdependent per-channel lin-
earization curves. The algorithmic details of this model and the intent of each tag is given later in 6.5.7 and
6.5.8 that specify the general lookup table tag element structures.
6.3.4.4  Named Color Profile
Named color profiles can be thought of as sibling profiles to device profiles.  For a given device there
would be one or more device profiles to handle process color conversions and one or more named color
profiles to handle named colors.  There might be multiple named color profiles to account for different con-
sumables or multiple named color vendors.  This profile provides a PCS and optional device representa-
tion for a list of named colors.  Named color profiles are device-specific in that their data is shaped for a
particular device.
The namedColor2Tag provides a PCS and optional device representation for each named color in a list of
named colors.  The PCS representation is provided to support general color management functionality.  It
is very useful for display and emulation of the named colors.  
When using a named color profile with the device for which it is intended, the device representation of the
color specifies the exact device coordinates for each named color.  The PCS representation in conjunction
with the device’s output profile can provide an approximation of these exact coordinates.  The exactness of
this approximation is a function of the accuracy of the output profile and the color management system
performing the transformations.
Table 30 — Abstract profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
AToB0Tag
Actual transformation parameter structure; 8-bit or 16-bit 
data
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
Table 31 — Named color required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
namedColor2Tag
PCS and optional device representation for named colors
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information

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