# 6.5.26 XYZType

File Format for Color Profiles
© 2001 ICC
– 63 –
Spec ICC.1:2001-04
6.5.24  uInt8ArrayType
This type represents an array of generic 1-byte/8-bit quantity. The number of values is determined from the
size of the tag.
6.5.25  viewingConditionsType
This type represents a set of viewing condition parameters including: absolute illuminant white point tri-
stimulus values and absolute surround tristimulus values.
6.5.26  XYZType
The XYZType contains an array of three encoded values for the XYZ tristimulus values. The number of
sets of values is determined from the size of the tag. The byte stream is given below. Tristimulus values
must be non-negative.  The signed encoding allows for implementation optimizations by minimizing the
number of fixed formats.
Table 76 — uInt8ArrayType encoding
Byte 
Offset
Content
0..3
‘ui08’ (75693038h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 8-bit integers
Table 77 — viewingConditionsType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘view’ (76696577h) type signature
4..7
reserved, must be set to 0
8..19
absolute XYZ value for illuminant in cd/m2
XYZNumber
20..31
absolute XYZ value for surround in cd/m2
XYZNumber
32..35
illuminant type
as described in 
measurementType
Table 78 — XYZType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘XYZ ’ (58595A20h) type signature
4..7
reserved, must be set to 0
8..end
an array of XYZ numbers
XYZNumber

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