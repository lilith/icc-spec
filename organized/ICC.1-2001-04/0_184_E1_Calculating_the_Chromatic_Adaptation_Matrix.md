# 0.184 E.1 Calculating the Chromatic Adaptation Matrix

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