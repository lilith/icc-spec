# 6.5.14 s15Fixed16ArrayType

File Format for Color Profiles
© 2001 ICC
– 57 –
Spec ICC.1:2001-04
6.5.14  s15Fixed16ArrayType
This type represents an array of generic 4-byte/32-bit fixed point quantity. The number of values is deter-
mined from the size of the tag.
6.5.15  screeningType
The screeningType describes various screening parameters including screen frequency, screening angle,
and spot shape.
Screening flag encoding is such that:
Table 63 — s16Fixed16ArrayType encoding
Byte 
Offset
Content
0..3
‘sf32’ (73663332h) type signature
4..7
reserved, must be set to 0
8..end
an array of s15Fixed16Number values
Table 64 — screeningType structure
Byte 
Offset
Content
Encoded as...
0..3
‘scrn’ (7363726Eh) type signature
4..7
reserved, must be set to 0
8..11
screening flag
see below
12..15
number of channels
16..19
channel #1 frequency
s15Fixed16Number
20..23
channel #1 screen angle (degrees)
s15Fixed16Number
24..27
channel #1 spot shape
see below
28..end
frequency, screen angle, and spot shape for addi-
tional channels
Table 65 — Screening flag encodings
Attribute
Bit Position
Use Printer Default Screens (true is 1)

Frequency units in Lines/Inch (value 1) or Lines/cm 
(value 0)