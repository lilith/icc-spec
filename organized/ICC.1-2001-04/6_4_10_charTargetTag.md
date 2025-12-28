# 6.4.10 charTargetTag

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

File Format for Color Profiles
© 2001 ICC
– 31 –
Spec ICC.1:2001-04
original device performance. The tag embeds the exact data file format defined in the ANSI or ISO stan-
dard which is applicable to the device being characterized. 
Examples are the data formats described in ANSI IT8.7/1-1993 section 4.10 and ANSI IT8.7/2-1993 sec-
tion 4.10.  Each of these file formats contains an identifying character string as the first few bytes of the for-
mat, allowing an external parser to determine which data file format is being used. This provides the
facilities to include a wide range of targets using a variety of measurement specifications in a standard
manner.
Note: The IT8 specifications do not currently have a keyword which identifies the set as being ref-
erence data as opposed to device response data. An addition to enable this additional data set is
being considered by the IT8 committee.
6.4.11  chromaticAdaptationTag
Tag Type:  s15Fixed16ArrayType
Tag Signature:   'chad'  (63686164h)
This tag converts the input XYZ color, measured at a device's specific viewing conditions, to the output
XYZ color in the PCS viewing conditions after complete adaptation.
The tag reflects the survey of the currently used methods of conversion, all of which can be formulated as
a matrix transformation. Such a 3 by 3 chromatic adaptation matrix is organized as a 9-element array of
signed 15.16 numbers (s15Fixed16ArrayType tag). Similarly as in the other occurrences of a 3 by 3 matrix
in the ICC tags, the dimension corresponding to the matrix rows varies least rapidly while the one corre-
sponding to the matrix columns varies most rapidly.
 
(15)
 
(16)
Where XYZsrc represents the value in the actual device viewing condition and XYZpcs represents the
chromatically adapted value in the reference viewing condition.
The chromatic adaptation matrix is a combination of three separate conversions:
1)  Conversion of source CIE XYZ tristimulus values to cone response tristimulus values.
2)  Adjustment of the cone response values for an observer’s chromatic adaptation. 
3)  Conversion of the adjusted cone response tristimulus back to CIE XYZ values.
6.4.12  chromaticityTag
Tag Type:  chromaticityType
Tag Signature:  ‘chrm’  (6368726Dh)
array
a0 a1 a2 a3 a4 a5 a6 a7 a8
=
Xpcs
Ypcs
Zpcs
a0 a1 a2
a3 a4 a5
a6 a7 a8
Xsrc
Ysrc
Zsrc
=