# 6.3.2.2 RGB Display Proﬁles

This model is based on a three non-interdependent per-channel tone
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable
versions of the proﬁle name for display
grayTRCTag
Gray tone reproduction curve
mediaWhitePointTag
Media XYZ white point
copyrightTag
7 bit ASCII proﬁle copyright information
TABLE 23.
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable
versions of the proﬁle name for display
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
7 bit ASCII proﬁle copyright information
TABLE 24.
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

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
reproduction curves to convert between linear and non-linear rgb values and a
3x3 matrix to convert between linear rgb values and relative XYZ values. The
mathematical model implied by this data is:
This represents a simple linearization followed by a linear mixing model.
The three tone reproduction curves linearize the raw values with respect to the
luminance (Y) dimension of the CIEXYZ encoding of the profile connection
space. The 3x3 matrix converts these linearized values into XYZ values for the
CIEXYZ encoding of the profile connection space. The inverse model is given by
the following equation,
Only the CIEXYZ encoding of the profile connection space can be used
with matrix/TRC models. A multidimensional table tag must be included if the
CIELAB encoding of the profile connection space is to be used.