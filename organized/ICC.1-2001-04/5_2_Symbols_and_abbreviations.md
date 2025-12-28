# 5.2 Symbols and abbreviations

File Format for Color Profiles
© 2001 ICC
– 6 –
Spec ICC.1:2001-04
4.7
NULL
The character coded in position 0/0 of ISO/IEC 646.
4.8
profile connection space (PCS)
An abstract color space used to connect the source and destination profiles.  See A.1 for a full
description.
4.9
rendering intent
A particular gamut mapping style or method of converting colors in one gamut to colors in another gamut.
See Annex A for a more complete description of the rendering intents used in ICC profiles. 
5  Notation, symbols and abbreviations
5.1  Notations
All numeric values in this specification are expressed in decimal, unless otherwise indicated.  A letter “h” is
suffixed to denote a hexadecimal value.  
Literal strings are denoted in this specification by enclosing them in double quotation marks. 
5.2  Symbols and abbreviations
The following symbols and abbreviations are used within this specification with the meanings indicated:
ANSI
American National Standards Institute
BG
Black Generation
CIE
Commission Internationale de l’Éclairage
(International Commission on Illumination)
CLUT
Color Lookup Table (multidimensional)
CMM
Color Management Module
CMS
Color Management System
CMY
Cyan, Magenta, Yellow
CMYK
Cyan, Magenta, Yellow, Key (black)
CRD
Color Rendering Dictionary
CRT
Cathode-Ray Tube
EPS
Encapsulated PostScript
ICC
International Color Consortium
IEC
International Electrotechnical Commission
ISO
International Organization for Standardization
LCD
Liquid Crystal Display
LUT
Lookup Table
PCS
Profile Connection Space

File Format for Color Profiles
© 2001 ICC
– 7 –
Spec ICC.1:2001-04
PPD
PostScript Printer Description
RGB
Red, Green, Blue
TIFF
Tagged Image File Format
TRC
Tone Reproduction Curve
UCR
Under Color Removal
5.3  Basic numeric types
5.3.1  dateTimeNumber
A 12-byte value representation of the time and date. The actual values are encoded as 16-bit unsigned
integers.
5.3.2  response16Number
This type is used to associate a normalized device  code with a measurement value.
Table 1 — dateTimeNumber
Byte
Offset
Content
Encoded as...
0..1
number of the year (actual year, e.g. 1994)
uInt16Number
2..3
number of the month (1-12)
uInt16Number
4..5
number of the day of the month (1-31)
uInt16Number
6..7
number of hours (0-23)
uInt16Number
8..9
number of minutes (0-59)
uInt16Number
10..11
number of seconds (0-59)
uInt16Number
Table 2 — response16Number
Byte
Offset
Content
Encoded as...
0..1
16-bit number encoding the interval [DeviceMin to 
DeviceMax] with DeviceMin encoded as 0000h 
and DeviceMax encoded as FFFFh
uInt16Number
2..3
reserved, must be zero
4..7
measurement value
s15Fixed16Number