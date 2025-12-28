# 6.3.4.3 Abstract Profile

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