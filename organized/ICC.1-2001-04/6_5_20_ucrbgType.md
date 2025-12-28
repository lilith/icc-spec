# 6.5.20 ucrbgType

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

File Format for Color Profiles
© 2001 ICC
– 62 –
Spec ICC.1:2001-04
6.5.21  uInt16ArrayType
This type represents an array of generic 2-byte/16-bit quantity. The number of values is determined from
the size of the tag.
6.5.22  uInt32ArrayType
This type represents an array of generic 4-byte/32-bit quantity. The number of values is determined from
the size of the tag.
6.5.23  uInt64ArrayType
This type represents an array of generic 8-byte/64-bit quantity. The number of values is determined from
the size of the tag.
Table 73 — uInt16ArrayType encoding
Byte 
Offset
Content
0..3
‘ui16’ (75693136h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 16-bit integers
Table 74 — uInt32ArrayType encoding
Byte 
Offset
Content
0..3
‘ui32’ (75693332h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 32-bit integers
Table 75 — uInt64ArrayType encoding
Byte 
Offset
Content
0..3
‘ui64’ (75693634h) type signature
4..7
reserved, must be set to 0
8..end
an array of unsigned 64-bit integers