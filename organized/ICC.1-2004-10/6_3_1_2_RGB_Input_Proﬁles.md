# 6.3.1.2 RGB Input Proﬁles

The forward mathematical model implied by this data is:
This represents a simple linearization followed by a linear mixing model.
The three tone reproduction curves linearize the raw values with respect to the
luminance (Y) dimension of the CIEXYZ encoding of the profile connection
space. The 3x3 matrix converts these linearized values into XYZ values for the
CIEXYZ encoding of the profile connection space. The inverse model is given by
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable
versions of the proﬁle name for display
redColorantTag
Red colorant XYZ relative tristimulus values
greenColorantTag
Green colorant XYZ relative tristimulus values
blueColorantTag
Blue colorant XYZ relative tristimulus values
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
TABLE 21.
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

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
the following equation,
Only the CIEXYZ encoding of the profile connection space can be used
with matrix/TRC models. A multidimensional table tag must be included if the
CIELAB encoding of the profile connection space is to be used.