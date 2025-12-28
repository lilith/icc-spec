# 6.5.22 XYZType

The XYZType contains an array of three encoded values for the XYZ tristimulus
values. The number of sets of values is determined from the size of the tag. The
byte stream is given below. Tristimulus values must be non-negative, the signed
encoding allows for implementation optimizations by minimizing the number of
fixed formats.
byte
offset
content
0-3
‘ui08‘(75693038h) type descriptor
4-7
reserved, must be set to 0
8-n
an array of unsigned 8 bit integers
TABLE 62.
byte
offset
content
Encoded As...
0-3
‘view‘(76696577h) type descriptor
4-7
reserved, must be set to 0
8-19
absolute XYZ value for illuminant in cd/m2
XYZNumber
20-31
absolute XYZ value for surround in cd/m2
XYZNumber
32-35
illuminant type
as described in
measurement-
Type
TABLE 63.
byte
offset
content
Encoded As...
0-3
‘XYZ ‘(58595A20h) type descriptor
4-7
reserved, must be set to 0
8-n
an array of XYZ numbers
XYZNumber
TABLE 64.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex Annex A : Color Spaces
Annex A :  Color Spaces
The International Color Profile Format supports a variety of both device-
dependent and device-independent color spaces divided into three basic
families: 1) CIEXYZ based, 2) RGB based, and 3) CMY based.
The CIE color spaces are defined in CIE publication 15.2 on Colorimetry.
A subset of the CIEXYZ based spaces are also defined as exchange spaces. The
device dependent spaces below are only representative and other device
dependent color spaces may be used without needing to update the profile
format specification or the software that uses it.
A.1  Proﬁle Connection Spaces
A key component of these profiles is a well-defined profile connection
space. This space is the interface which provides an unambiguous connection
between the input and output profiles as illustrated in the diagram below. The
profile connection space is based on the CIE 1931 standard observer. This
experimentally derived standard observer provides a very good representation
of the human visual system color matching capabilities. Unlike device
dependent color spaces, if two colors have the same CIE colorimetry they will
match if viewed under the same conditions. Because the imagery is typically
produced for a wide variety of viewing environments, it is necessary to go
beyond simple application of the CIE system.
Base Space
Description
Derivative Space
CIEXYZ
base CIE device-independent color space
CIELAB
 GRAY
monochrome device-dependent color space
 RGB
base additive device-dependent color space
HLS, HSV
 CMYK
base subtractive device-dependent color space
CMY
TABLE 65.

Annex Annex A : Color Spaces
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
FIGURE 3.
The profile connection space is defined as the CIE colorimetry which will
produce the desired color appearance if rendered on a reference imaging media
and viewed in a reference viewing environment. This reference corresponds to
an ideal reflection print viewed in an ANSI standard viewing booth.
        The default measurement parameters for the profile connection space
and all other color spaces defined in this specification are based on the ANSI
CGATS.5-1993 standard, “Graphic technology - Spectral measurement and
colorimetric computation for graphic arts images.” Essentially this defines a
standard illuminant of D50, the 1931 CIE standard observer, and 0/45 or 45/0
reflectance measurement geometry. The reference viewing condition is ANSI
PH2.30-1989, which is a D50 graphic arts viewing environment.
         One of the first steps in profile building involves measuring the
colorimetry of a set of colors from some imaging media or display. If the
imaging media or viewing environment differ from the reference, it will be
necessary to adapt the measured colorimetry to that appropriate for the profile
connection space. These adaptations account for such differences as white point
chromaticity and luminance relative to an ideal reflector, maximum density,
viewing surround, viewing illuminant, and flare. Currently, it is the
responsibility of the profile builder to do this adaptation.
        However, the possibility of allowing a variable illuminant in the PCS
is under active consideration by the International Color Consortium. For this
reason, a PCS illuminant field is in the profile header, but must be set to the CIE
Illuminant D50 [X=0.9642, Y=1.0000, Z=0.8249].

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex Annex A : Color Spaces
        The PCS is based on relative colorimetry. This is in comparison to
absolute colorimetry. In absolute colorimetry colors are represented with respect
to the illuminant, for example D50. In relative colorimetry, colors are
represented with respect to a combination of the illuminant and the media's
white, e.g. unprinted paper. The translation from relative colorimetry XYZ data,
XYZr to absolute colorimetric data, XYZa, is given by
where XYZmw represents the media's white and XYZi represents the
illuminant white.
The actual media and actual viewing conditions will typically differ from
the reference conditions. The profile specification defines tags which provide
information about the actual white point and black point of a given media or
display. These tags may be used by a CMM to provide functionality beyond that
of the default. For example, an advanced CMM could use the tags to adjust
colorimetry based on the Dmin of a specific media. A tag is also provided to
describe the viewing environment. This information is useful in choosing a
profile appropriate for the intended viewing method.
        There are many ways of encoding CIE colorimetry. This specification
