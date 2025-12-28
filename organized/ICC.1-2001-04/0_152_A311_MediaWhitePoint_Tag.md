# 0.152 A.3.1.1 MediaWhitePoint Tag

File Format for Color Profiles
© 2001 ICC
– 68 –
Spec ICC.1:2001-04
A.2  External and internal conversions
CMMs or other applications that use ICC tags to perform color transformations typically need to perform
two types of data processing in addition to table interpolation. First, because the color values being pro-
cessed (such as image pixels) may not match the native precision of an ICC tag (such as a lut16Type or
lut8Type), it may be necessary to alter the precision of the input to (or results from) these transforms. Sec-
ond, because there is more than one PCS encoding, it may be necessary to convert the output from a first
transform before applying it to the input of a second transform. These two types of additional processing
may be thought of as primarily affecting the external and internal interfaces of ICC processing, respec-
tively.
In the first (external) case, the appropriate conversion method is to multiply each color value by
(2M-1)/(2N-1), where N is the starting number of bits and M is the required number of bits. This converts a
number with values from 0 to (2N-1) to a number with values from 0 to (2M-1). For example, to prepare an
8-bit image value for input to a lut16Type tag the scale factor is (216-1)/(28-1) = 65535.0/255.0 = 257.0.
Note that the colors represented by the scaled numbers (be they device coordinates or some other color
space) are not altered by the change in precision. For example, if a particular image value represents an L*
of 31.0, then the scaled value also represents an L* of 31.0. Additionally, if an integer value is required
from the scaling operation, it should be obtained via rounding rather than truncation.
In the second (internal) case, the appropriate conversion uses the CIE equations to convert between
CIEXYZ and CIELAB.  Additionally, special attention should be paid to the colors representable by the 8-bit
and 16-bit PCS encodings - they are not the same!  For example, conversion from the 8-bit encodings to
the 16-bit encodings requires a scale factor of {16-bit L* of 100}/{8-bit L* of 100} = 65280.0/255.0 = 256.0
rather than 257.0 as is appropriate for the image values case described above.  This is because both the
precision and the representable extremes of the color gamut of the encodings are different.
A.3  Rendering Intents
In general, actual device gamuts will not be large enough to reproduce the desired color appearances
communicated by the PCS values.  Four rendering intents (gamut mapping styles) are provided to address
this problem.  Each one represents a different compromise.  The colorimetric rendering intents operate on
measurement based colorimetric values as chromatically adapted to the reference viewing environment.
This adaptation will usually be indicated in the chromaticAdaptationTag.  The other rendering intents oper-
ate on colorimetric values which are corrected in an as-needed fashion to account for any differences
between devices, media, and viewing conditions.
A.3.1  Colorimetric Intents
The colorimetric intents preserve the relationships between in-gamut colors at the expense of out-of-gamut
colors.  Mapping of out-of-gamut colors is not specified but should be consistent with the intended use of
the transform.
A.3.1.1  MediaWhitePoint Tag
The mediaWhitePointTag contains CIE 1931 XYZ colorimetry of the white point of the actual medium.  If
the viewer completely adapts to the white point of the medium (as is often the case with monitors) this tag
should be set to Xi, Yi, Zi (the PCS white point).  If chromatic adaptation is being applied to the PCS val-
ues, the adaptation should be applied to the mediaWhitePointTag values as well.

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