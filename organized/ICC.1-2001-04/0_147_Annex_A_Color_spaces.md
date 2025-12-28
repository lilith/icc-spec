# 0.147 Annex A Color spaces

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