# 6.3.3.1 Monochrome Output Profiles

File Format for Color Profiles
© 2001 ICC
– 24 –
Spec ICC.1:2001-04
(12)
Only the CIEXYZ encoding of the profile connection space can be used with matrix/TRC models. A multidi-
mensional table tag must be included if the CIELAB encoding of the profile connection space is to be used.
Additional multidimensional tags (AToB0Tag, AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag)
may also be included.  If these are present, their usage shall be as defined in Table 20.
In addition, a gamutTag may be included. The usage of this tag is identical as in output profiles
(Section 6.3.3.2).
6.3.3   Output Profile
This profile represents output devices such as printers and film recorders. The LUT tags that are required
by the printer profiles contain either the 8-bit or the 16-bit LUTs as described in 6.5.7 and 6.5.8. The LUT
algorithm for profile connection space to device space transformations process data sequentially through a
matrix, input tables, a color LUT, and output tables. 
6.3.3.1  Monochrome Output Profiles
The mathematical model implied by this data is:
 
(13)
This represents a simple tone reproduction curve adequate for most monochrome output devices. The
connection values in this equation should represent the achromatic channel of the profile connection
space. If the inverse of this is desired, then the following equation is used:
 
(14)
AToB0Tag, AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag may be included in monochrome
profiles.  If these are present, their usage shall be as defined in Table 20.
Note:  The output values are the control values and not the "K" (black) values.
Table 26 — Monochrome output profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
grayTRCTag
Gray tone reproduction curve
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
devicer
redTRC 1
–
linearr
[
]
=
deviceg
greenTRC 1
–
linearg
[
]
=
deviceb
blueTRC 1
–
linearb
[
]
=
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
– 25 –
Spec ICC.1:2001-04
6.3.3.2  Color Output Profiles
These tags represent a device model described in 6.5.8 or 6.5.7. The intent values described in these tags
directly correlate to the value of the rendering intent header flag of the source profile in the color modeling
session (See Table 18). 
Each of the first three intents are associated with a specific tag. The fourth intent, ICC-absolute colorime-
try, is obtained by modifying the media-relative colorimetric intent tag based on the values which are in the
mediaWhitePointTag. It is permissible to reference the same tag for all of these intents and to use the
media-relative colorimetric intent tag when ICC-absolute colorimetry is specified. 
In essence, each of these tags provides the parameter data for an algorithm that includes a 3x3 matrix, a
set of non-interdependent per-channel tone reproduction curves, a multidimensional lookup table and a set
of non-interdependent per-channel linearization curves. The algorithmic details of this model and the intent
of each tag is given later in 6.5.7 or 6.5.8 that specify the general lookup table tag element structures.
6.3.4  Additional Profile Formats
6.3.4.1  Device Link Profile
This profile represents a one-way link or connection between devices. It does not represent any device
model nor can it be embedded into images.
Table 27 — Color output profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
AToB0Tag
Device to PCS: 8-bit or 16-bit data: intent of 0 
BToA0Tag
PCS to Device space: 8-bit or 16-bit data: intent of 0 
gamutTag
Out of Gamut:   8-bit or 16-bit data 
AToB1Tag
Device to PCS: 8-bit or 16-bit data: intent of 1 
BToA1Tag
PCS to Device space: 8-bit or 16-bit data: intent of 1 
AToB2Tag
Device to PCS: 8-bit or 16 bit-data: intent of 2 
BToA2Tag
PCS to Device space: 8-bit or 16-bit data: intent of 2 
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
Table 28 — Device link profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of the 
profile name for display
AToB0Tag
Actual transformation parameter structure; 8-bit or 16-bit 
data
profileSequenceDescTag
An array of descriptions of the profile sequence
copyrightTag
7-bit ASCII profile copyright information