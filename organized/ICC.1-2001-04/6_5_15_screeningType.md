# 6.5.15 screeningType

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

File Format for Color Profiles
© 2001 ICC
– 58 –
Spec ICC.1:2001-04
Spot function encoding is such that:
6.5.16  signatureType
The signatureType contains a four-byte sequence used for signatures. Typically this type is used for tags
that need to be registered and can be displayed on many development systems as a sequence of four
characters. Sequences of less than four characters are padded at the end with spaces, 20h.
6.5.17  textDescriptionType
The textDescriptionType is a complex structure that contains three types of text description structures:
7-bit ASCII, Unicode and ScriptCode.  Since no single standard method for specifying localizable character
sets exists across the major platform vendors, including all three provides access for the major operating
systems.  The 7-bit ASCII description is to be an invariant, nonlocalizable name for consistent reference.
It is preferred that both the Unicode and ScriptCode structures be properly localized.
Some applications look for special strings of text in the descriptions.  These strings are delimited by << and
>> tokens, and need to remain constant.  Therefore, avoid translating or otherwise modifying text of the
form "<<text>>" when localizing a profile.
The localized Macintosh profile description contains 67 bytes of data, of which at most count bytes contain
a ScriptCode string, including a null terminator. The count cannot be greater than 67.
The count field for each types are defined as follows:
ASCII: The count is the length of the string in bytes including the null terminator.
Table 66 — Screening spot encodings
Spot Function Value
Encoded Value
unknown

printer default

round

diamond

ellipse

line

square

cross

Table 67 — signatureType encoding
Byte 
Offset
Content
0..3
‘sig ’ (73696720h) type signature
4..7
reserved, must be set to 0
8..11
four-byte signature