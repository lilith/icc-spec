# 6.3.4 Additional Profile Formats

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