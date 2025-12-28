# 10.20.3 Profile Description

For profiles conforming to ICC Profile Specification ICC.1:2001-12 (ICC V4.0.0) and later, the entire 
multiLocalizedUnicodeType contents of the Profile Description Tag shall be included in the Profile Identifier 
structure. For profiles conforming to ICC Profile Specification ICC.1:2001-04 (ICC V2.4.0) and earlier, the 
contents of the textDescriptionType Profile Description Tag shall be converted to multiLocalizedUnicodeType 
and used in the Profile Identifier structure. 
NOTE 
One way of creating a multiLocalizedUnicodeType from a textDescriptionType is by converting the 7-bit ASCII 
part of the textDescriptionType to a 'enUS' Unicode string by mapping the 7-bit ASCII characters to 16-bit Unicode characters, 
and storing the 'enUS' Unicode string in the multiLocalizedUnicodeType. 
10.21 responseCurveSet16Type 
ICC profiles for display and output devices will produce the desired colour only while the device has a particular 
relationship between normalized device codes and physical colorant amount (the reference response). If the 
response of the device changes (the current response), the profile will no longer produce the correct result. In 
many cases it is impractical to produce a new profile for the current response, but the change can be 
compensated for by modifying the single channel device codes. 
The purpose of this tag type is to provide a mechanism to relate physical colorant amounts with the normalized 
device codes produced by lut8Type, lut16Type, lutAToBType, lutBToAType or multiProcessElementsType tags 
so that corrections can be made for variation in the device without having to produce a new profile. The 
mechanism can be used by applications to allow users with relatively inexpensive and readily available 
instrumentation to apply corrections to individual output colour channels in order to achieve consistent results. 
Two pieces of information are necessary for this compensation, the reference response and the current 
response. This tag type provides a mechanism that allows applications that create profiles to specify the 
reference response. The way in which applications determine and make use of the current response is not 
specified at this time.

The measurements are of the standard variety used in the photographic, graphic arts, and television industries 
for process control. The measurements are intended to represent colorant amounts and so different 
measurement techniques are appropriate for different device types. 
It is the job of the profile creator to provide reference response data in as many measurement units as practical 
and appropriate so that applications can select the same units that are measured by the user’s instrument. 
Since it is not possible in general to translate between measurement units, and since most instruments only 
measure in one unit, providing a wide range of measurement units is vital. The profile originator shall decide 
which measurement units are appropriate for the device. 
Here are some examples of suitable measurement units. 
 For process colours, density should be reported. 
 Red-filter density should be reported for the cyan channel. 
 Green-filter should be reported for the magenta channel. 
 Blue-filter should be reported for the yellow channel. 
 Visual should be reported for the black channel. 
 For other colorants, such as spot colours or Hi-Fi colours, it is the responsibility of the profile creator to 
select the appropriate units of measure for the system being profiled. Several different density standards 
are used around the world, so it is important that profile creators report in as many different density units 
as possible (See Table 75). Examples of suitable density measurements are: 
 Status T, 
 Status E, 
 Status I, and 
 DIN. 
Normalized device codes resulting from a lut8Type tag should first be multiplied by 257 (101h). Normalized 
device codes in the 0 to 1 range that are related to lutAToBType and lutBToAType tags should be encoded in 
a responseCurveSet16Type as 16-bit values converted to the range of 0 to 65,535 (FFFFh). Normalized device 
codes clipped to the 0 to 1 range that are related to multiProcessElementsType tags should be encoded in a 
responseCurveSet16Type as 16-bit values converted to the range of 0 to 65,535 (FFFFh). 
For those fields that have been structured in arrays of channel data, the channels are ordered as specified for 
the appropriate data colour space in Table 41. 
The byte assignment and structure shall be as given in Table 73. 
Table 73 — responseCurveSet16Type structure 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘rcs2’ (72637332h) [response curve set with 2-byte 
precision] type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of channels (n) 
uInt16Number 
10 to 11 

Count of measurement types (m) 
uInt16Number 
12 to (11  4m) 
4m 
m offsets, each relative to byte 0 of this structure, 
with one entry for each measurement type. Each 
offset shall point to the start of the response curve 
structure for the measurement type. 
uInt32Number [m] 
(12  4 m) to end 
Variable 
m response curve structures, with one structure for 
each measurement type 
See Table 74

Each response curve structure has the format shown in Table 74. 
Table 74 — Curve structure 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

Measurement unit signature 
see Table 75 
4 to (3  4 n) 
4n 
n counts of measurements in response arrays, 
one for each channel i. Each count of 
measurements, qi, shall be the count of 
response16Numbers in the response array for 
channel i 
p shall be the sum of the counts qi for all 
channels. 
The counts shall be ordered in the channel order 
specified in Table 41 for the appropriate data 
colour space. 
uInt32Number [n] 
(4  4 n) to 
(3  4 n  12 n) 
12n 
n PCSXYZ values, one for each channel. Each 
entry shall be a measurement of a patch with the 
maximum colorant value for the channel. The 
PCSXYZ values shall be relative colorimetric. 
The PCSXYZ values shall be ordered in the 
channel order specified in Table 41 for the 
appropriate data colour space. 
XYZNumber [n] 
(4  16 n) to 
(3  16 n8 p) 
8 p 
n response arrays, one for each channel (i). Each 
response array shall contain qi 
response16Numbers. Each response16Number 
shall contain a measurement for channel i. 
The response arrays shall be ordered in the 
channel order specified in Table 41 for the 
appropriate data colour space. 
response16Number [p] 
n is the number of channels as defined in Table 73. 
i indicates a channel in the range 1 to n. 
 
