# 6.3.1.1 Monochrome Input Profiles

File Format for Color Profiles
© 2001 ICC
– 19 –
Spec ICC.1:2001-04
The interpretation of some tags are context dependent.  This dependency is described below in Table 20.
6.3.1  Input Profile
This profile represents input devices such as scanners and digital cameras.
6.3.1.1  Monochrome Input Profiles
The mathematical model implied by this data is:
 
 
(1)
This represents a simple tone reproduction curve adequate for most monochrome input devices. The
connection values in this equation should represent the achromatic channel of the profile connection
space. If the inverse of this is desired, then the following equation is used:
 
(2)
Table 20 — Profile type/profile tag and defined rendering intents
Profile 
Class
AToB0Tag
AToB1Tag
AToB2Tag
TRC/
matrix
BToA0Tag
BToA1Tag
BToA2Tag
Input
Device to 
PCS: 
perceptual
Device to 
PCS: 
colorimetric
Device to 
PCS: 
saturation
colorimetric 
PCS to 
Device:
perceptual
PCS to 
Device:
colorimetric
PCS to 
Device:
saturation
Display
Device to 
PCS:
 perceptual 
Device to 
PCS: 
colorimetric 
Device to 
PCS: 
saturation 
colorimetric 
PCS to 
Device:
perceptual
PCS to 
Device:
colorimetric
PCS to 
Device:
saturation
Output
Device to 
PCS:
perceptual
Device to 
PCS:
colorimetric
Device to 
PCS:
saturation
undefined
PCS to 
Device:
perceptual
PCS to 
Device:
colorimetric
PCS to 
Device:
saturation
Color-
Space
ColorSpace 
to PCS:
perceptual 
ColorSpace 
to PCS:
colorimetric
ColorSpace 
to PCS:
saturation
undefined
PCS to 
Color-
Space:
perceptual 
PCS to 
Color-
Space:
colorimetric 
PCS to 
Color-
Space:
saturation
Abstract
PCS to PCS
undefined
undefined
undefined
undefined
undefined
undefined
DeviceLink
Device1 to 
Device2
rendering 
intent 
defned 
according
 to Table 9
undefined
undefined
undefined
undefined
undefined
undefined
Named 
Color
undefined
undefined
undefined
undefined
undefined
undefined
undefined
Table 21 — Monochrome input profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
grayTRCTag
Gray tone reproduction curve (TRC)
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
connection
grayTRC device
[
]
=
device
grayTRC 1
–
connection
[
]
=

File Format for Color Profiles
© 2001 ICC
– 20 –
Spec ICC.1:2001-04
AToB0Tag, AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag may be included in monochrome
profiles.  If these are present, their usage shall be as defined in Table 20.
6.3.1.2  Three-component Matrix-based Input Profiles
This profile type is often used with devices whose color space is RGB.  However, any three-component
color space can be used.
The forward mathematical model implied by this data is:
(3)
(4)
This represents a simple linearization followed by a linear mixing model. The three tone reproduction
curves linearize the raw values with respect to the luminance (Y) dimension of the CIEXYZ encoding of the
profile connection space. The 3x3 matrix converts these linearized values into XYZ values for the CIEXYZ
encoding of the profile connection space. The inverse model is given by the following equations:
Table 22 — Three-component matrix-based input profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
redColorantTag
Red colorant XYZ relative tristimulus values
greenColorantTag
Green colorant XYZ relative tristimulus values
blueColorantTag
Blue colorant XYZ relative tristimulus values
redTRCTag
Red channel tone reproduction curve
greenTRCTag
Green channel tone reproduction curve
blueTRCTag
Blue channel tone reproduction curve
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
linearr
redTRC devicer
[
]
=
linearg
greenTRC deviceg
[
]
=
linearb
blueTRC deviceb
[
]
=
connectionX
connectionY
connectionZ
redColorantX greenColorantX blueColorantX
redColorantY greenColorantY blueColorantY
redColorantZ greenColorantZ blueColorantZ
linearr
linearg
linearb
=