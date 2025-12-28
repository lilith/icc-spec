# 0.189 Annex F Summary of spec changes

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

File Format for Color Profiles
© 2001 ICC
– 92 –
Spec ICC.1:2001-04
1.
The Normative References have been brought up to date and expanded to include all cited 
International Standards.  (See clause 2.)  
Per: Spec Editing WG
2.
The CMM Type and Primary Platform signatures are now allowed to be set to zero.  (See 6.1.2 and 
6.1.7.) 
Per: Resolution voted 1998-03-15
3.
The profile version number in the header has been changed to 2.2.0. (See 6.1.3.)
Per: Resolution voted 1998-07-24
4.
The terms “low n bits” and “first n bits” have been changed to “least-significant n bits” to avoid 
confusion.  (See 6.1.8, 6.1.10, 6.1.11, 6.2.2, and 6.5.) 
Per: Spec Editing WG
5.
A tag can now only appear once in a profile.  (See 6.2.) 
Per: Resolution voted 1998-03-15
6.
The table describing the interpretation of context-dependent tags has been expanded to explicitly list 
the contexts where the interpretation is undefined.  (See Table 20.)
Per: Resolution voted 1998-07-24
7.
The rules concerning which classes of profiles can and cannot be embedded in images have been 
made consistent.  (See 6.3.4.2, 6.3.4.3 and B.)
Per: Resolution voted 1998-03-15
8.
A new optional tag, deviceSettingsTag, has been added. (See 6.4.17 and 6.5.6.) 
Per: Online ballot #199706
9.
A new optional tag, outputResponseTag, has been added. (See 6.4.28 and 6.5.13.)  The new basic 
numeric type response16Number has been added to support the responseCurveSet16Type.  (See 
5.3.2.)  
Per: Online ballot #199801  
10. The possibility for alignment problems in crdInfoType has been pointed out. (See 6.5.2.)  
Per: Spec Editing WG
11. All curveType tags now must follow the same interpretation rules for zero-entry and one-entry tables.  
(See 6.5.3.) 
Per: Resolution voted 1998-03-15
12. The method for embedding profiles in GIF images has been added. (See B.5.) 
Per: Online ballot #199704
13. The C header file has been updated to reflect the addition of new tags.
Per: Spec Editing WG
These are the changes made from Version 3.3 (November 1996): 
1.
The Definitions clause has been updated.  (See clause 4.)
Per: Spec Editing WG
2.
A new clause has been added for symbols and abbreviations used in the Specification.  Abbreviations 
that were previously under Definitions have been moved to the new clause.  (See 5.2.)
Per: Spec Editing WG
3.
The dataType and textType descriptions now spell out how the data size is calculated.  (See 6.5.4 and 
6.5.18.) 
Per: Spec Editing WG
4.
The method for embedding profiles in JFIF images has been added. (See B.4.)  
Per: Online ballot #199701

File Format for Color Profiles
© 2001 ICC
– 93 –
Spec ICC.1:2001-04
5.
The C header file  has been updated.  The conditional compilation has been altered to provide a 
default definition of the data types in all circumstances.  The typedef for icCrdInfoType has been 
altered, and comments have been added to explain its use. 
Per: Spec Editing WG
These are the changes made from Version 3.2 (November 1995): 
1.
The requirements for Input Profiles have changed. Instead of having categories for RGB and CMYK 
input devices, the requirements have been changed to cover “three-component matrix-based” profiles 
and “N-component LUT-based” profiles. (See 6.3.1.2 and 6.3.1.3.)
Per: Online ballot with results reported on 1996-07-15
2.
The list of color space signatures has expanded to include generic color spaces (2colorData to 
15colorData). (See Table 13.)
Per: Resolution voted 1996-07-15
3.
The profile version number in the header has been changed to 2.1.0. (See 6.1.3.)
Per: Included in "NCLR" (generic color space) resolution
4.
A new optional tag, crdInfoTag, has been added. (See 6.4.14, 6.5.2, and C.1.)
Per: Resolution voted 1996-03-28
5.
The signature of namedColor2Type was incorrectly listed as ‘ncol’ in Version 3.2 of the spec. The 
correct signature is ‘ncl2’. (See Table 57.)
Per: Spec Editing WG
6.
The description of the PCS encodings has been rewritten to clarify some issues. The actual encodings 
have not changed. (See A.1.)
Per: Resolution voted 1996-07-15
7.
The possibility for alignment problems in textDescriptionType and ucrbgType has been pointed out. 
(See 6.5.17 and 6.5.20.)
Per: Resolution voted 1996-07-15
8.
The examples for embedding profiles in EPS files have been corrected to show the required colon (:) 
after %%BeginSetColorSpace and %%BeginRenderingIntent. (See B.2.) 
Per: Spec Editing WG