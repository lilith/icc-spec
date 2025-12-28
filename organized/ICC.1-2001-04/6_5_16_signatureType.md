# 6.5.16 signatureType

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