# 5.3 Basic numeric types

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