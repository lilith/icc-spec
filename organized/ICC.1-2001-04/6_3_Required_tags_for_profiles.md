# 6.3 Required tags for profiles

File Format for Color Profiles
© 2001 ICC
– 18 –
Spec ICC.1:2001-04
6.2.2  Offset
The address of the tag data element.  This is the number of bytes from the beginning of the profile data
stream (i.e. the offset to the first byte in the profile header is 0).  For profiles that are not embedded in
images, this number is the same as the file offset.
All tag data is required to start on a 4-byte boundary (relative to the start of the profile data stream) so that
a tag starting with a 32-bit value will be properly aligned without the tag handler needing to know the con-
tents of the tag.  This means that the least-significant two bits of each offset must be zero. 
6.2.3  Element size
The number of bytes in the tag data element.  The element size must be for the actual data and must not
include any padding at the end of the tag data.  An element may have any size (up to the limit imposed by
the 32-bit offsets).
6.3   Required tags for profiles
This clause provides a top level view of what tags are required for each type of profile classification and a
brief description of the algorithmic models associated with these classes. A general description for each
tag is included in this clause.
Note that these descriptions assume two things; every profile contains a header, and may include addi-
tional tags beyond those listed as required in this clause. The explicitly listed tags are those which are
required in order to comprise a legal profile of each type. 
In general, multi-dimensional tables refer to lookup tables with more than one input component.
The intent of requiring tags with profiles is to provide a common base level of functionality. If a custom
CMM is not present, then the default CMM will have enough information to perform the requested color
transformations. The particular models implied by the required data are also described below.   While this
data might not provide the highest level of quality obtainable with optional data and private data, the data
provided is adequate for sophisticated device modeling.
In the following tables, the term "undefined" means that the use of the tag in that situation is not specified
by the ICC.  The ICC recommends that such tags not be included in profiles.  If the tag is present, its use is
implementation dependent.  In general, the BToAxTags represent the inverse operation of the 
AToBxTags.
Note that AToB1Tag and BToA1Tag are used to provide both of the colorimetric intents.
Note that tags may reference the same tag data.
If an optional transformation tag is not present, the general fall back strategy of the CMM is implementation
dependent.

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