# 0.182 D.16 Techniques for colorimetry corrections

File Format for Color Profiles
© 2001 ICC
– 86 –
Spec ICC.1:2001-04
D.16  Techniques for colorimetry corrections
As we have seen, if the viewing conditions of the medium are different from the reference (e.g., projected
slides or video viewed in dim or dark surround), corrections to the colorimetry of the reproduction should be
applied.1) These should be designed to correct for differences in the flare light present in these environ-
ments, as well as the effects of non-normal surround, brightness adaptation to the absolute radiant flux of
the illumination, and any other effects that are found to be significant. And if the medium was intended to
be viewed under an illuminant of different chromaticity than that of D50, the profile should incorporate cor-
rections for chromatic adaptation; these can simply be based on a linear scaling in XYZ (which happens
automatically in the CIELAB system); alternatively, it can be based on the linear Von Kries transformation 2)
(or, if preferred, a more sophisticated, nonlinear model of color appearance, such as that of Hunt3) or
Nayatani4)). 
If the creators of device profiles universally apply these corrections to their colorimetric data, the PCS will
have a universal, unambiguous interpretation, and images rendered “colorimetrically” will evoke (as nearly
as possible) the same appearance, regardless of the medium and viewing environment of the reproduc-
tion. In this way, the same image can be rendered on photographic transparency material, various reflec-
tive print media, CRT’s, etc., and will, by and large, appear similar to the viewer. This goal cannot be
achieved simply by matching the colorimetry of the reproductions. Various forms of explicit gamut com-
pression and input effects can be made available for situations where other goals are important; the rec-
ommended PCS interpretation does not limit these possibilities in any way: it merely facilitates the default
behavior of the color-management system.
1) Hunt, op. cit., pp. 56–61.
2) R.W.G. Hunt, Measuring Color, Ellis Horwood, pp. 70–71.
3) Ibid., pp. 146–173.
4) Y. Nayatani, K. Takahama, and H. Sobagaki, “Prediction of color appearance under various adapting conditions”,
Color Res. Appl., 11, 62 (1986).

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