# 6.3.1.3 N-component LUT-based Input Profiles

File Format for Color Profiles
© 2001 ICC
– 21 –
Spec ICC.1:2001-04
 
(5)
(6)
Only the CIEXYZ encoding of the profile connection space can be used with matrix/TRC models. This pro-
file may be used for any device which has a three-component color space suitably related to XYZ by this
model.  If the color space is not RGB, then devicer, deviceg, and deviceb in equations (3) and (6) are
replaced by the proper device components.
An AToB0Tag must be included if the CIELAB encoding of the profile connection space is to be used.
Additional multidimensional tags (AToB0Tag, AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag)
may also be included.  If these are present, their usage shall be as defined in Table 20.
In addition, a gamutTag may be included.  The usage of this tag is identical as in output profiles
(Section 6.3.3.2).
6.3.1.3  N-component LUT-based Input Profiles
The AToB0Tag represents a device model described by the lut8Type or lut16Types. This tag provides the
parameter data for an algorithm that includes a set of non-interdependent per-channel tone reproduction
curves, a multi-dimensional lookup table and a set of non-interdependent per-channel linearization curves.
The mathematical model implied by this data is described in detail in 6.5.7 and 6.5.8 that specify the gen-
eral lookup table tag element structures.
Additional multidimensional tags (AToB1Tag, AToB2Tag, BToA0Tag, BToA1Tag, BToA2Tag) may also be
included.  If these are present, their usage shall be as defined in Table 20.
In addition, a gamutTag may be included. The usage of this tag is identical as in output profiles
(Section 6.3.3.2).
Table 23 — N-component LUT-based input profile required tags
Tag Name
General Description
profileDescriptionTag
Structure containing invariant and localizable versions of 
the profile name for display
AToB0Tag
Device to PCS: 8-bit or 16-bit data 
mediaWhitePointTag
Media XYZ white point 
copyrightTag
7-bit ASCII profile copyright information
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