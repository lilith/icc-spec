# 0.186 E.1.2 Linearized Bradford/CIECAM97 transformation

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

File Format for Color Profiles
© 2001 ICC
– 89 –
Spec ICC.1:2001-04
E.1.3 “ Wrong” von Kries transformation.
This method consists of applying the von Kries type transformation to normalized CIE XYZ values instead
of cone response tristimulus values. The calculation of corresponding (visually equivalent) CIE XYZ values
between two white points are expressed in terms of the following matrix transformation:
(E.10)
Where XYZWPpcs represents the illuminant of the reference viewing condition and XYZWPsrc represents the
illuminant of the actual device viewing condition.  
In this case the chromatic adaptation matrix is the above 3 by 3 matrix.
E.2    Applying the Chromatic Adaptation Matrix
The CMM should look at the source and destination profiles to determine what adjustments can be made.
There are several possibilities:
1. Neither profile has the chromaticAdaptationTag.  No action can be taken.
2. Both profiles have the chromaticAdaptationTag. If the same method is used, no action should be taken.
If different methods are used, undo them first before using a consistent method of the CMM’s choice.
3. Only one profile has chromaticAdaptationTag.   Processing is implementation dependent.
Here is a step by step example of how to do the adjustments in the CMM if the color transformation is cre-
ated from two RGB Display profiles containing the chromaticAdaptationTag.
Step 1. Determine if the two methods are the same. If the two matrices are identical, the chromatic adapta-
tion methods are the same. If the matrices are different, the methods could still be the same while the
actual viewing illuminants are different. One easy way to test this is: if M1 and M2 represent the chromatic
adaptation matrices from profile 1 and 2 respectively, it can be proven that chromatic adaptation algo-
rithms are the same if the following matrix equation holds true: M1 * M2 == M2 * M1. We can stop here if
two algorithms are the same.
Step 2. Determine the actual device viewing illuminant for profile 1. This can be achieved by applying the
inverse chromatic adaptation matrix to the PCS D50 XYZ value.
Step 3. Invert the red, green, and blue values stored in the colorant tags to the actual device illuminant val-
ues.  This is accomplished by applying the inverse of the chromatic adaptation matrix for each colorant.
Step 4. Calculate the new chromatic adaptation matrix. Follow the examples of E.1. Use your favorite cone
response matrix and generate a new matrix.
Step 5. Generate new D50 relative colorant values for red, green, and blue by applying the matrix calcu-
lated in step 4 to colorant values in the device illuminant derived in step 3.
Step 6. Repeat steps 2 to 5 for profile 2.
Xpcs
Ypcs
Zpcs
XWPpcs XWPsrc
⁄

YWPpcs YWPsrc
⁄

ZWPpcs ZWPsrc
⁄
Xsrc
Ysrc
Zsrc
=