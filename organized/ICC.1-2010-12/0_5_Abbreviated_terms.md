# 0.5  Abbreviated terms 

3.1.27 
rendering intent 
style of mapping colour values from one image description to another 
NOTE 
See Clause 6 and Annexes A and D for a description of the four rendering intents (ICC-absolute colorimetric, 
relative colorimetric, perceptual and saturation) used in ICC profiles 
3.1.28 
scene 
spectral radiances of a view of the natural world as measured from a specified vantage point in space and at a 
specified time 
NOTE 
A scene can correspond to an actual view of the natural world or to a computer-generated virtual scene 
simulating such a view. 
[ISO 22028-1] 
3.1.29 
spot colour 
single colorant, identified by name, whose printing tone-values are specified independently from the colour 
values specified in a colour coordinate system 
3.1.30 
signature 
alphanumerical 4-byte value, registered with the ICC 
NOTE 
Shorter values are padded at the end with 20h bytes. 
3.1.31 
viewing flare 
veiling glare that is observed in a viewing environment but not accounted for in radiometric measurements 
made using a prescribed measurement geometry 
[ISO 22028-1] 
NOTE 
The viewing flare is expressed as a percentage of the luminance of adapted white. 
3.1.32 
veiling glare 
light, reflected from an imaging medium, that has not been modulated by the means used to produce the 
image 
[ISO 22028-1] 
3.2 Abbreviated terms 
ANSI 
American National Standards Institute 
CIE 
Commission Internationale de l’eclairage 
(International Commission on Illumination) 
CLUT 
Colour lookup table (multi-dimensional) 
CMM 
Colour management module 
CMY 
Cyan, magenta, yellow 
CMYK 
Cyan, magenta, yellow, key (black)

CRD 
Colour rendering dictionary 
CRT 
Cathode-ray tube 
EPS 
Encapsulated PostScript 
ICC 
International Color Consortium 
IEC 
International Electrotechnical Commission 
ISO 
International Organization for Standardization 
LCD 
Liquid crystal display 
LUT 
Lookup table 
PCS 
Profile connection space 
RGB 
Red, green, blue 
TIFF 
Tagged Image File Format 
TRC 
Tone reproduction curve 

Basic number types 
4.1 General 
The basic numeric types used in this 
 are defined in 4.2 to 4.15. 
ICC specification
NOTE 
As defined in 7.1, all profile data is encoded as big-endian. 
4.2 dateTimeNumber 
A dateTimeNumber is a 12-byte value representation of the time and date, where the byte usage is assigned 
as specified in Table 1. The actual values are encoded as 16-bit unsigned integers (uInt16Number, see 4.10). 
Table 1 — dateTimeNumber 
Byte 
position 
Field 
length 
bytes 
Content 
Encoded as 
0 to 1 

Number of the year (actual year, e.g. 1994) 
uInt16Number 
2 to 3 

Number of the month (1 to 12) 
uInt16Number 
4 to 5 

Number of the day of the month (1 to 31) 
uInt16Number 
6 to 7 

Number of hours (0 to 23) 
uInt16Number 
8 to 9 

Number of minutes (0 to 59) 
uInt16Number 
10 to 11 

Number of seconds (0 to 59) 
uInt16Number 
 
All the dateTimeNumber values in a profile shall be in Coordinated Universal Time (UTC, also known as GMT 
or ZULU Time). Profile writers are required to convert local time to UTC when setting these values. Programs 
that display these values may show the dateTimeNumber as UTC, show the equivalent local time (at current 
locale), or display both UTC and local versions of the dateTimeNumber.