# 10.1 General

All tags, including private tags, have as their first four bytes a tag type signature to identify to profile readers 
what kind of data is contained within a tag. This encourages tag type reuse and allows profile parsers to reuse 
code when tags use common tag types. The second four bytes (4 to 7) are reserved for future expansion and 
shall be set to 0 in this version of the specification. The tag signature for all private tags and any tag type 
signature not defined in this clause shall be registered with the International Color Consortium (see Clause 5) 
in order to prevent signature collisions.

One or more tag types are associated with each tag defined in 9.2. The tag type definitions in 10.2 to 10.29 
specify the data structure that shall be used in creating the contents of the tag data element for each tag.  
All tag data elements, including those of private tags, shall have a tag type signature in bytes 0 to 3.  
NOTE 
An effort was made to make sure one-byte, 2-byte and 4-byte data lies on 1-byte, 2-byte and 4-byte boundaries 
respectively. This required occasionally including extra spaces indicated with “reserved for padding” in some tag type 
definitions. 
Where not otherwise specified, value 0 is defined to be of “unknown value” for all enumerated data structures. 
Where not specified otherwise, the least-significant 16 bits of all 32-bit flags in the type descriptions below are 
reserved for use by the International Color Consortium. 
When 7-bit ASCII text representation is specified in types below, each individual character is encoded in 8 bits 
with the most-significant bit set to zero. The details are presented in 10.22. 
In many of the tables shown in this clause, the following syntax is used in the encoding column for the various 
numeric types listed in Clause 4, i.e. numerictype[X] where X represents the number of values in that position. 
Where [...] is used, the number of values depends on the number of channels in the tag type or number of 
entries in a table. 
10.2 chromaticityType 
The chromaticity tag type provides basic chromaticity data and type of phosphors or colorants of a monitor to 
applications and utilities. The byte assignment shall be as given in Table 30. The CIE xy values shall be as 
measured, and shall not be chromatically adapted to the PCS adopted white. 
Table 30 — chromaticityType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

’chrm’ (6368726Dh) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of device channels (n) 
uInt16Number 
10 to 11 

Encoded value of phosphor or colorant type 
see Table 31 
12 to 19 

CIE xy coordinate values of channel 1 
u16Fixed16Number[2] 
20 to end 
8(n1) 
CIE xy coordinate values of other channels (if needed) 
u16Fixed16Number [...] 
 
Each colour component shall be assigned to a device channel. Table 38 “lut16Type channel encodings” shows 
these assignments. 
The encoding for byte positions 10 and 11 is shown in Table 31. If the value is 0001h to 0004h, the number of 
channels shall be three and the phosphor chromaticities in byte positions 12 to 35 shall match those listed in 
the appropriate row of Table 31. 
Table 31 — Colorant and phosphor encoding 
Phosphor or colorant 
type as defined in: 
Encoded 
value 
Channel 1 
(x, y) 
Channel 2 
(x, y) 
Channel 3 
(x, y) 
Unknown 
0000h 
Any 
Any 
Any 
ITU-R BT.709-2 
0001h 
(0,640,  0,330) 
(0,300,  0,600) 
(0,150,  0,060) 
SMPTE RP145 
0002h 
(0,630,  0,340) 
(0,310,  0,595) 
(0,155,  0,070)

EBU Tech. 3213-E 
0003h 
(0,640  0,330) 
(0,290,  0,600) 
(0,150,  0,060) 
P22 
0004h 
(0,625,  0,340) 
(0,280,  0,605) 
(0,155,  0,070) 
P3 
0005h 
(0,680, 0,320) 
(0,265, 0.690) 
(0,150, 0,060) 
ITU-R BT.2020 
0006h 
(0,780, 0,292) 
(0,170, 0,797) 
(0,131, 0.046) 
 
When the encoded value in byte position 10 and 11 is 0000h, the actual set of chromaticity values shall be 
described. 
10.3 cicpType 
The cicpType specifies Coding-independent code points for video signal type identification. The byte 
assignment and encoding shall be as given in Table 32. 
Table 32 — cicpType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

