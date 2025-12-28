# 6.3.2.1 Monochrome Display Profiles

File Format for Color Profiles
© 2001 ICC
– 22 –
Spec ICC.1:2001-04
6.3.2   Display Profile
This profile represents display devices such as monitors.
6.3.2.1  Monochrome Display Profiles
The mathematical model implied by this data is:
 
(7)
This represents a simple tone reproduction curve adequate for most monochrome display devices. The
connection values in this equation should represent the achromatic channel of the profile connection
space. If the inverse of this is desired, then the following equation is used:
 
(8)
AToB0Tag, AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag may be included in monochrome
profiles.  If these are present, their usage shall be as defined in Table 20.
Table 24 — Monochrome display profile required tags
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