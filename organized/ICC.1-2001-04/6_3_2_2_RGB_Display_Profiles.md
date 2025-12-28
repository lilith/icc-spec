# 6.3.2.2 RGB Display Profiles

File Format for Color Profiles
© 2001 ICC
– 23 –
Spec ICC.1:2001-04
6.3.2.2  RGB Display Profiles
This model is based on a three non-interdependent per-channel tone reproduction curves to convert
between linear and non-linear RGB values and a 3x3 matrix to convert between linear RGB values and rel-
ative XYZ values. The mathematical model implied by this data is:
(9)
(10)
This represents a simple linearization followed by a linear mixing model. The three tone reproduction
curves linearize the raw values with respect to the luminance (Y) dimension of the CIEXYZ encoding of the
profile connection space. The 3x3 matrix converts these linearized values into XYZ values for the CIEXYZ
encoding of the profile connection space. The inverse model is given by the following equations: 
(11)
Table 25 — RGB display profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
redColorantTag
Relative XYZ values of red phosphor
greenColorantTag
Relative XYZ values of green phosphor
blueColorantTag
Relative XYZ values of blue phosphor
redTRCTag
Red channel tone reproduction curve
greenTRCTag
Green channel tone reproduction curve
blueTRCTag
Blue channel tone reproduction curve
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
linearr
redTRC devicer
[
]
=
linearg
greenTRC deviceg
[
]
=
linearb
blueTRC deviceb
[
]
=
connectionX
connectionY
connectionZ
redColorantX greenColorantX blueColorantX
redColorantY greenColorantY blueColorantY
redColorantZ greenColorantZ blueColorantZ
linearr
linearg
linearb
=
linearr
linearg
linearb
redColorantX greenColorantX blueColorantX
redColorantY greenColorantY blueColorantY
redColorantZ greenColorantZ blueColorantZ

–
connectionX
connectionY
connectionZ
=

File Format for Color Profiles
© 2001 ICC
– 24 –
Spec ICC.1:2001-04
(12)
Only the CIEXYZ encoding of the profile connection space can be used with matrix/TRC models. A multidi-
mensional table tag must be included if the CIELAB encoding of the profile connection space is to be used.
Additional multidimensional tags (AToB0Tag, AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag)
may also be included.  If these are present, their usage shall be as defined in Table 20.
In addition, a gamutTag may be included. The usage of this tag is identical as in output profiles
(Section 6.3.3.2).
6.3.3   Output Profile
This profile represents output devices such as printers and film recorders. The LUT tags that are required
by the printer profiles contain either the 8-bit or the 16-bit LUTs as described in 6.5.7 and 6.5.8. The LUT
algorithm for profile connection space to device space transformations process data sequentially through a
matrix, input tables, a color LUT, and output tables. 
6.3.3.1  Monochrome Output Profiles
The mathematical model implied by this data is:
 
(13)
This represents a simple tone reproduction curve adequate for most monochrome output devices. The
connection values in this equation should represent the achromatic channel of the profile connection
space. If the inverse of this is desired, then the following equation is used:
 
(14)
AToB0Tag, AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag may be included in monochrome
profiles.  If these are present, their usage shall be as defined in Table 20.
Note:  The output values are the control values and not the "K" (black) values.
Table 26 — Monochrome output profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
grayTRCTag
Gray tone reproduction curve
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
devicer
redTRC 1
–
linearr
[
]
=
deviceg
greenTRC 1
–
linearg
[
]
=
deviceb
blueTRC 1
–
linearb
[
]
=
connection
grayTRC device
[
]
=
device
grayTRC 1
–
connection
[
]
=