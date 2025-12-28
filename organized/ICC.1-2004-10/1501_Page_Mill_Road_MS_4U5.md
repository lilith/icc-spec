# 1501 Page Mill Road, MS 4U5

Palo Alto, CA 94304
Phone: (415)-857-3908
Fax: (415)-857-4320
Internet: stokes@hpl.hp.com

November 20, 1995
iii
© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
Founding Members
Adobe Systems Inc.
Agfa-Gevaert N.V.
Apple Computer, Inc.
Eastman Kodak Company
FOGRA (Honorary)
Microsoft Corporation
Silicon Graphics, Inc.
Sun Microsystems, Inc.
Taligent, Inc.
Regular Members
Barco Graphics N.V.
Canon Information Systems
ColorAge, Inc.
Corbis Productions
Dainippon Screen Corporate
Fuji Photo Film U.S.A., Inc.
Harlequin, Inc.
Hewlett Packard Company
Light Source
Linotype-Hell AG
LOGO
Macbeth
Pantone, Inc.
Polaroid Corporation
Scitex Corporation Ltd.
Sony Corporation
Toppan Printing Co., Ltd.
Trumatch, Inc.
X-Rite, Incorporated
Xerox Corporation

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
iv
November 20, 1995
Table of Contents
Copyright Notice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ii
Licenses and Trademarks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ii
For additional information on the ICC:  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ii
Founding Members . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . iii
Regular Members. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . iii

Introduction

0.1. Intended Audience . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1
0.2. Organizational Description of This Specification. . . . . . . . . . . . . . . . . . . . . . 1
0.3.  International Color Consortium  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
0.4. Device Profiles. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
0.5. Profile Element Structure. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
0.6. Embedded Profiles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
0.7.  Registration Authority  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
0.8.  Redundant Data Arbitration  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5

Scope

Normative references

Conformance

Definitions

Notation, symbols and abbreviations

5.1. General . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
5.2.  Basic Numeric Types. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12

Requirements

6.1.  Header Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
6.1.1. Profile size. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
6.1.2.  CMM Type . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
6.1.3. Profile Version . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
6.1.4.  Profile/Device class . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
6.1.5. Color Space Signatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
6.1.6. Profile Connection Space Signatures  . . . . . . . . . . . . . . . . . . . . . . . . . . 20
6.1.7.  Primary Platform Signature  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
6.1.8. Profile Flags  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
6.1.9. Device manufacturer and model:  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
6.1.10.  Attributes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21

November 20, 1995
v
© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
6.1.11. Rendering Intent: . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
6.1.12. Profile Creator  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
6.2. Tag Table Definition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
6.2.1. Tag Signature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
6.2.2.  Offset. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
6.2.3.  Element Size. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
6.2.4. Tag Data Requirements. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
6.3.  Device Profile Requirements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
6.3.1.  Input Profile. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
6.3.1.1. Monochrome Input Profiles  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
6.3.1.2. RGB Input Profiles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
6.3.1.3. CMYK Input Profiles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
6.3.2.  Display Profile. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
6.3.2.1. Monochrome Display Profiles. . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
6.3.2.2. RGB Display Profiles  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
6.3.3.  Output Profile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28
6.3.3.1. Monochrome Output Profiles . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
6.3.3.2. RGB and CMYK Output Profiles . . . . . . . . . . . . . . . . . . . . . . . . . 30
6.3.4. Additional Profile Formats. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
6.3.4.1. DeviceLink Profile  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
6.3.4.2.  ColorSpaceConversion Profile . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
6.3.4.3. Abstract Profile . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32
6.3.4.4. Named Color Profile. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
6.4. Tag Descriptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
6.4.1. AToB0Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
6.4.2. AToB1Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
6.4.3. AToB2Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36
6.4.4. blueColorantTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36
6.4.5. blueTRCTag  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36
6.4.6. BToA0Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36
6.4.7. BToA1Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
6.4.8. BToA2Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
6.4.9. calibrationDateTimeTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
6.4.10. charTargetTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
6.4.11. copyrightTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
6.4.12. deviceMfgDescTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
6.4.13. deviceModelDescTag  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
6.4.14. gamutTag  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
6.4.15. grayTRCTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
6.4.16. greenColorantTag  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
6.4.17. greenTRCTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
6.4.18. luminanceTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
6.4.19. measurementTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
6.4.20. mediaBlackPointTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
6.4.21. mediaWhitePointTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
6.4.22. namedColorTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
vi
November 20, 1995
6.4.23. namedColor2Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
6.4.24. preview0Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
6.4.25. preview1Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
6.4.26. preview2Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
6.4.27. profileDescriptionTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
6.4.28. profileSequenceDescTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
6.4.29. ps2CRD0Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
6.4.30. ps2CRD1Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
6.4.31. ps2CRD2Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
6.4.32. ps2CRD3Tag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43
6.4.33. ps2CSATag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43
6.4.34. ps2RenderingIntentTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43
6.4.35. redColorantTag  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
6.4.36. redTRCTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
6.4.37. screeningDescTag  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
6.4.38. screeningTag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
6.4.39. technologyTag  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
6.4.40. ucrbgTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
6.4.41. viewingCondDescTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
6.4.42. viewingConditionsTag . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
6.5. Tag Type Definitions  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
6.5.1. curveType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
6.5.2. dataType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
6.5.3. dateTimeType. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
6.5.4. lut16Type. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
6.5.5. lut8Type. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
6.5.6. measurementType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54
6.5.7. namedColorType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
6.5.8. namedColor2Type . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57
6.5.9. profileSequenceDescType. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58
6.5.10. s15Fixed16ArrayType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
6.5.11. screeningType. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
6.5.12. signatureType. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
6.5.13. textDescriptionType  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
6.5.14. textType. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
6.5.15. u16Fixed16ArrayType. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
6.5.16. ucrbgType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 64
6.5.17. uInt16ArrayType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 64
6.5.18. uInt32ArrayType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 65
6.5.19. uInt64ArrayType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 65
6.5.20. uInt8ArrayType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 65
6.5.21. viewingConditionsType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 66
6.5.22. XYZType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 66
Annex A :Color Spaces

November 20, 1995
vii
© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
A.1. Profile Connection Spaces  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 67
Annex B :Embedding Profiles

B.1. Embedding ICC Profiles in PICT Files  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 71
B.2.  Embedding ICC Profiles in EPS Files . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 72
B.3.  Embedding ICC Profiles in TIFF Files . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 75
Annex C :C Header File Example

Annex D :PostScript Level 2 Tags

Annex E :Profile Connection Space Explanation

E.1. Introduction. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 102
E.2. Colorimetry and Its Interpretation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 103
E.3. Color Measurements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 105
E.4. Colorimetry Corrections and Adjustments in Output Profiles . . . . . . . . 106
E.5. Output to reflection print media . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
E.6. Output to transparency media . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108
E.7. Negative media. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
E.8. Monitor display  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
E.9. Colorimetry Corrections and Adjustments in Input Profiles. . . . . . . . . . 110
E.10. Scanned reflection prints. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
E.11. Scanned transparencies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
E.12. Scanned negatives  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
E.13. Computer graphics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
E.14. Scene capture. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
E.15. Colorimetric input . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
E.16. Techniques for Colorimetry Corrections. . . . . . . . . . . . . . . . . . . . . . . . . . 113

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 0 : Introduction