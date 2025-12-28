# 5.3.2 response16Number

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

File Format for Color Profiles
© 2001 ICC
– 8 –
Spec ICC.1:2001-04
5.3.3  s15Fixed16Number
This type represents a fixed signed 4-byte/32-bit quantity which has 16 fractional bits. An example of this
encoding is:
5.3.4  u16Fixed16Number
This type represents a fixed unsigned 4-byte/32-bit quantity which has 16 fractional bits. An example of
this encoding is:
5.3.5  u8Fixed8Number
This type represents a fixed unsigned 2-byte/16-bit quantity which has 8 fractional bits. An example of this
encoding is:
5.3.6  uInt16Number
This type represents a generic unsigned 2-byte/16-bit quantity.
5.3.7  uInt32Number
This type represents a generic unsigned 4-byte/32-bit quantity.
5.3.8  uInt64Number
This type represents a generic unsigned 8-byte/64-bit quantity.
5.3.9  uInt8Number
This type represents a generic unsigned 1-byte/8-bit quantity.
Table 3 — s15Fixed16Number
-32768.0
80000000h

00000000h
1.0
00010000h 
32767 + (65535/65536)
7FFFFFFFh
Table 4 — u16Fixed16Number

00000000h
1.0
00010000h 
65535 + (65535/65536)
FFFFFFFFh
Table 5 — u8Fixed8Number

0000h
1.0
0100h
255 + (255/256)
FFFFh