# 6.3.1.1 Monochrome Input Proﬁles

The mathematical model implied by this data is
. This represents a simple tone
reproduction curve adequate for most monochrome input devices. The
connection   values in this equation should represent the achromatic channel of
the profile connection space. If the inverse of this is desired, then the following
equation is used,
.
Multidimensional tables are not allowed to be included in monochrome
profiles.
Proﬁle
Tag Name
Interpretation
Input Proﬁle
AToB0Tag
none
Display Proﬁle
AToB0Tag
none
Output Proﬁle
BToA0Tag
perceptual rendering
Output Proﬁle
BToA1Tag
colorimetric rendering
Output Proﬁle
BToA2Tag
saturation rendering
Input Proﬁle
grayTRCTag
depends on intent
Display Proﬁle
grayTRCTag
additive
Output Proﬁle
grayTRCTag
subtractive
TABLE 19.
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable
versions of the proﬁle name for display
grayTRCTag
Gray tone reproduction curve (TRC)
mediaWhitePointTag
Media XYZ white point
copyrightTag
7 bit ASCII proﬁle copyright information
TABLE 20.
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

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements