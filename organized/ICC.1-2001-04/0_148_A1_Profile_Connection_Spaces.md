# 0.148 A.1 Profile Connection Spaces

File Format for Color Profiles
© 2001 ICC
– 64 –
Spec ICC.1:2001-04
Annex A
Color spaces
The International Color Profile Format supports a variety of both device-dependent and device-indepen-
dent color spaces divided into three basic families: 1) CIEXYZ based, 2) RGB based, and 3) CMY based. 
The CIE color spaces are defined in CIE publication 15.2 on Colorimetry. A subset of the CIEXYZ based
spaces are also defined as connection spaces. The device dependent spaces below are only representa-
tive and other device dependent color spaces may be used without needing to update the profile format
specification or the software that uses it.
A.1  Profile Connection Spaces
A key component of these profiles is a well-defined profile connection space. This space is the interface
which provides an unambiguous connection between the input and output profiles as illustrated in the dia-
gram below. The profile connection space is based on the CIE 1931 standard observer. This experimen-
tally derived standard observer provides a very good representation of the human visual system color
matching capabilities. Unlike device dependent color spaces, if two colors have the same CIE colorimetry
they will match if viewed under the same conditions. Because the imagery is typically produced for a wide
variety of viewing environments, it is necessary to go beyond simple application of the CIE system. 
Table 79 — CIE color spaces
Base Space
Description
Derivative 
Space
CIEXYZ
base CIE device-independent color space
CIELAB
GRAY
monochrome device-dependent color space
RGB
base additive device-dependent color space
HLS, HSV
CMY
base subtractive device-dependent color space
CMYK

File Format for Color Profiles
© 2001 ICC
– 65 –
Spec ICC.1:2001-04
Figure 3 —  Profile connection space illustration
The profile connection space is defined as the CIE colorimetry which will produce the desired color appear-
ance if rendered on a reference imaging media and viewed in a reference viewing environment. This refer-
ence corresponds to an ideal reflection print viewed in an ANSI standard viewing booth.
The default measurement parameters for the profile connection space and all other color spaces defined in
this specification are based on the ANSI CGATS.5-1993 standard, “Graphic technology - Spectral mea-
surement and colorimetric computation for graphic arts images.” Essentially this defines a standard illumi-
nant of D50, the 1931 CIE standard observer, and 0/45 or 45/0 reflectance measurement geometry. The
reference viewing condition shall be ISO 3664 viewing condition P2 using the recommended 20% sur-
round reflectance.  This is a graphics arts and photography print viewing environment with a D50 illumina-
tion level of 500 lux.
One of the first steps in profile building involves measuring the colorimetry of a set of colors from some
imaging media or display. If the imaging media or viewing environment differ from the reference, it will be
necessary to adapt the measured colorimetry to that appropriate for the profile connection space. These
adaptations account for such differences as white point chromaticity and luminance relative to an ideal
reflector, maximum density, viewing surround, viewing illuminant, and flare. Currently, it is the responsibil-
ity of the profile builder to do this adaptation.
However, the possibility of allowing a variable illuminant in the PCS is under active consideration by the
International Color Consortium. For this reason, a PCS illuminant field is in the profile header, but must be
set to the CIE Illuminant D50 [X=0.9642, Y=1.0000, Z=0.8249].
The PCS is based on media-relative colorimetry. This is in comparison to ICC-absolute colorimetry. In ICC-
absolute colorimetry colors are represented with respect to the illuminant, for example D50. In media-rela-
tive colorimetry, colors are represented with respect to a combination of the illuminant and the media’s
white, e.g. unprinted paper. The translation from media-relative colorimetry XYZ data, XYZr to ICC-abso-
lute colorimetric data, XYZa, is given by

