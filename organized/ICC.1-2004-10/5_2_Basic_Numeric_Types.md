# 5.2 Basic Numeric Types

5.2.1 dateTimeNumber: This dateTimeNumber is a 12 byte value
representation of the time and date. The actual values are encoded as 16
bit unsigned integers.
5.2.2 s15Fixed16Number (s15.16): This type represents a fixed signed 4 byte/32
bit quantity which has 16 fractional bits. An example of this encoding is:
Byte Offset
Field name
0-1
number of the year (actual year, i.e. 1994)
2-3
number of the month (1-12)
4-5
number of the day of the month (1-31)
6-7
number of hours (0-23)
8-9
number of minutes (0-59)
10-11
number of seconds (0-59)
TABLE 1.
-32768.0
80000000h

00000000h
1.0
00010000h
32767 + (65535/65536)
7FFFFFFFh
TABLE 2.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 5 : Notation, symbols and abbreviations
5.2.3 u16Fixed16Number : This type represents a fixed unsigned 4 byte/32 bit
quantity which has 16 fractional bits. An example of this encoding is:
5.2.4 u8Fixed8Number: This type represents a fixed unsigned 2 byte/16 bit
quantity which has 8 fractional bits. An example of this encoding is:
5.2.5 uInt16Number: This type represents a generic unsigned 2 byte/16 bit
quantity.
5.2.6 uInt32Number: This type represents a generic unsigned 4 byte/32 bit
quantity.
5.2.7 uInt64Number: This type represents a generic unsigned 8 byte/64 bit
quantity.
5.2.8 uInt8Number: This type represents a generic unsigned 1 byte/8 bit
quantity.