The response arrays shall be ordered with normalized device code elements increasing. 
The measurement unit shall be encoded as shown in Table 75. 
Table 75 — Curve measurement encodings 
Measurement 
unit 
Description 
Signature 
Hex encoding
Status A 
ISO 5-3 densitometer response. This is the accepted standard for 
reflection densitometers for measuring photographic colour prints. 
‘StaA’ 
53746141h 
Status E 
ISO 5-3 densitometer response which is the accepted standard in 
Europe for colour reflection densitometers. 
‘StaE’ 
53746145h 
Status I 
ISO 5-3 densitometer response commonly referred to as narrow band 
or interference-type response. 
‘StaI’ 
53746149h 
Status T 
ISO 5-3 wide band colour reflection densitometer response which is the 
accepted standard in the United States for colour reflection 
densitometers. 
‘StaT’ 
53746154h 
Status M 
ISO 5-3 densitometer response for measuring colour negatives. 
‘StaM’ 
5374614Dh 
DIN E 
DIN 16536-2 densitometer response, with no polarizing filter. 
‘DN  ’ 
444E2020h 
DIN E 
DIN 16536-2 densitometer response, with polarizing filter. 
‘DN P’ 
444E2050h

DIN I 
DIN 16536-2 narrow band densitometer response, with no polarizing 
filter. 
‘DNN ’ 
444E4E20h 
DIN I 
DIN 16536-2 narrow band densitometer response, with polarizing filter.
‘DNNP’ 
444E4E50h 
 
10.22 s15Fixed16ArrayType 
This type represents an array of generic 4-byte (32-bit) fixed point quantity. The number of values is determined 
from the size of the tag. 
The byte assignment and encoding shall be as given in Table 76. 
Table 76 — s15Fixed16ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘sf32’ (73663332h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of s15Fixed16Number values 
 
10.23 signatureType 
The signatureType contains a 4-byte sequence, such as those defined in Table 18. Sequences of less than four 
characters are padded at the end with spaces, 20h. Typically this type is used for registered tags that can be 
displayed on many development systems as a sequence of four characters.  
The byte assignment and encoding shall be as given in Table 77. 
Table 77 — signatureType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘sig ’ (73696720h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to 11 

4-byte signature 
 
10.24 textType 
The textType is a simple text structure that contains a 7-bit ASCII text string. The length of the string is obtained 
by subtracting 8 from the element size portion of the tag itself. This string shall be terminated with a 00h byte. 
The byte assignment and encoding shall be as given in Table 78. 
Table 78 — textType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘text’ (74657874h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
A string of (element size 8) 7-bit ASCII characters

10.25 u16Fixed16ArrayType 
This type represents an array of generic 4-byte (32-bit) quantity. The number of values is determined from the 
size of the tag. 
The byte assignment and encoding shall be as given in Table 79. 
Table 79 — u16Fixed16ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘uf32’ (75663332h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of u16Fixed16Number values 
 
10.26 uInt16ArrayType 
This type represents an array of generic 2-byte (16-bit) quantity. The number of values is determined from the 
size of the tag. 
The byte assignment and encoding shall be as given in Table 80. 
Table 80 — uInt16ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui16’ (75693136h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 16bit integers 
 
10.27 uInt32ArrayType 
This type represents an array of generic 4–byte (32-bit) quantity. The number of values is determined from the 
size of the tag. 
The byte assignment and encoding shall be as given in Table 81. 
Table 81 — uInt32ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui32’ (75693332h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 32-bit integers

10.28 uInt64ArrayType 
This type represents an array of generic 8–byte (64-bit) quantity. The number of values is determined from the 
size of the tag. 
The byte assignment and encoding shall be as given in Table 82. 
Table 82 — uInt64ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui64’ (75693634h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 64-bit integers 
 
10.29 uInt8ArrayType 
This type represents an array of generic 1–byte (8-bit) quantity. The number of values is determined from the 
size of the tag. 
The byte assignment and encoding shall be as given in Table 83. 
Table 83 — uInt8ArrayType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘ui08’ (75693038h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to end 
Variable 
An array of unsigned 8-bit integers 
 
10.30 viewingConditionsType 
This type represents a set of viewing condition parameters. The byte assignment and encoding shall be as 
given in Table 84. 
Table 84 — viewingConditionsType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘view’ (76696577h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 19 

Un-normalized CIEXYZ values for illuminant (in which Y is in 
cd/m2) 
XYZNumber 
20 to 31 

Un-normalized CIEXYZ values for surround (in which Y is in 
cd/m2) 
XYZNumber 
32 to 35 

Illuminant type 
As described in 
measurementType 
 
The viewing condition described in this tag is the actual viewing condition assumed for the media for which the 
profile is defined, specified in un-normalized CIEXYZ values. Note that the luminanceTag shall be the same as 
the Y value given in this tag.