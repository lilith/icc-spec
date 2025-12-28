# 0.6  Basic number types 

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