# 6.5.18 textType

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

File Format for Color Profiles
© 2001 ICC
– 61 –
Spec ICC.1:2001-04
6.5.19  u16Fixed16ArrayType
This type represents an array of generic 4-byte/32-bit quantity. The number of values is determined from
the size of the tag.
6.5.20  ucrbgType
This type contains curves representing the under color removal and black generation and a text string
which is a general description of the method used for the UCR and BG.
Note: It has been found that ucrbgType can contain misaligned data (see 4.1 for the definition of
“aligned”).  Because the BG count immediately follows the UCR curve values, its alignment is not correct
when the UCR count is odd.  Profile reading and writing software must be written carefully in order to han-
dle this alignment problem.
Table 71 — u16Fixed16ArrayType encoding
Byte 
Offset
Content
0..3
‘uf32’ (75663332h) type signature
4..7
reserved, must be set to 0
8..end
an array of u16Fixed16Number values
Table 72 — ucrbgType structure
Byte
Offset
Content
Encoded as...
0..3
‘bfd ’ (62666420h) type signature
4..7
reserved, must be set to 0
8..11
count value specifying number of entries in the UCR 
curve
uInt32Number
12..m
actual UCR curve values starting with the zeroth entry 
and ending with the entry 
count-1.  If the count is 1, the value is a 
percent.
uInt16Number[]
m+1..m+4
count value specifying number of entries in the BG 
curve
uInt32Number
m+5..n
actual BG curve values starting with the zeroth entry 
and ending with the entry 
count-1.  If the count is 1, the value is a 
percent.
uInt16Number[]
n+1..p
a string of ASCII characters, with a null 
terminator.
7-bit ASCII