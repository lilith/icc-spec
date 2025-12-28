# 6.5.17 textDescriptionType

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

File Format for Color Profiles
© 2001 ICC
– 59 –
Spec ICC.1:2001-04
Unicode: The count is the number of characters including a Unicode null where a character is always two
bytes.
ScriptCode: The count is the length of the string in bytes including the terminating null.
If both Unicode and ScriptCode structures cannot be localized then the following guidelines should be
used:
If Unicode is not native on the platform, then the Unicode language code and Unicode count should be
filled in as 0, with no data placed in the Unicode localizable profile description area.
If Scriptcode is not native on the platform, then the ScriptCode code and ScriptCode count should be filled
in as 0. The 67-byte localizable Macintosh profile description should be filled with 0’s.  
Table 68 — textDescriptionType encoding
Byte
Offset
Content
Encoded as...
0..3
‘desc’ (64657363h) type signature
4..7
reserved, must be set to 0
8..11
ASCII invariant description count, including terminating 
null (description length)
uInt32Number
12..n-1
ASCII invariant description 
7-bit ASCII
n..n+3
Unicode language code
uInt32Number
n+4..n+7
Unicode localizable description count (description 
length)
uInt32Number
n+8..m-1
Unicode localizable description 
m..m+1
ScriptCode code
uInt16Number
m+2
Localizable Macintosh description count (description 
length)
uInt8Number
m+3..m+69
Localizable Macintosh description

File Format for Color Profiles
© 2001 ICC
– 60 –
Spec ICC.1:2001-04
  An example of a textDescriptionType which has neither Unicode nor ScriptCode is:  
Note: It has been found that textDescriptionType can contain misaligned data (see 4.1 for the definition of
“aligned”).  Because the Unicode language code and Unicode count immediately follow the ASCII descrip-
tion, their alignment is not correct when the ASCII count is not a multiple of four.  The ScriptCode code is
misaligned when the ASCII count is odd.  Profile reading and writing software must be written carefully in
order to handle these alignment problems.
6.5.18  textType
The textType is a simple text structure that contains a 7-bit ASCII text string. The length of the string is
obtained by subtracting 8 from the element size portion of the tag itself. This string must be terminated with
a 00h byte.
Table 69 — textDescriptionType encoding example
Byte Offset
Content
0..3
‘desc’ (64657363h)
4..7
uInt32Number = 0 (reserved)
8..11
uInt32Number = 15 (ASCII count)
12..26
ASCII string “An ICC Profile” with a NULL byte at the end
27..30
uInt32Number = 0 (Unicode code)
31..34
uInt32Number = 0 (Unicode count)
35..36
uInt16Number = 0 (ScriptCode code)

uInt8Number = 0 (ScriptCode count)
38..104
uInt8Number[67] filled with 0’s
Table 70 — textType encoding
Byte 
Offset
Content
0..3
‘text’ (74657874h) type signature
4..7
reserved, must be set to 0
8..end
a string of (element size - 8) 7-bit ASCII characters