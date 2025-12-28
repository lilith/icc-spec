# 5.3.3 s15Fixed16Number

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