’cicp’ (636696370h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 

ColourPrimaries 
uInt8Number 

TransferCharacteristics 
uInt8Number 

MatrixCoefficients 
uInt8Number 

VideoFullRangeFlag 
uInt8Number 
 
 
The fields ColourPrimaries, TransferCharacteristics, MatrixCoefficients, and VideoFullRangeFlag shall be 
encoded as specified in Recommendation ITU-T H.273. Recommendation ITU-T H.273 (ISO/IEC 23091-2) 
provides detailed descriptions of the code values and their interpretation. 
Widely used code point combinations are specified in Supplement 19 to ITU-T H-series Recommendations 
(10/2019) - Usage of video signal type code points. 
When the data colour space in the profile header is RGB or XYZ, MatrixCoefficients shall be 0 (zero). 
When the data colour space in the profile header is YCbCr, MatrixCoefficients shall be non-zero. 
NOTE When the data colour space in the profile header is YCbCr, a MatrixCoefficients value representing a color difference 
encoding can be used. 
EXAMPLES: 
Examples for RGB colour encodings. 
When the data colour space in the profile header is RGB, VideoFullRangeFlag is often 1. 
Codes 
Interpretation 
1-1-0-0 
RGB narrow range representation specified in Recommendation ITU-R BT.709-6, Item 3.4 
1-13-0-1 
RGB full range colour encoding specified in IEC 61966-2-1 sRGB 
9-14-0-0 
R’G’B’ narrow range representation specified in Recommendation ITU-R BT.2020-2, Table 5 
9-16-0-0 
PQ R’G’B’ narrow range representation specified in Recommendation ITU-R BT.2100-2, Table 9 
9-16-0-1 
PQ R’G’B’ full range representation specified in Recommendation ITU-R BT.2100-2, Table 9 
9-18-0-0 
HLG R’G’B’ narrow range representation specified in Recommendation ITU-R BT.2100-2 
9-18-0-1 
HLG R’G’B’ full range representation specified in Recommendation ITU-R BT.2100-2

Examples for narrow-range YCbCr or ICtCp colour encodings. 
When the data colour space in the profile header is YCbCr, VideoFullRangeFlag is usually 0 (zero). 
Codes 
Interpretation 
1-1-1-0 
YCbCr representation specified in Recommendation ITU-R BT.709-6, Item 3.4 
9-14-9-0 
Y’Cb’Cr’ narrow range representation specified in Recommendation ITU-R BT.2020-2, Table 5 
9-16-9-0 
PQ Y’Cb’Cr’ narrow range representation specified in Recommendation ITU-R BT.2100-2, Table 9 
9-16-14-0 
PQ ICtCp narrow range representation specified in Recommendation ITU-R BT.2100-2, Table 9 
9-18-9-0 
HLG Y’Cb’Cr’ narrow range representation specified in Recommendation ITU-R BT.2100-2 
9-18-14-0 
HLG ICtCp narrow range representation specified in Recommendation ITU-R BT.2100-2 
 
10.4 colorantOrderType 
This is an optional tag which specifies the laydown order in which colorants will be printed on an n-colorant 
device. The laydown order may be the same as the channel generation order listed in the colorantTableTag or 
the channel order of a colour encoding type such as CMYK, in which case this tag is not needed. When this is 
not the case (for example, ink-towers sometimes use the order KCMY), this tag may be used to specify the 
laydown order of the colorants. The byte assignments shall be as given in Table 33. 
Table 33 — colorantOrderType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘clro’ (636c726fh) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Count of colorants (n) 
uInt32Number 

Number of the colorant to be printed first. 
uInt8Number 
13 to 
(11n) 
n1 
The remaining n1 colorants are described in a manner consistent 
with the first colorant 
uInt8Number 
 
The size of the array is the same as the number of colorants. The first position in the array contains the number 
of the first colorant to be laid down, the second position contains the number of the second colorant to be laid 
down, and so on, until all colorants are listed. 
The “count of colorants” shall be in agreement with the data colour space signature of 7.2.6. 
10.5 colorantTableType 
The purpose of this tag is to identify the colorants used in the profile by a unique name and set of PCSXYZ or 
PCSLAB values to give the colorant an unambiguous value. The first colorant listed is the colorant of the first 
device channel of a LUT tag. The second colorant listed is the colorant of the second device channel of a LUT 
tag, and so on. The byte assignment shall be as given in Table 34. 
Table 34 — colorantTableType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘clrt’ (636c7274h) type signature

4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Count of colorants (n) 
uInt32Number 
12 to 43 

First colorant name (32-byte field, null terminated, unused 
bytes shall be set to zero) 
7-bit ASCII 
44 to 49 

PCS values of the first colorant in the colour space of the 
profile as described in 7.2.7 (the PCS Signature in the 
header). PCS values shall be relative colorimetric 
uInt16Number [3] 
50 to 
49+38(n1) 
38(n1) 
The remaining colorants, if n  1, described using the format 
of bytes 12 to 49 of the first colorant 
(7-bit ASCII followed by 
uInt16Number [3]) [...] 
 
The PCS values are provided only for convenience and, for many profile classes, should be populated by 
processing the individual colorants through the AToB1Tag of the profile if this tag exists. An individual colorant 
has the maximum device value in the channel corresponding to that colorant and the minimum device value in 
all other channels. 
EXAMPLE 
Using a 3CLR profile, the colorant values for the first channel would be (1, 0, 0) where 1 is the maximum 
device value and 0 is the minimum device value. This would be achieved by dividing all the encoded values by the maximum 
value for that channel (e.g. dividing the 8-bit values 255, 0, 0 by 255). Processing this colour through the AToB1Tag would 
produce the PCS values listed in bytes 44 to 49.  
When this tag is used, the “count of colorants” shall be in agreement with the data colour space signature of 
7.2.6. 
NOTE 
The PCSXYZ or PCSLAB values can also be used to derive the visual density of the colorant, which trapping 
algorithms can then use to determine overlay values. 
10.6 curveType 
The curveType contains a 4-byte count value and a one-dimensional table of 2-byte values. The byte 
assignment shall be as given in Table 35. 
Table 35 — curveType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘curv’ (63757276h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Count value specifying the number of entries (n) that follow 
uInt32Number 
12 to end 
2n* 
Actual curve values starting with the zeroth entry and ending with the 
entry n 1 
uInt16Number [...] * 
* 
If n  1, the field length is 2 bytes and the value is encoded as a u8Fixed8Number  
 
 
The curveType embodies a one-dimensional function which maps an input value in the domain of the function 
to an output value in the range of the function. The domain and range values are in the range of 0,0 to 1,0. 
 When n is equal to 0, an identity response is assumed.  
 When n is equal to 1, then the curve value shall be interpreted as a gamma value, encoded as a 
u8Fixed8Number. Gamma shall be interpreted as the exponent in the equation y  x and not as an inverse. 
 When n is greater than 1, the curve values (which embody a sampled one-dimensional function) shall be 
defined as follows:

 The first entry represents the input value 0,0, the last entry represents the input value 1,0, and intermediate 
entries are uniformly spaced using an increment of 1,0/(n1). These entries are encoded as uInt16Numbers 
(i.e. the values represented by the entries, which are in the range 0,0 to 1,0 are encoded in the range 0 to 
65 535). Function values between the entries shall be obtained through linear interpolation. 
10.7 dataType 
The dataType is a simple data structure that contains either 7-bit ASCII or binary data, i.e. textType data or 
transparent 8-bit bytes. The length of the string is obtained by subtracting 12 from the tag data element size 
portion of the tag itself as defined in 7.3.5. If this type is used for ASCII data, it shall be terminated with a 
00h byte. The byte assignment shall be as given in Table 36. 
Table 36 — dataType encoding 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘data’ (64617461h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to 11 

Data flag, 00000000h represents ASCII data, 00000001h represents binary data, other values 
are reserved for future use 
12 to end 
(tag data 
element size) 
 12 
A string of [(tag data element size)  12] ASCII characters or  
[(tag data element size)  12] bytes  
 
10.8 dateTimeType 
This dateTimeType is a 12-byte value representation of the time and date. The actual values are encoded as a 
dateTimeNumber described in 4.2. The byte assignment shall be as given in Table 37. 
Table 37 — dateTimeType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘dtim’ (6474696Dh) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 19 

Date and time 
dateTimeNumber 
 
10.9 dictType 
The dictType structure contains a dictionary array of name-value pairs with each name being uniquely 
associated with a single value. Each name and value can optionally be associated with localized text strings for 
display purposes.   
The byte assignment and encoding shall be as given in Table 38 and Table 39.   
Table 38 — dictType encoding   
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘dict’ (27646963h) type signature  
27646963h  
4 to 7 

Reserved, shall be set to 0

8 to 11 

Number of name-value records (m)  
uInt32Number  
12 to 15 

The length of each name-value record, in bytes. (n) The 
value shall be 16, 24, or 32.  
uInt32Number  
16 to 
15+n 
n 
The first name-value record  
Name-Value record 
structure  
16+n to 
15+m*n  
n*(m – 1)  
Additional name-value records as needed  
Name-Value record 
structure [ m-1]  
16+m*n 
to end 
Variable 
Storage area of strings of Unicode characters and mluc 
tags 
 
 
Table 39 —  Name-Value record structure  
Byte 
position  
Field length 
(bytes)  
Content  
Encoded as  
0 to 3  

name string offset: the offset from the start of the tag to the 
start of the name string, in bytes 
uInt32Number 
4 to 7  

name string size: the number of bytes used by name string 
uInt32Number 
8 to 11  

value string offset: the offset from the start of the tag to the 
start of the value string, in bytes 
uInt32Number 
12 to 15  

value string size: the number of bytes used by value string  
uInt32Number  
16 to 19  

display name element offset: the offset from the start of the 
tag to the start of the display name element, in bytes  
uInt32Number  
20 to 23  

display name element size: the number in bytes used by the 
display name element  
uInt32Number  
24 to 27  

display value element offset: the offset from the start of the 
tag to the start of the display value element, in bytes  
uInt32Number  
28 to 31  

display value element size: the number of bytes used by the 
display value element  
uInt32Number  
 
The value in the length of each name-value record field shall determine how many entries shall be present in 
each name-value record.   
- When the length value is 16, each name-value record shall be 16 bytes long and only the length and offset 
fields for name and value items shall be present.  
- When the length value is 24, each name-value record shall be 24 bytes long and only the length and offset 
fields for name, value and display name items shall be present.  
- When the length value is 32, each name-value record shall be 32 bytes long and the length and offset fields 
for name, value, display name and display value items shall be present.  
In the general use of dictType, there may be no localized values, so 16 would be appropriate. In other use cases, 
localized display values are needed, and 32 would be used. When using localization for value fields and not 
localizing names, use 32 bit name-value records with the display name element offsets set to zero.  
A name string shall be present for each name-value record and name string size shall be greater than zero. 
Other data items referenced by the name-value record are optional according to dictType, although particular 
dictType tag definitions may impose restrictions.  
Both the name string and value string shall be Unicode strings, encoded as UTF-16BE, and shall not be NULL 
terminated.  For the specification of Unicode, see The Unicode Standard published by The Unicode Consortium 
or visit their website at http://www.unicode.org. UTF-16BE is defined as 16-bit Unicode characters in big-endian 
encoding.

Name strings shall contain at least one Unicode character, and the string contents of each name string shall be 
unique within a dictType tag.  In general, a zero-length string (NUL) is valid for value strings, and shall be 
indicated by a non-zero value string offset and a value string size equal to zero.   
NOTE: Value string = NUL may be restricted in particular dictType tags.  
A value string offset, display name element offset or display value element offset of zero shall indicate that the 
corresponding data item is not present and is undefined. When an offset is zero, the meaning of the 
corresponding size field is undefined, and that size field should be zero.  
When a localized display name element or display value element is undefined (offset equal zero), no translation 
is provided for the corresponding name string or value string, and the name string or value string may be 
displayed. This is equivalent to the behavior for all name strings and value strings when record size is 16.    
Alternatively, a defined display name element offset (nonzero) with a display name element size equal to zero 
indicates that the name string is not intended for display. Similarly a defined display value element offset 
(nonzero) with a display value element size equal to zero indicates that the value string, if provided, is not 
intended for display. A localized display value may be provided without a localized display name.   
NOTE: It is permitted to share data between the name-value records of a dictType tag. For example, the offsets for the value 
strings can be identical, as well as the offsets for display value elements can be identical.  
Unless otherwise stated, numbers shall be encoded in the value string as follows:  
A number shall be encoded as zero or more blanks and/or tabs, an optional '+' or '-' sign, a string of decimal 
digits that may contain one decimal point '.', and an optional exponent part. The exponent part shall consist of 
'e' or 'E', an optional '+' or '-' sign, and one or two decimal digits. The exponent shall indicate a power of 10.  
Multiple numbers stored in a single value string shall be separated by one comma ',' between adjacent numbers.  
The optional display name element shall be encoded as a multiLocalizedUnicodeType tag.  
The optional display value element shall be encoded as a multiLocalizedUnicodeType tag.  
The name strings, value strings, display name elements, and display value elements shall be stored in the 
storage area after the last name-value record. Thus, the offsets to stored data items shall be in the range 20+m*n 
to the end of the tag. These data items may be stored in any order in this area.  
All offsets shall be integer multiples of 4, as each data item shall start on a 4-byte boundary. To achieve this, 
each data item shall be followed with zero to three 00h pad bytes as needed.  
NOTE: The definition of a tag using this tag type may impose restrictions, including permitted and required names and 
values. 
10.10 lut16Type 
This structure represents a colour transform using tables with 16-bit precision. This type contains four 
processing elements: a 3  3 matrix (which shall be the identity matrix unless the input colour space is PCSXYZ), 
a set of one-dimensional input tables, a multi-dimensional lookup table, and a set of one-dimensional output 
tables. Data is processed using these elements via the following sequence: 
(matrix)  (1D input tables)  (multi-dimensional lookup table, CLUT)  (1D output tables). 
The byte assignment shall be as given in Table 40. 
Table 40 — lut16Type encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as

0 to 3 

‘mft2’ (6D667432h) [multi-function table with 
2-byte precision] type signature 
 
4 to 7 

reserved, shall be set to 0 
 

Number of Input Channels (i) 
uInt8Number 

Number of Output Channels (o) 
uInt8Number 

Number of CLUT grid points (identical for each 
side) (g) 
uInt8Number 

Reserved for padding (required to be 00h) 
 
12 to 15 

Encoded e1 parameter  
s15Fixed16Number 
16 to 19 

Encoded e2 parameter 
s15Fixed16Number 
20 to 23 

Encoded e3 parameter 
s15Fixed16Number 
24 to 27 

Encoded e4 parameter 
s15Fixed16Number 
28 to 31 

Encoded e5 parameter 
s15Fixed16Number 
32 to 35 

Encoded e6 parameter 
s15Fixed16Number 
36 to 39 

Encoded e7 parameter 
s15Fixed16Number 
40 to 43 

Encoded e8 parameter 
s15Fixed16Number 
44 to 47 

Encoded e9 parameter 
s15Fixed16Number 
48 to 49 

Number of input table entries (n) 
uInt16Number 
50 to 51 

Number of output table entries (m) 
uInt16Number 
52 to 
51(2ni) 
2ni 
Input tables 
uInt16Number [...] 
52( 2ni) to 
51(2ni)  (2gio) 
2gio  
CLUT values 
uInt16Number [...] 
52(2ni)  (2gio) to 
end 
2mo 
Output tables 
uInt16Number [...] 
Explanation of symbols: 
i 
is the number of input channels 
o 
is the number of output channels 
g 
is the number of grid points 
n 
is the number of input table entries 
m is the number of output table entries 
 
The input and output tables, and CLUT, contained in a lut16Type each embodies a one- or multi-dimensional 
function which maps an input value in the “domain” of the function to an output value in the “range” of the 
function. 
The domain of each of these tables is defined to consist of all real numbers between 0,0 and 1,0, inclusive. The 
first entry is located at 0,0, the last entry at 1,0, and intermediate entries are uniformly spaced using an increment 
of 1,0/(K1). For the input and output tables, K is the number of entries in the table. For the CLUT, K is the 
number of grid points along each dimension. The range of a function used to generate the contents of a table 
is likewise defined to be all real numbers between 0,0 and 1,0, inclusive. Since the domain and range of the 
tables are 0,0 to 1,0 it is necessary to convert all device values and PCSLAB values to this numeric range. It 
shall be assumed that the maximum value in each case is set to 1,0 and the minimum value to 0,0, and all 
intermediate values are linearly scaled accordingly. 
As the entries of a table are encoded as uInt16Numbers, real values shall  be rounded to the nearest 16-bit 
integer. 
Because the entries of lut16Type LUTs represent values in the range 0,0 to 1,0, encoded as uInt16Numbers, 
these entries should be divided by 65 535,0 for the calculation of the actual output values.

See Annex A for additional guidance on this topic. 
The matrix is organized as a 3  3 array. The dimension corresponding to the matrix rows varies least rapidly 
and the dimension corresponding to the matrix columns varies most rapidly and is shown in matrix form below. 

e
e
e
e
e
e
e
e
e








 
(12) 
When using the matrix of an Output profile, and the input data is PCSXYZ, it gives: 
൥
ܺ′
ܻ′
ܼ′
൩ൌ൥
݁଴
݁ଵ
݁ଶ
݁ଷ
݁ସ
݁ହ
݁଺
݁଻
଼݁
൩൥
ܺ
ܻ
ܼ

(13) 
Each matrix entry is encoded as an s15Fixed16Number. The domain and range of the matrix is 0,0 to 1,0. 
The matrix shall be an identity matrix unless the input is in the PCSXYZ colour space. 
The input tables are arrays of 16-bit unsigned values. Each input table consists of a minimum of two and a 
maximum of 4 096 uInt16Number integers. Each input table entry is appropriately normalized to the range 0 to 
65 535. The inputTable is of size (InputChannels  inputTableEntries  2) bytes. When stored in this tag, the 
one-dimensional lookup tables are packed one after another in the order described in Table 38. 
The CLUT is organized as an i-dimensional array with a given number of grid points in each dimension, where 
i is the number of input channels (input tables) in the transform. The dimension corresponding to the first input 
channel varies least rapidly and the dimension corresponding to the last input channel varies most rapidly. Each 
grid point value contains o uInt16Number integers, where o is the number of output channels. The first sequential 
uInt16Number integer of the entry contains the function value for the first output function, the second sequential 
uInt16Number integer of the entry contains the function value for the second output function, and so on until all 
the output functions have been supplied. The CLUT size, in bytes, is equal to 2 times number of OutputChannels 
times the number of GridPoints raised to the power of the number of InputChannels. 
The output tables are arrays of 16-bit unsigned values. Each output table consists of a minimum of two and a 
maximum of 4 096 uInt16Number integers. Each output table entry is appropriately normalized to the range 0 
to 65 535. The outputTable is of size (OutputChannels  outputTableEntries  2) bytes. When stored in this tag, 
the one-dimensional lookup tables are packed one after another in the order described in Table 41. 
If the number of data points in a one-dimensional table, or in a particular dimension of the CLUT, is two, the 
data for those points shall be set so that the correct results are obtained when linear interpolation is used to 
generate intermediate values. 
Each colour component shall be assigned to an input and output channel. These assignments shall be as shown 
in Table 41. The channels are numbered according to the order in which their table occurs. 
Table 41 — lut16Type channel encodings 
Data colour space 
Channel 1 
Channel 2 
Channel 3 
Channel 4 
‘XYZ ’ 
X 
Y 
Z 
— 
‘Lab ’ 
L 
a 
b 
— 
‘Luv ’ 
L 
u 
v 
— 
‘YCbr’ 
Y 
Cb 
Cr 
— 
‘Yxy ’ 
Y 
x 
y 
— 
‘RGB ’ 
R 
G 
B 
— 
‘GRAY’ 
K 
— 
— 
— 
‘HSV ’ 
H 
S 
V 
—

‘HLS ’ 
H 
L 
S 
— 
‘CMYK’ 
C 
M 
Y 
K 
‘CMY ’ 
C 
M 
Y 
— 
‘2CLR’ 
Channel 1 
Channel 2 
— 
— 
‘3CLR’ 
Channel 1 
Channel 2 
Channel 3 
— 
‘4CLR’ 
Channel 1 
Channel 2 
Channel 3 
Channel 4 
 
NOTE 
Additional xCLR colour spaces (up to 15 channels) can be added by specifying the appropriate signature from 
Table 19, assigning the channels in numerical order and creating the tables. 
The colour space used on the PCS side of a lut16Type tag (which may be either the input or output space, or 
both in the case of an Abstract profile) is identified by the PCS field in the profile header (see 7.2.7). This field 
does not distinguish between 8-bit and 16-bit PCS encodings. For the lut16Type tag, the 'Lab ' signature is 
defined to specify a legacy 16-bit PCSLAB encoding and the 'XYZ ' signature is defined to specify the 16-bit 
PCSXYZ encoding. Note that this definition only applies to the encoding used at the PCS side of the tag. The 
definition does NOT apply when these signatures are used in the data colour space field in the profile header 
(see 7.2.6), except in the case of an Abstract profile. 
For colour values that are in the PCSLAB colour space on the PCS side of the tag, this tag uses the legacy 16-
bit PCSLAB encoding defined in Tables 42 and 43, not the 16-bit PCSLAB encoding defined in 6.3.4.2. This 
encoding is retained for backwards compatibility with profile version 2. The PCSLAB L* values have a different 
encoding than the PCSLAB a* and PCSLAB b* values. 
The legacy PCSLAB L* encoding is shown in Table 43. 
Table 42 — Legacy PCSLAB L* encoding 
Value (PCSLAB L*) 
16-bit 

0000h 
100,0 
FF00h 
100 + (25 500/65 280) 
FFFFh 
 
Although the 16-bit encoding shown in Table 42 can represent values slightly greater than 100,0, these are not 
valid PCSLAB L* values and they shall not be used. 
The legacy PCSLAB a* and PCSLAB b* encoding is shown in Table 43. 
Table 43 — Legacy PCSLAB a* or PCSLAB b* encoding 
Value (PCSLAB a* or PCSLAB b*) 
16-bit 
128,0 
0000h 

8000h 
127,0 
FF00h 
127  (255/256) 
FFFFh 
 
The 16-bit encoding can represent values slightly greater than 127,0, which are valid PCS values. 
To convert colour values from this tag's legacy 16-bit PCSLAB encoding to the 16-bit PCSLAB encoding defined 
in 6.3.4.2 (Tables 12 and 13), multiply all values with 65 535/65 280 (i.e. FFFFh/FF00h). Any colour values that 
are in the value range of legacy 16-bit PCSLAB encoding, but not in the more recent 16-bit PCSLAB encoding, 
shall be clipped on a per-component basis. To convert colour values from the 16-bit PCSLAB encoding defined 
in 6.3.4.2 to this tag's legacy 16-bit PCSLAB encoding, divide all values by (65 535/65 280).

10.11 lut8Type 
This structure represents a colour transform using tables of 8-bit precision. This type contains four processing 
elements: a 3  3 matrix (which shall be the identity matrix unless the input colour space is PCSXYZ), a set of 
one-dimensional input tables, a multi-dimensional lookup table, and a set of one-dimensional output tables. 
Data is processed using these elements via the following sequence: 
(matrix)  (1d input tables)  (multi-dimensional lookup table, CLUT)  (1d output tables) 
The byte assignment shall be as given in Table 44. 
Table 44 — lut8Type encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘mft1’ (6D667431h) (multi-function table with 
1byte precision) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 

Number of Input Channels (i) 
uInt8Number 

Number of Output Channels (o) 
uInt8Number 

Number of CLUT grid points (identical for each 
side) (g) 
uInt8Number 

Reserved for padding (required to be 00h) 
 
12 to 15 

Encoded e1 parameter  
s15Fixed16Number 
16 to 19 

Encoded e2 parameter 
s15Fixed16Number 
20 to 23 

Encoded e3 parameter 
s15Fixed16Number 
24 to 27 

Encoded e4 parameter 
s15Fixed16Number 
28 to 31 

Encoded e5 parameter 
s15Fixed16Number 
32 to 35 

Encoded e6 parameter 
s15Fixed16Number 
36 to 39 

Encoded e7 parameter 
s15Fixed16Number 
40 to 43 

Encoded e8 parameter 
s15Fixed16Number 
44 to 47 

Encoded e9 parameter 
s15Fixed16Number 
48 to 47(256i) 
256i 
Input tables 
uInt8Number [...] 
48(256i) to 
47(256i)(gio) 
gio 
CLUT values 
uInt8Number [...] 
48(256i)(gio) to 
end 
256o 
Output tables 
uInt8Number [...] 
Explanation of symbols: 
i  is the number of input channels 
o  is the number of output channels 
g  is the number of grid points 
 
The input and output tables, and CLUT, contained in a lut8Type each embodies a one-dimensional or multi-
dimensional function which maps an input value in the “domain” of the function to an output value in the “range” 
of the function. 
The domain of each of these tables is defined to consist of all real numbers between 0,0 and 1,0, inclusive. The 
first entry is located at 0,0, the last entry at 1,0, and intermediate entries are uniformly spaced using an increment

of 1,0/(m-1). For the input and output tables, m is 256. For the CLUT, m is the number of grid points along each 
dimension. The range of a function used to generate the contents of a table is likewise defined to be all real 
numbers between 0,0 and 1,0, inclusive. Since the domain and range of the tables are 0 to 1, it is necessary to 
convert all device values and PCSLAB values to this numeric range. It shall be assumed that the maximum 
value in each case is set to 1,0 and the minimum value to 0,0, and all intermediate values are linearly scaled 
accordingly. 
Because the entries of a table are encoded as uInt8Numbers, it is necessary to round each real value to the 
nearest 8-bit integer. 
Because the entries of lut8Type LUTs represent values in the range 0,0 to 1,0, encoded as uInt8Numbers, these 
entries should be divided by 255,0 for the calculation of the actual output values. 
See Annex A for additional guidance on this topic. 
The colour space used on the PCS side of a lut8Type tag (which may be either the input or output space, or 
both in the case of an Abstract profile) is identified by the PCS field in the profile header (see 7.2.7). This field 
does not distinguish between 8-bit and 16-bit PCS encodings. For the lut8Type tag, the 'Lab ' signature is 
defined to specify the 8-bit PCSLAB encoding. Note that this definition only applies to the encoding used as the 
PCS side of the tag. It does NOT apply when these signatures are used in the data colour space field in the 
profile header (see 7.2.6), except in the case of an Abstract profile. 
An 8-bit PCSXYZ encoding has not been defined, so the interpretation of a lut8Type in a profile that uses 
PCSXYZ is implementation specific. Because of the resulting ambiguity and because an 8-bit linear quantization 
of PCSXYZ results in poor quality, the lut8Type tag should not be used in profiles that employ PCSXYZ. 
The matrix is organized as a 3  3 array. The dimension corresponding to the matrix rows varies least rapidly 
and the dimension corresponding to the matrix columns varies most rapidly and is shown in matrix form below. 

e
e
e
e
e
e
e
e
e








 
(14) 
When using the matrix of an Output profile, and the input data is PCSXYZ, then: 
൥
ܺ′
ܻ′
ܼ′
൩ൌ൥
݁଴
݁ଵ
݁ଶ
݁ଷ
݁ସ
݁ହ
݁଺
݁଻
଼݁
൩൥
ܺ
ܻ
ܼ

(15) 
Each matrix entry is encoded as an s15Fixed16Number. The domain and range of the matrix is 0,0 to 1,0. 
The matrix shall be an identity matrix unless the input is in the PCSXYZ colour space. 
The input tables are arrays of uInt8Number values. Each input table consists of 256 uInt8Number integers. Each 
input table entry is appropriately normalized to the range 0 to 255. The inputTable is of size (InputChannels  
256) bytes. When stored in this tag, the one-dimensional lookup tables are packed one after another in the order 
described in Table 44. 
The CLUT is organized as an i-dimensional array with a given number of grid points in each dimension, where 
i is the number of input channels (input tables) in the transform. The dimension corresponding to the first input 
channel varies least rapidly and the dimension corresponding to the last input channel varies most rapidly. Each 
grid point value is an o-byte array, where o is the number of output channels. The first sequential byte of the 
entry contains the function value for the first output function, the second sequential byte of the entry contains 
the function value for the second output function, and so on until all the output functions have been supplied. 
Each byte in the CLUT is appropriately normalized to the range 0 to 255. The size of the CLUT, in bytes, is 
GridPointsInputChannels  OutputChannels. 
The output tables are arrays of uInt8Number values. Each output table consists of 256 uInt8Number integers. 
Each output table entry is appropriately normalized to the range 0 to 255. The outputTable is of size 
(OutputChannels  256) bytes. When stored in this tag, the one-dimensional lookup tables are packed one after 
another in the order described in Table 44.

If the number of data points in a particular dimension of the CLUT, is two, the data for those points shall be set 
so that the correct results are obtained when linear interpolation is used to generate intermediate values. 
Each colour component shall be assigned to an input and output channel. These assignments shall be as shown 
in Table 41. The channels are numbered according to the order in which their table occurs. 
10.12 lutAToBType