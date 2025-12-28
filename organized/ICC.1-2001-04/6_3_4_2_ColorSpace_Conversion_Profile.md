# 6.3.4.2 ColorSpace Conversion Profile

File Format for Color Profiles
© 2001 ICC
– 26 –
Spec ICC.1:2001-04
The single AToB0Tag may contain any of the four possible rendering intents. The rendering intent used is
indicated in the header of the profile.
The AToB0Tag represents a device model described in 6.5.7 or 6.5.8. This tag provides the parameter data
for an algorithm that includes a 3x3 matrix, a set of non-interdependent per-channel tone reproduction
curves, a multidimensional lookup table and a set of non-interdependent per-channel linearization curves.
The algorithmic details of this model and the intent of each tag is given later in 6.5.7 and 6.5.8 that specify
the general lookup table tag element structures. This is a pre-evaluated transform that cannot be undone.
The color space of data in the DeviceLink profile will be the same as the color space of the data of the first
profile in the sequence. The profile connection space will be the same as the color space of the data of the
last profile in the sequence.
6.3.4.2  ColorSpace Conversion Profile
This profile provides the relevant information to perform a color space transformation between the non-
device color spaces and the PCS. It does not represent any device model.  ColorSpace Conversion pro-
files may be embedded in images.  
The AToB0Tag and BToA0Tag represent a model described in 6.5.7 or 6.5.8. This tag provides the param-
eter data for an algorithm that includes a 3x3 matrix, a set of non-interdependent per-channel tone repro-
duction curves, a multidimensional lookup table and a set of non-interdependent per-channel linearization
curves. The algorithmic details of this model and the intent of each tag is given later in 6.5.7 and 6.5.8 that
specify the general lookup table tag element structures.
For color transformation profiles, the device profile dependent fields are set to zero if irrelevant.
Additional multidimensional tags (AToB1Tag, AToB2Tag., BToA1Tag, BToA2Tag) may also be included.
If these are present, their usage shall be as defined in Table 20.
In addition, a gamutTag may be included. The usage of this tag is identical as in output profiles
(Section 6.3.3.2).
Table 29 — ColorSpace conversion profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of the 
profile name for display
BToA0Tag
Inverse transformation parameter structure; 8-bit or 16-bit 
data
AToB0Tag
Actual transformation parameter structure; 8-bit or 16-bit data
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information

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