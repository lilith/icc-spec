# 6.3.1 Input Profile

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