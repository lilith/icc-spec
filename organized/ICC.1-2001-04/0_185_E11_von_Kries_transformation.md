# 0.185 E.1.1 von Kries transformation

File Format for Color Profiles
© 2001 ICC
– 87 –
Spec ICC.1:2001-04
Annex E
Chromatic Adaptation Tag
This document is intended to describe the Chromatic Adaptation Tag in more detail. The first part provides
examples of popular adaptation methods used today in creating profiles and the steps to generate the
proper matrix for them. The second part outlines the steps CMMs should take in dealing with the Chro-
matic Adaptation Tag
E.1    Calculating the Chromatic Adaptation Matrix
Although this is an optional tag, profile applications should include this tag to improve interoperability.  If
there is no chromatic adaptation required, because the actual viewing illuminant is D50, an identity matrix
should be stored in this tag.
Examples of chromatic adaptation methods which can be described by the above matrix are the von Kries
transformation, the linearized Bradford transformation (the same as linearized CIECAM97 transformation),
and a linear re-scaling of CIE XYZ values, a.k.a  “wrong”  von Kries transformation.
E.1.1  von Kries transformation
The following von Kries matrix is used for computations of cone response values:
(E.1)
The calculations of corresponding (visually equivalent) CIE XYZ values between two white points can be
expressed in terms of the following matrix transformation:
(E.2)
Where:
(E.3)
(E.4)
ρ
γ
β
0.40024 0.70760
0.08081
–
0.22630
–
1.16532 0.04570
0.0
0.0
0.91822
X
Y
Z
MvKries
X
Y
Z
=
=
Xpcs
Ypcs
Zpcs
MvKries

–
ρpcs ρsrc
⁄

ϒpcs ϒsrc
⁄

βpcs βsrc
⁄
MvKries
Xsrc
Ysrc
Zsrc
=
ρsrc
γsrc
βsrc
MvKries
XWPsrc
YWPsrc
ZWPsrc
=
ρpcs
γpcs
βpcs
MvKries
XWPpcs
YWPpcs
ZWPpcs
=

File Format for Color Profiles
© 2001 ICC
– 88 –
Spec ICC.1:2001-04
 XYZWPsrc   represents the illuminant of the actual device viewing condition.
Therefore, the chromatic adaptation matrix Madapt can be derived by concatenating three matrices shown
above, as follows:
(E.5)
E.1.2   Linearized Bradford/CIECAM97 transformation
When full adaptation is assumed and a negligible non-linearity in the blue channel is omitted, the Bradford
transformation is identical to the CIECAM97 transformation. Under the above assumption both become the
same variant of a cone-space transform. Similarly as in von Kries method, the cone response values can
be found through the matrix equation:
(E.6)
The calculations of corresponding (visually equivalent) CIE XYZ values between two white points are the
same as in von Kries transformation and similarly, the following chromatic adaptation matrix can be
derived:
(E.7)
Where:
(E.8)
(E.9)
XYWPpcs represents the illuminant of the reference viewing condition.
Madapt
MvKries

–
ρpcs ρsrc
⁄

ϒpcs ϒsrc
⁄

βpcs βsrc
⁄
MvKries
=
ρ
γ
β
0.8951
0.2664
0.1614
–
0.7502
–
1.7135
0.0367
0.0389
0.0685
–
1.0296
X
Y
Z
MBFD
X
Y
Z
=
=
Madapt
MBFD

–
ρpcs ρsrc
⁄

ϒpcs ϒsrc
⁄

βpcs βsrc
⁄
MBFD
=
ρsrc
γsrc
βsrc
MBFD
XWPsrc
YWPsrc
ZWPsrc
=
ρpcs
γpcs
βpcs
MBFD
XWPpcs
YWPpcs
ZWPpcs
=