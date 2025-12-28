# 0.188 E.2 Applying the Chromatic Adaptation Matrix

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

File Format for Color Profiles
© 2001 ICC
– 90 –
Spec ICC.1:2001-04
For profiles with LUT tags, the adjustments can be made after the values are converted into the PCS by
adding an extra processing step of undoing and redoing the chromatic adaptation.

File Format for Color Profiles
© 2001 ICC
– 91 –
Spec ICC.1:2001-04
Annex F
Summary of spec changes
This annex lists the major changes made to the specification for the past few spec revisions.  Minor edito-
rial and cosmetic changes are not listed.
These are the changes made from Revision ICC.1:1998-09
1.
The descriptions of the various rendering intents have been clarified.   (See 4.9 and all of A.3.)
Per: Online ballot #200015
2.
Two new attribute bits have been added to the profile header.  (See Table 17.)
Per: Online ballot #199805
3.
The interpretation of multidimensional tags is now defined in more situations.  (See Table 20 and all of 
Section 6.3)
 Per: Online ballot #200016
4.
Multidimensional tags are now allowed in monochrome device profiles.  (See 6.3.1.1, 6.3.2.1,  and 
6.3.3.1.)
Per: Online ballot #200016
5.
A new optional tag, chromaticAdaptationTag, has been added.  (See 6.4.11 and Annex E.)
Per: Online ballot #200010
6.
A new optional tag, chromaticityTag, has been added.  (See 6.4.12 and 6.5.1.)
Per: Online ballot #199908
7.
The description of gamutTag has been reworded to make clear that its input is PCS values.  (See 
6.4.18.)
Per: Spec Editing WG
8.
The descriptions of lut8Type and lut16Type have been expanded to explain how tables map to one 
another. (See 6.5.7, 6.5.8, and A.2.)
Per: Online ballot #199806
9.
The offset of the name prefix in namedColorType has been corrected to read "16..t".  (See Table 56.)
Per: Spec Editing WG
10.  A rule was added to prevent the modification of certain text inside textDescriptionType strings. (See 
6.5.17.)
11.  The illumination level of the reference viewing condition is defined as 500 lux (previously it was 
undefined). (See A.1)
Per: Online Ballot #200101
12.  The term "relative colorimetry" has been changed to "media-relative colorimetry" and the term 
"absolute colorimetry" has been changed to "ICC-absolute colorimetry" to avoid confusion with CIE  
terminology.  (See A.3.1.2 and A.3.1.3.)
 Per: Online ballot #200015
13.  The C header file example has been removed from the specification.  It can be found online at the ICC 
Web site. 
Per: Spec Editing WG
14.  The formatting has been altered to more closely match the format of ISO and IEC standards.  (Note: 
This specification is not an International Standard, and it does not meet all of the ISO/IEC drafting 
rules.)
Per: Spec Editing WG
These are the changes made from Version 3.4 (August 1997):