# 6.3.2 Display Profile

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