provides three methods in order to satisfy conflicting requirements for accuracy
and storage space. These encodings, an 8 bit/component CIELAB encoding, a 16
bit/component CIELAB encoding, and a 16 bit/component CIEXYZ encoding
are described in the table below.   The CIEXYZ space represents a linear
transformation of the derived matching responses and the CIELAB space
represents a transformation of the CIEXYZ space into one that is nearly
perceptually uniform. This uniformness allows color errors to be equally
weighted throughout its domain. While supporting multiple CIE encodings
increases the complexity of color management, it provides immense flexibility in
addressing different user requirements such as color accuracy and memory
Xa
Xmw
Xi
-----------





Xr
⋅
=
A1
(
)
Ya
Ymw
Yi
----------





Yr
⋅
=
A2
(
)
Za
Zmw
Zi
----------





Zr
⋅
=
A3
(
)

Annex Annex A : Color Spaces
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
footprint.
The encoding is such that
An important point to be made is that the PCS is not necessarily intended
for the storage of images. A separate series of “interchange color spaces” may be
defined in a future version of this specification for this purpose. The design
choices made for these spaces (colorimetric encoding, reference media, viewing
conditions, etc.) might be different than that of the PCS.
Interchange Space
Component
Actual Range
Encoded
CIE XYZ
X
0 -> 1.99997
0000h -> FFFFh
CIE XYZ
Y
0 -> 1.99997
0000h -> FFFFh
CIE XYZ
Z
0 -> 1.99997
0000h -> FFFFh
CIELAB (16 bit)
L*
0 -> 100.0
0000h -> FF00h
CIELAB (16 bit)
a*
-128.0 -> + 127.996
0000h -> FFFFh
CIELAB (16 bit)
b*
-128.0 -> + 127.996
0000h -> FFFFh
CIELAB (8 bit)
L*
0 -> 100.0
00h -> FFh
CIELAB (8 bit)
a*
-128.0 -> + 127.0
00h -> FFh
CIELAB (8 bit)
b*
-128.0 -> + 127.0
00h -> FFh
TABLE 66.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex Annex B : Embedding Proﬁles
Annex B :  Embedding Proﬁles
This annex details the requirements and options for embedding device
profiles within PICT, EPS and TIFF documents.   All profiles except abstract
profiles can be embedded. The complete profile must be embedded with all tags
intact and unchanged.
        Embedding devicelink profiles renders the color data device
dependent and significantly reduces portability. This may be useful in some
situations, but may also cause problems with accurate color reproduction.
B.1  Embedding ICC Proﬁles in PICT Files
Apple has defined a new QuickDraw picture comment type for
embedded ICC profiles. The picture comment value of 224 is followed by a 4-
byte selector that describes the type of data in the comment. Using a selector
allows the flexibility to embed more CMM related information in the future. The
following selectors are currently defined:
Because the dataSize parameter of the PicComment procedure is a signed
16-bit value, the maximum amount of profile data that can be embedded in a
single picture comment is 32763 bytes (32767 - 4 bytes for the selector). You can
embed a larger profile by using multiple picture comments of selector type 1.
The profile data must be embedded in consecutive order, and the last piece of
profile data must be followed by a picture comment of selector type 2.
All embedded ICC profiles, including those that fit within a single picture
comment, must be followed by the end-of-profile picture comment (selector 2),
as shown in the following examples.
Example 1: Embedding a 20K profile.
PicComment kind = 224, dataSize = 20K + 4, selector = 0, profile data = 20K
PicComment kind = 224, dataSize = 4, selector = 2
Example 2: Embedding a 50K profile.
PicComment kind = 224, dataSize = 32K, selector = 0, profile data = 32K - 4
TABLE 67.
Selector
Description

Beginning of an ICC proﬁle.
Proﬁle data to follow.

Continuation of ICC proﬁle data.
Proﬁle data to follow.

End of ICC proﬁle data.
No proﬁle data follows.

Annex Annex B : Embedding Proﬁles
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
PicComment kind = 224, dataSize = 18K + 8, selector = 1, profile data = 18K + 4
PicComment kind = 224, dataSize = 4, selector = 2
In ColorSync 1.0, picture comment types CMBeginProfile (220) and
CMEndProfile (221) are used to begin and end a picture comment. The
CMBeginProfile comment is not supported for ICC profiles; however, the
CMEndProfile comment can be used to end the current profile and begin using
the System Profile for both ColorSync 1.0 and 2.0.
The CMEnableMatching (222) and CMDisableMatching (223) picture
comments are used to begin and end color matching in both ColorSync 1.0 and