File Format for Color Profiles
© 2001 ICC
– 66 –
Spec ICC.1:2001-04
(A.1)
(A.2)
(A.3)
where XYZmw represents the chromatically adapted media white point as found in the mediaWhitePoint-
Tag and XYZi represents the illuminant white (which is D50).
The actual media and actual viewing conditions will typically differ from the reference conditions. The pro-
file specification defines tags which provide information about the actual white point and black point of a
given media or display. These tags may be used by a CMM to provide functionality beyond that of the
default. For example, an advanced CMM could use the tags to adjust colorimetry based on the Dmin of a
specific media. A tag is also provided to describe the viewing environment. This information is useful in
choosing a profile appropriate for the intended viewing method.
There are many ways of encoding CIE colorimetry. This specification provides three methods in order to
satisfy conflicting requirements for accuracy and storage space. These encodings, an 8-bit/component
CIELAB encoding, a 16-bit/component CIELAB encoding, and a 16-bit/component CIEXYZ encoding are
described below.   The CIEXYZ space represents a linear transformation of the derived matching
responses and the CIELAB space represents a transformation of the CIEXYZ space into one that is nearly
perceptually uniform. This uniformness allows color errors to be equally weighted throughout its domain.
While supporting multiple CIE encodings increases the complexity of color management, it provides
immense flexibility in addressing different user requirements such as color accuracy and memory footprint.
It is important to understand that the PCS encodings do not represent a quantization of the connection
space.  The purpose of the encodings is to allow points within the space to be specified.  Since the pro-
cessing models benefit from interpolation between table entries, the interpolated AToB results should be
used as the inputs to the BToA transforms.  The AToB results should not be rounded to the nearest encod-
ing value.
For the CIEXYZ encoding, each component (X, Y, and Z) is encoded as a fixed unsigned 16-bit quantity
which has 15 fractional bits (u1.15).  
An example of this encoding is: 
The encoding encompasses a large range of values.  However, not all encodable values are useable.
Since the PCS represents an ideal reflection print, and the media is a perfect diffuser, the largest valid XYZ
values are those of the PCS illuminant (specified in the profile header).1)  This encoding was chosen to
allow for PCS illuminants that have an X or Z greater than 1.0.
Table 80 — CIEXYZ encoding

0000h
1.0
8000h
1 + (32767/32768)
FFFFh
Xa
Xmw
Xi
-------------






Xr
⋅
=
Ya
Ymw
Yi
-------------






Yr
⋅
=
Za
Zmw
Zi
------------






Zr
⋅
=

File Format for Color Profiles
© 2001 ICC
– 67 –
Spec ICC.1:2001-04
For the CIELAB PCS encodings, the L* values have a different encoding than the a* and b* values.  The L*
encoding is:
You can convert between the 8-bit and 16-bit encodings by multiplying or dividing by 256.
Although the 16-bit encoding can represent values slightly greater than 100.0, these are not valid PCS L*
values and they should not be used.
The a* and b* encoding is:
Note that this is not "two’s complement" encoding, but a linear scaling after an offset of 128. This encoding
was chosen to prevent discontinuities in CLUTs when going from negative to positive values.  
You can convert between the 8-bit and 16-bit encodings by multiplying or dividing by 256.
Note that the 16-bit encoding can represent values slightly greater than 127.0.  Since a* and b* have no
defined limits, these are valid PCS values.
Because of the way that PCS encodings map to input tables, the BToAn tags must be able to handle
invalid PCS values.  However, the results of sending invalid values to these tags is up to the creator of the
profile.
An important point to be made is that the PCS is not necessarily intended for the storage of images. A sep-
arate series of “interchange color spaces” may be defined in a future version of this specification for this
purpose. The design choices made for these spaces (colorimetric encoding, reference media, viewing con-
ditions, etc.) might be different than that of the PCS.
1)  For a D50 illuminant, the largest valid XYZ values are [0.9642, 1.0, 0.8249], or [7B6Bh, 8000h, 6996h] in encoded
form.  Note that the PCS illuminant values are stored in s15.16 format, so you must translate them to u1.15 format
to find the encoded PCS limits. 
Table 81 — CIELAB  L* encoding
Value (L*)
8-bit
16-bit

00h
0000h
100.0
FFh
FF00h
100 + (25500/65280)
none
FFFFh
Table 82 — CIELAB a* or b* encoding
Value (a* or b*)
8-bit
16-bit
-128.0 
00h
0000h

80h
8000h
127.0
FFh
FF00h
127 + (255/256)
none
FFFFh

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