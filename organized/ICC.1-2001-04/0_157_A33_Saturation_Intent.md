# 0.157 A.3.3 Saturation Intent

File Format for Color Profiles
© 2001 ICC
– 69 –
Spec ICC.1:2001-04
A.3.1.2  Media-Relative Colorimetric Intent
This intent rescales the in-gamut, chromatically adapted tristimulus values such that the white point of the
actual medium is mapped to the white point of the reference medium (for either input or output).  It is useful
for colors that have already been mapped to a medium with a smaller gamut than the reference medium
(and therefore need no further compression).
A.3.1.3  ICC-Absolute Colorimetric Intent
For this intent, the chromatically adapted tristimulus values of the in-gamut colors are unchanged.  It is
useful for spot colors and when simulating one medium on another (proofing).  Note that this definition of
ICC-absolute colorimetry is actually called “relative colorimetry” in CIE terminology, since the data has
been normalized relative to the illuminant.
A.3.1.4  Applying the ICC-Absolute Colorimetric Intent
Profiles do not contain a separate transform for the ICC-absolute colorimetric intent.  When this intent is
needed, it is generated using the media-relative colorimetric intent and scaling the PCS values by the ratio
of the destination profile mediaWhitePointTag to the source profile mediaWhitePointTag (as described in
this annex).  This applies to profiles using the TRC/matrix model, which is defined to use the media-relative
colorimetric intent.
A.3.2  Perceptual Intent
The exact gamut mapping of the perceptual intent is vendor specific and involves compromises such as
trading off preservation of contrast in order to preserve detail throughout the tonal range.  It is useful for
general reproduction of images, particularly pictorial or photographic-type images.
A.3.3  Saturation Intent
The exact gamut mapping of the saturation intent is vendor specific and involves compromises such as
trading off preservation of hue in order to perserve the vividness of pure colors.  It is useful for images
which contain objects such as charts or diagrams.

File Format for Color Profiles
© 2001 ICC
– 70 –
Spec ICC.1:2001-04
Annex B
Embedding Profiles
This annex details the requirements and options for embedding device profiles within PICT, EPS, TIFF,
JFIF, and GIF image files.   All profiles except Abstract and  DeviceLink profiles can be embedded. The
complete profile must be embedded with all tags intact and unchanged.
B.1  Embedding ICC profiles in PICT files
Apple has defined a new QuickDraw picture comment type for embedded ICC profiles. The picture com-
ment value of 224 is followed by a 4-byte selector that describes the type of data in the comment. Using a
selector allows the flexibility to embed more CMM related information in the future. The following selectors
are currently defined:
Because the dataSize parameter of the PicComment procedure is a signed 16-bit value, the maximum
amount of profile data that can be embedded in a single picture comment is 32763 bytes (32767 - 4 bytes
for the selector). You can embed a larger profile by using multiple picture comments of selector type 1. The
profile data must be embedded in consecutive order, and the last piece of profile data must be followed by
a picture comment of selector type 2.
All embedded ICC profiles, including those that fit within a single picture comment, must be followed by the
end-of-profile picture comment (selector 2), as shown in the following examples.
Example 1: Embedding a 20K profile.
PicComment kind = 224, dataSize = 20K + 4, selector = 0, profile data = 20K
PicComment kind = 224, dataSize = 4, selector = 2
Example 2: Embedding a 50K profile.
PicComment kind = 224, dataSize = 32K, selector = 0, profile data = 32K - 4 PicComment 
kind = 224, dataSize = 18K + 8, selector = 1, profile data = 18K + 4
PicComment kind = 224, dataSize = 4, selector = 2
In ColorSync 1.0, picture comment types CMBeginProfile (220) and CMEndProfile (221) are used to
begin and end a picture comment. The CMBeginProfile comment is not supported for ICC profiles;
however, the CMEndProfile comment can be used to end the current profile and begin using the System
Profile for both ColorSync 1.0 and 2.0.
The CMEnableMatching (222) and CMDisableMatching (223) picture comments are used to begin
and end color matching in both ColorSync 1.0 and 2.0
See “Advanced Color Imaging on the Mac OS”, Apple Computer 1995,  for more information about picture
comments.
Table 83 — PICT selectors
Selector
Description

Beginning of an ICC profile.
Profile data to follow.

Continuation of ICC profile data.
Profile data to follow.

End of ICC profile data.
No profile data follows.