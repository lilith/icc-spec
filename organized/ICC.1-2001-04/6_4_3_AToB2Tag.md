# 6.4.3 AToB2Tag

File Format for Color Profiles
© 2001 ICC
– 29 –
Spec ICC.1:2001-04
6.4.1  AToB0Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘A2B0’  (41324230h)
Device to PCS: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8.
6.4.2  AToB1Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘A2B1’  (41324231h)
Device to PCS: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8. 
6.4.3  AToB2Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘A2B2’  (41324232h)
outputResponseTag
Description of the desired device response
preview0Tag
Preview transformation: 8-bit or 16-bit data
preview1Tag
Preview transformation: 8-bit or 16-bit data
preview2Tag
Preview transformation: 8-bit or 16-bit data
profileDescriptionTag
Profile description for display
profileSequenceDescTag
Profile sequence description from source to destination
ps2CRD0Tag
PostScript Level 2 color rendering dictionary: perceptual
ps2CRD1Tag
PostScript Level 2 color rendering dictionary: colorimetric
ps2CRD2Tag
PostScript Level 2 color rendering dictionary: saturation
ps2CRD3Tag
PostScript Level 2 color rendering dictionary: ICC-absolute
ps2CSATag
PostScript Level 2 color space array
ps2RenderingIntentTag
PostScript Level 2 Rendering Intent
redColorantTag
Relative XYZ values of red phosphor or colorant
redTRCTag
Red channel tone reproduction curve
screeningDescTag
Screening attributes description 
screeningTag
Screening attributes such as frequency, angle and spot 
shape 
technologyTag
Device technology information such as LCD, CRT, Dye Sub-
limation, etc.
ucrbgTag
Under color removal and black generation description
viewingCondDescTag
Viewing condition description
viewingConditionsTag
Viewing condition parameters
Table 32 — Tag list  (Part 2 of 2)

File Format for Color Profiles
© 2001 ICC
– 30 –
Spec ICC.1:2001-04
Device to PCS: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8.
6.4.4  blueColorantTag
Tag Type:  XYZType
Tag Signature:  ‘bXYZ’  (6258595Ah)
The relative XYZ values of blue phosphor or colorant.
6.4.5  blueTRCTag
Tag Type:  curveType
Tag Signature:  ‘bTRC’  (62545243h)
Blue channel tone reproduction curve. The first element represents no colorant (white) or phosphors
(black) and the last element represents 100 percent colorant (blue) or 100 percent phosphor (blue).
6.4.6  BToA0Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘B2A0’  (42324130h)
PCS to Device space: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8. 
6.4.7  BToA1Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘B2A1’  (42324131h)
PCS to Device space: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8. 
6.4.8  BToA2Tag
Tag Type:  lut8Type or lut16Type
Tag Signature:  ‘B2A2’  (42324132h)
PCS to Device space: 8-bit or 16-bit data. The processing mechanisms are described in 6.5.7 and 6.5.8.
6.4.9  calibrationDateTimeTag
Tag Type:  dateTimeType
Tag Signature:  ‘calt’  (63616C74h)
Profile calibration date and time. Initially, this tag matches the contents of the profile header’s creation
date/time field. This allows applications and utilities to verify if this profile matches a vendor’s profile and
how recently calibration has been performed.
6.4.10  charTargetTag
Tag Type:  textType
Tag Signature:  ‘targ’  (74617267h)
This tag contains the measurement data for a characterization target such as IT8.7/2. This tag is provided
so that distributed utilities can create transforms “on the fly” or check the current performance against the