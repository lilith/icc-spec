# 6.4.8 BToA2Tag

Tag Type : lut8Type xor lut16Type
Tag Signature : ‘B2A2’
42324132h
PCS to Device space: 8 bit or 16 bit data. The processing mechanisms are
described in clauses 6.5.4 'lut16Type' and 6.5.5 'lut8Type'.
6.4.9  calibrationDateTimeTag
Tag Type : dateTimeType
Tag Signature : ‘calt’
63616C74h
Profile calibration date and time. Initially, this tag matches the contents of the
creationDateTime header flag. This allows applications and utilities to verify if
this profile matches a vendor’s profile and how recently calibration has been
performed.
6.4.10  charTargetTag
Tag Type : textType
Tag Signature : ‘targ’
74617267h
This tag contains the measurement data for a characterization target such as
IT8.7/2. This tag is provided so that distributed utilities can create transforms
“on the fly” or check the current performance against the original device
performance. The tag embeds the exact data file format defined in the ANSI or
ISO standard which is applicable to the device being characterized.
Examples are the data formats described in ANSI IT8.7/1-1993 section
4.10, ANSI IT8.7/2-1993 section 4.10 and ANSI IT8.7/3 section 4.10.   Each of
these file formats contains an identifying character string as the first few bytes of
the format, allowing an external parser to determine which data file format is
being used. This provides the facilities to include a wide range of targets using a
variety of measurement specifications in a standard manner.
Note: The IT8 specifications do not currently have a keyword which

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
identifies the set as being reference data as opposed to device response
data. An addition to enable this additional data set is being considered by
the IT8 committee.
6.4.11  copyrightTag
Tag Type : textType
Tag Signature : ‘cprt’
63707274h
This tag contains the 7 bit ASCII text copyright information for the profile.
6.4.12  deviceMfgDescTag
Tag Type : textDescriptionType
Tag Signature : ‘dmnd’
646D6E64h
Structure containing invariant and localizable versions of the device
manufacturer for display. The content of this structure is described in clause
6.5.13 'textDescriptionType'.
6.4.13  deviceModelDescTag
Tag Type : textDescriptionType
Tag Signature : ‘dmdd’
646D6464h
Structure containing invariant and localizable versions of the device model for
display. The content of this structure is described in clause 6.5.13
'textDescriptionType'.
6.4.14  gamutTag
Tag Type : lut8Type xor lut16Type
Tag Signature : ‘gamt’
67616D74h
Out of Gamut tag: 8 bit or 16 bit data. The processing mechanisms are described
in clauses 6.5.4 'lut16Type' and 6.5.5 'lut8Type'.
The CLUT tag has a single output. If the output value is 0, the input color
is in gamut. If the output is non-zero, the input color is out of gamut, with the
number “n+1” being at least as far out of the gamut as the number “n”.
6.4.15  grayTRCTag
Tag Type : curveType
Tag Signature : ‘kTRC’
6B545243h

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
Gray tone reproduction curve.   The tone reproduction curve provides the
necessary information to convert between a single device channel and the
CIEXYZ encoding of the profile connection space. The first element represents
no colorant (white) or phosphors (black) and the last element represents 100
percent colorant (black) or 100 percent phosphor (white).
The count value specifies the number of entries in the curve table except
as follows:
when count is 0, then a linear response (slope equal to 1.0) is assumed,
when count is 1, then the data entry is interpreted as a simple gamma
value encoded as a u8Fixed8Number.
Gamma is interpreted canonically and NOT as an inverse.
6.4.16  greenColorantTag
Tag Type : XYZType
Tag Signature : ‘gXYZ’
6758595Ah
Relative XYZ values of green phosphor or colorant.
6.4.17  greenTRCTag
Tag Type : curveType
Tag Signature : ‘gTRC’
67545243h
Green channel tone reproduction curve.    The first element represents no
colorant (white) or phosphors (black) and the last element represents 100 percent
colorant (green) or 100 percent phosphor (green).
The count value specifies the number of entries in the curve table except
as follows:
when count is 0, then a linear response (slope equal to 1.0) is assumed,
when count is 1, then the data entry is interpreted as a simple gamma
value encoded as a u8Fixed8Number.
Gamma is interpreted canonically and NOT as an inverse.
6.4.18  luminanceTag
Tag Type : XYZType

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
Tag Signature : ‘lumi’
6C756D69h
Absolute luminance of devices is in candelas per meter squared as described by
the Y channel. The X and Z channels are ignored in all cases.
6.4.19  measurementTag
Tag Type : measurementType
Tag Signature : ‘meas’
6D656173h
Alternative measurement specification such as a D65 illuminant instead of the
default D50.
6.4.20  mediaBlackPointTag
Tag Type : XYZType
Tag Signature : ‘bkpt’
626b7074h
This tag specifies the media black point and is used for generating absolute
colorimetry. It is referenced to the profile connection space so that the media
black point as represented in the PCS is equivalent to this tag value. If this tag is
not present, it is assumed to be (0,0,0).
6.4.21  mediaWhitePointTag
Tag Type : XYZType
Tag Signature : ‘wtpt’
77747074h
This tag specifies the media white point and is used for generating absolute
colorimetry. It is referenced to the profile connection space so that the media
white point as represented in the PCS is equivalent to this tag value.
6.4.22  namedColorTag
Tag Type : namedColorType
Tag Signature :  ‘ncol’
6E636F6Ch
NOTE: This tag is obsolete, and should not be used in new profiles.  Use
namedColor2Tag instead.
Named color reference transformation for converting between named
color sets and the profile connection space or device color spaces.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
6.4.23  namedColor2Tag
Tag Type : namedColor2Type
Tag Signature :  ‘ncl2’
6E636C32h
Named color information providing a PCS and optional device representation
for a list of named colors.  The namedColorTag should no longer be used.
6.4.24  preview0Tag
Tag Type : lut8Type xor lut16Type
Tag Signature : ‘pre0’
70726530h
Preview transformation from PCS to device space and back to the PCS: 8 bit or
16 bit data.   The processing mechanisms are described in clauses 6.5.4
'lut16Type' and 6.5.5 'lut8Type'.
6.4.25  preview1Tag
Tag Type : lut8Type xor lut16Type
Tag Signature : ‘pre1’
70726531h
Preview transformation from the PCS to device space and back to the PCS: 8 bit
or 16 bit data.   The processing mechanisms are described in clauses 6.5.4
'lut16Type' and 6.5.5 'lut8Type'.
6.4.26  preview2Tag
Tag Type : lut8Type xor lut16Type
Tag Signature : ‘pre2’
70726532h
Preview transformation from PCS to device space and back to the PCS: 8 bit or
16 bit data.   The processing mechanisms are described in clauses 6.5.4
'lut16Type' and 6.5.5 'lut8Type'.
6.4.27  proﬁleDescriptionTag
Tag Type : textDescriptionType
Tag Signature : ‘desc’
64657363h
Structure containing invariant and localizable versions of the profile description
for display. This content of this structure is described in clause 6.5.13
'textDescriptionType'. This invariant description has no fixed relationship to the
actual profile disk file name.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
6.4.28  proﬁleSequenceDescTag
Tag Type : profileSequenceDescType
Tag Signature : ‘pseq’
70736571h
Structure containing a description of the profile sequence from source to
destination, typically used with the devicelink profile. This content of this
structure is described in clause 6.5.9 'profileSequenceDescType'.
6.4.29  ps2CRD0Tag
Tag Type : dataType
Tag Signature : ‘psd0’
70736430h
PostScript Level 2 Type 1 color rendering dictionary (CRD) for the Perceptual
rendering intent. This tag provides the dictionary operand to the
setcolorrendering operator. This tag can be used in conjunction with the
setcolorrendering operator on any PostScript Level 2 device.
See Annex D : 'PostScript Level 2 Tags', for the relationship between the
ICC profile data and PostScript Tags.
6.4.30  ps2CRD1Tag
Tag Type : dataType
Tag Signature : ‘psd1’
70736431h
PostScript Level 2 Type 1 CRD for the RelativeColorimetric rendering intent.
This tag provides the dictionary operand to the setcolorrendering operator. This
tag can be used in conjunction with the setcolorrendering operator on any
PostScript Level 2 device.
See Annex D : 'PostScript Level 2 Tags', for the relationship between the
ICC profile data and PostScript Tags.
6.4.31  ps2CRD2Tag
Tag Type : dataType
Tag Signature : ‘psd2’
70736432h
PostScript Level 2 Type 1 CRD for the Saturation rendering intent. This tag
provides the dictionary operand to the setcolorrendering operator. This tag can
be used in conjunction with the setcolorrendering operator on any PostScript
Level 2 device.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
See Annex D : 'PostScript Level 2 Tags', for the relationship between the
ICC profile data and PostScript Tags.
6.4.32  ps2CRD3Tag
Tag Type : dataType
Tag Signature : ‘psd3’
70736433h
PostScript Level 2 Type 1 CRD for the AbsoluteColorimetric rendering intent.
This tag provides the dictionary operand to the setcolorrendering operator. This
tag can be used in conjunction with the setcolorrendering operator on any
PostScript Level 2 device.
See Annex D : 'PostScript Level 2 Tags', for the relationship between the
ICC profile data and PostScript Tags.
6.4.33  ps2CSATag
Tag Type : dataType
Tag Signature : ‘ps2s’
70733273h
PostScript Level 2 color space array. This tag provides the array operand to the
setcolorspace operator. For color spaces that fit within the original PostScript
Level 2 device independent color model no operator verification need be
performed. For color spaces that fit only within extensions to this model,
operator verification is first required. An example of this would be for
Calibrated CMYK input color spaces which are supported via an extension. In
such cases where the necessary PostScript Level 2 support is not available,
PostScript Level 1 color spaces, such as DeviceCMYK, can be used, or the colors
can be converted on the host using a CMS. In the latter case, the PostScript Level
1 color operators are used to specify the device dependent (pre-converted)
colors. The PostScript contained in this tag expects the associated color values
instantiated either through setcolor or image to be in the range [0, 1].
See Annex D : 'PostScript Level 2 Tags', for the relationship between the
ICC profile data and PostScript Tags.
6.4.34  ps2RenderingIntentTag
Tag Type : dataType
Tag Signature : ‘ps2i’
70733269h
PostScript Level 2 rendering intent. This tag provides the operand to the
findcolorrendering operator. findcolorrendering is not necessarily supported on
all PostScript Level 2 devices, hence its existence must first be established.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
Standard values for ps2RenderingIntentTag are RelativeColorimetric,
AbsoluteColorimetric, Perceptual, and Saturation. These intents are meant to
correspond to the rendering intents of the profile's header.
See Annex D : 'PostScript Level 2 Tags', for the relationship between the
ICC profile data and PostScript Tags.
6.4.35  redColorantTag
Tag Type : XYZType
Tag Signature : ‘rXYZ’
7258595Ah
Relative XYZ values of red phosphor or colorant.
6.4.36  redTRCTag
Tag Type : curveType
Tag Signature : ‘rTRC’
72545243h
Red channel tone reproduction curve. The first element represents no colorant
(white) or phosphors (black) and the last element represents 100 percent colorant
(red) or 100 percent phosphor (red).
The count value specifies the number of entries in the curve table except
as follows:
when count is 0, then a linear response (slope equal to 1.0) is assumed,
when count is 1, then the data entry is interpreted as a simple gamma
value encoded as a u8Fixed8Number.
Gamma is interpreted canonically and NOT as an inverse.
6.4.37  screeningDescTag
Tag Type : textDescriptionType
Tag Signature : ‘scrd’
73637264h
Structure containing invariant and localizable versions of the screening
conditions. This content of this structure is described in clause 6.5.13
'textDescriptionType'.
6.4.38  screeningTag
Tag Type : screeningType

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
Tag Signature : ‘scrn’
7363726Eh
This tag contains screening information for a variable number of channels.
6.4.39  technologyTag
Tag Type : signatureType
Tag Signature : ‘tech’
74656368h
Device technology information such as CRT, Dye Sublimation, etc. The encoding
is such that:
Technology
signature
hex signature
Film Scanner
‘fscn’
6673636Eh
Digital Camera
‘dcam’
6463616Dh
Reﬂective Scanner
‘rscn’
7273636Eh
Ink Jet Printer
‘ijet’
696A6574h
Thermal Wax Printer
‘twax’
74776178h
Electrophotographic Printer
‘epho’
6570686Fh
Electrostatic Printer
‘esta’
65737461h
Dye Sublimation Printer
‘dsub’
64737562h
Photographic Paper Printer
‘rpho’
7270686Fh
Film Writer
‘fprn’
6670726Eh
Video Monitor
‘vidm’
7669646Dh
Video Camera
‘vidc’
76696463h
Projection Television
‘pjtv’
706A7476h
Cathode Ray Tube Display
‘CRT ‘
43525420h
Passive Matrix Display
‘PMD ‘
504D4420h
Active Matrix Display
‘AMD ‘
414D4420h
Photo CD
‘KPCD’
4B504344h
PhotoImageSetter
‘imgs’
696D6773h
Gravure
‘grav’
67726176h
Offset Lithography
‘offs’
6F666673h
Silkscreen
‘silk’
73696C6Bh
Flexography
‘ﬂex’
666C6578h
TABLE 33.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
6.4.40  ucrbgTag
Tag Type : ucrbgType
Tag Signature : ‘bfd ’
62666420h
Under color removal and black generation specification.    This tag contains
curve information for both under color removal and black generation in addition
to a general description. This content of this structure is described in clause
6.5.16 'ucrbgType'.
This tag provides descriptive information only and is not involved in the
processing model.
6.4.41  viewingCondDescTag
Tag Type : Tag Type: textDescriptionType
Tag Signature : ‘vued’
76756564h
Structure containing invariant and localizable versions of the viewing
conditions. This content of this structure is described in clause 6.5.13
'textDescriptionType'.
6.4.42  viewingConditionsTag
Tag Type : viewingConditionsType
Tag Signature : ‘view’
76696577h
Viewing conditions parameters.