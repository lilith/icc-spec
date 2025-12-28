# 0.155 A.3.1.4 Applying the ICC-Absolute Colorimetric Intent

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