# 5.2.9 XYZNumber: This type represents a set of three fixed signed 4 byte/32 bit

quantities used to encode CIEXYZ tristimulus values where byte usage is
assigned as follows:
For relative tristimulus values, the XYZNumbers are scaled such that a
perfect reflecting diffuser has a Y value of 1.0 and NOT 100.0. Tristimulus
values must be non-negative.

00000000h
1.0
00010000h
65535 + (65535/65536)
FFFFFFFFh
TABLE 3.

0000h
1.0
0100h
255 + (255/256)
FFFFh
TABLE 4.
 Byte Offset
Content
Encoding
0-3
CIE X
s15Fixed16Number
4-7
CIE Y
s15Fixed16Number
8-11
CIE Z
s15Fixed16Number
TABLE 5.

Clause 5 : Notation, symbols and abbreviationsNovember 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2