# 10.2 Specific tag type listing

10.2.1 cicpType 
The cicpType specifies Coding‐independent code points for video signal type identification. The byte 
assignment and encoding shall be as given in Table 32. 
Table 1 — cicpType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

’cicp’ (63696370h) type signature 
 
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
encoded as specified in Recommendation ITU‐T H.273. Recommendation ITU‐T H.273 (ISO/IEC 23091‐
2) provides detailed descriptions of the code values and their interpretation. 
Widely used code point combinations are specified in Supplement 19 to ITU‐T H‐series 
Recommendations (10/2019) ‐ Usage of video signal type code points. 
When the data colour space in the profile header is RGB or XYZ, MatrixCoefficients shall be 0 (zero). 
When the data colour space in the profile header is YCbCr, MatrixCoefficients shall be non‐zero. 
NOTE When the data colour space in the profile header is YCbCr, a MatrixCoefficients value representing a colour 
difference encoding can be used. 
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
 
Examples for narrow‐range YCbCr or ICtCp colour encodings. 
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
10.2.2 colorantOrderType 
This is an optional tag that specifies the laydown order in which colorants are printed on an n‐colorant 
device. The laydown order may be the same as the channel generation order listed in the 
colorantTableTag or the channel order of a colour encoding type such as CMYK, in which case this tag is 
not needed. When this is not the case (for example, ink‐towers sometimes use the order KCMY), this tag 
may be used to specify the laydown order of the colorants. When used, the byte assignments shall be as 
given in Table 36. 
Table 36 — colorantOrderType encoding 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘clro’ (636c726fh) type signature 
  
4 to 7 

Reserved, shall be 0 
  
8 to 11 

Count of colorants (n) 
uInt32Number 

Number of the colorant to be printed first. 
uInt8Number 
13 to 
(11+n) 
n−1 
The remaining n−1 colorants are described in a manner 
consistent with the first colorant
uInt8Number 
The size of the array is the same as the number of colorants. The first position in the array contains the 
number of the first colorant to be laid down, the second position contains the number of the second 
colorant to be laid down, and so on, until all colorants are listed. 
When this tag is used, the "count of colorants" shall be in agreement with the data colour space signature 
of 7.2.8.

10.2.3 curveType 
The curveType contains a 4‐byte count value and a one‐dimensional table of 2‐byte values. When used, 
the byte assignment shall be as given in Table 37. 
Table 37 — curveType encoding 
Byte 
position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘curv’ (63757276h) type signature 
  
4 to 7 

Reserved, shall be 0 
  
8 to 11 

Count value specifying the number of entries (n) that 
follow 
uInt32Number 
12 to 
end 
2 n 
Actual curve values starting with the zeroth entry and 
ending with the entry n−1 
uInt16Number [...]a 
a   If n = 1 the field length is 1 and the value is encoded as a u8Fixed8Number. 
The curveType embodies a one‐dimensional function that maps an input value in the domain of the 
function to an output value in the range of the function. The domain and range values shall be in the range 
of 0,0 to 1,0. 
— when n is equal to 0 an identity response is assumed; 
— when n is equal to 1, then the curve value shall be interpreted as a gamma value, encoded as a 
u8Fixed8Number. Gamma shall be interpreted as the exponent in the equation y = xγ and not as an 
inverse; 
— when n is greater than 1 the curve values (which embody a sampled one‐dimensional function) shall 
be defined as follows: 
The first entry shall be located at 0,0, the last entry at 1,0, and intermediate entries shall be uniformly 
spaced using an increment of 1,0 ÷ (n − 1). These entries shall be encoded as uInt16Numbers (i.e. the 
values represented by the entries in the range 0,0 to 1,0 shall be encoded in the range 0 to 65 535). 
Function values between the entries shall be obtained through linear interpolation. 
If the input is PCSXYZ, 1 + (32 767/32 768) shall be mapped to the value 1,0. If the output is PCSXYZ, the 
value 1,0 shall be mapped to 1 + (32 767/32 768). 
10.2.4 dataType 
The dataType is a simple data structure that contains either UTF8 or binary data, i.e. utf8Type data or 
transparent 8‐bit bytes. The length of the string is obtained by subtracting 12 from the tag data element 
size portion of the tag itself as defined in 6.3.5. If this type is used for UTF8 data, it shall be terminated 
with a 00h byte. When used, the byte assignment shall be as given in Table 38. 
NOTE 
This represents an extension of the dataType in ISO 15076‐1 that uses ASCII encoding for text. Since 
ASCII encoding is a proper subset of UTF8 encoding the use of ASCII encoding has been replaced with UTF8 encoding 
for text‐based data. 
Table 38 — dataType encoding 
Byte 
position 
Field length 
(bytes) 
Content 
0 to 3 

‘data’ (64617461h) type signature 
4 to 7 

Reserved, shall be 0

8 to 11 

Data flag, 00000000h represents UTF8 data, 00000001h represents binary 
data, other values are reserved for future use 
12 to 
end 
(tag data element 
size) – 12 
A string of ((tag data element size) – 12) UTF8 characters or ((tag data 
element size) – 12) bytes 
10.2.5 dateTimeType 
This dateTimeType is a 12‐byte value representation of the time and date. The actual values are encoded 
as a dateTimeNumber described in 4.2.1.2. When used, the byte assignment shall be as given in Table 39. 
Table 39 — dateTimeType encoding 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘dtim’ (6474696Dh) type signature 
  
4 to 7 

Reserved, shall be 0 
  
8 to 19 

Date and time 
dateTimeNumber 
10.2.6 dictType 
The dictTypeStructure contains a dictionary array of name‐value pairs with each name being uniquely 
associated with a single value. Each name and value can optionally be associated with localized text 
strings for display purposes. 
The byte assignment and encoding shall be as given in Table 40 and Table 41. 
Table 40 — dictType encoding 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘dict’ (64696374h) type signature 
  
4 to 7 

Reserved, shall be 0 
  
8 to 11 

Number of name‐value records (M) 
uInt32Number 
12 to 15 

The length of each name‐value record, in bytes (N). 
The value shall be 16, 24, or 32 
uInt32Number 
16 to 
15+N 
N 
The first name‐value record 
See Table 41 
16+N to 
15+M*N 
N*(M‐1) 
Additional name‐value records as needed 
  
16+M*N 
to end 
(tag data element 
size) – (16+M*N) 
Storage area of strings of Unicode characters and 
multiLocalizedUnicodeType tags 
  
 
Table 41 — Name‐Value record structure 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0 to 7 

Name string position of UTF16 text array 
positionNumber 
8 to 15 

Value string position of UTF‐16 text array 
positionNumber 
16 to 23 

Display name element position of 
multiLocalizedUnicodeType tag element 
positionNumber

24 to 31 

Display value element position of 
multiLocalizedUnicodeType tag element 
positionNumber 
The value in the length of each name‐value record filed (N) shall determine how many entries shall be 
present in each name‐value record. 
— When the length value is 16, each name‐value record shall be 16 bytes long and only the 
positionNumber values for the name and value items shall be present. 
— When the length value is 24, each name‐value record shall be 24 bytes long and only the 
positionNumber values for the name, value and display name items shall be present. 
— When the length value is 32, each name‐value record shall be 32 bytes long and the positionNumber 
values for the name, value, display name, and display value items shall be present. 
In the general use of dictType, there may be no localized values, so a name‐value record length of 16 
would be appropriate. In other use cases, localized display values are needed, and 32 would be used. 
When using localization for value fields and not localizing names, use 32‐byte name‐value records with 
the display name positionNumber fields set to zero. 
A name string shall be present for each name‐value record and name string positionNumber size shall be 
greater than zero. Other data items referenced by the name‐value record are optional according to 
dictType, although particular dictType tag definitions my impose restrictions. 
Both the name string and value string shall be encoded as UTF‐16 strings and shall NOT be zero 
terminated. 
Name strings shall contain at least one Unicode character, and the string contents of each name string 
shall be unique within a dictTypeTag. In general, a zero‐length string (NUL) is valid for value strings, and 
shall be indicated by a non‐zero value string positionNumber offset and a value string positionNumber 
size equal to zero. 
NOTE 
Value string = NUL may be restricted for particular dictType tags. 
A positionNumber offset of zero shall indicate that the corresponding data item is not present as it is 
undefined.  When a positionNumber offset is zero, the meaning of the corresponding positionNumber 
size is undefined and shall be zero. When a localized display name or display value positionNumber is 
undefined (positionNumber offset equal to zero), no translation is provided for the corresponding name 
string or value string, and the name string or value string may be displayed. This is equivalent to the 
behaviour for all name string and value strings when the name‐value record length is 16. 
Alternatively, a defined display name element positionNumber offset (non‐zero) with a display name 
element positionNumber size equal to zero indicates that the name string is not intended for display. 
Similarly a defined display value element positionNumberOffset (non‐zero) with a display value element 
size equal to zero indicates that the value string, if provided, is not intended for display. A localized 
display value may be provided without a localized display name. 
Data may be shared between the name‐value records of a dictType tag. For example, the offsets for the 
value strings can be identical, as well as the offsets for display value elements can be identical. 
The following pseudocode can be used to determine string validity where pos is value string 
positionNumber, display name positionNumber, or display value positionNumber: 
If pos.offset == 0 
Then item is undefined (pos.length can be ignored when pos.offset is zero) 
Else 
If ((pos.offset >= 20+N*M) && ((pos.length>= minSizeofItemType) || (Length=0)) && 
(pos.offset + pos.length <=end+1) 
                Then item is defined.

If ((item == value string) &&( pos.length==0) 
                Then value string is NUL string 
Else if ((item== display name element) && (pos.length)==0) 
                Then name string is not for display use and no display name is provided 
Else if ((item==display name element) && pos.length)==0) 
                Then value string is not for display use and no display value is provided 
Else 
                THROW_ERROR(“pos.offset is not zero and pos.offset or pos.length are invalid”) 
Unless otherwise stated, numbers shall be encoded in the string value as follows: 
— A number shall be encoded as zero or more blanks and/or tabs, an optional ‘+’ or ‘−‘ sign, a string of 
decimal digits that contain one decimal point ‘.’, and an optional exponent part. The exponent part 
shall consist of ‘e’ or ‘E’, an optional ‘+’ or ‘−‘ sign, and one or two decimal digits. The exponent shall 
indicate a power of 10. 
— Multiple numbers stored in a single string shall be separated by one comma ‘,’ between adjacent 
numbers. 
10.2.7 embeddedHeightImageType 
This type provides support for embedding an image that defines a height map. The structure encoding 
shall be as given in Table 42. 
 
 
 
 
Table 42— embeddedHeightImageType encoding 
Byte 
position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘ehim’ (6568696dh) type signature 
  
4 to 7 

Reserved, shall be 0 
  
8 to 11 

Seamless indicator 
See Table 43 
12 to 15 

Height image encoding format 
See Table 44 
16 to 19 

Height in meters of minimum pixel value 
float32Number 
20 to 23 

Height in meters of maximum pixel value 
float32Number 
24 to 
end 
(tag data 
element 
size) 
− 24 
Height image data

The displacement image data can be created so that when the displacement map is tiled across a surface 
it has no visible seams. The Seamless indicator field indicates if the displacement image is seamless and 
has the values as given in Table 43. 
Table 43 — Displacement image type 
Image Type 
Value 
Not seamless 

Seamless 

The image data shall be encoded using the image file format defined by the Displacement Image Format 
field which can have the values given in Table 44. 
Table 44 — Displacement image encoding formats 
Image Encoding Format 
Value 
PNG 

TIFF 

The contents of a Displacement Image shall be encoded as greyscale pixels used to identify the height of 
the displacement. A pixel with a minimum pixel value shall have a displacement equal to the height in 
meters defined by the height in meters of minimum pixel value field. A pixel with a maximum pixel value 
shall have a displacement equal to the height in meters defined by the height in meters of maximum pixel 
value field. 
The physical dimensions of the pixels in the image shall be encoded by using the appropriate encoding 
mechanisms of the image‐encoding format. The PNG format uses the pHYs chunk to specify the physical 
size of the image. The TIFF format uses the perResolutionUnit, XResolution and YResolution tags to 
specify the physical dimensions. 
10.2.8 embeddedNormalImageType 
This type provides support for embedding an image that defines a normal map. The structure encoding 
shall be as given in Table 45. 
 
Table 45 — embeddedNormalImageType encoding 
Byte 
position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘enim’ (656e696dh) type signature 
  
4 to 7 

Reserved, shall be 0 
  
8 to 11 

Seamless indicator 
See Table 46 
12 to 15 

Normal image encoding format 
See Table 47 
16 to 
end 
(tag data 
element 
size) − 16 
Normal image data 
  
The normal image data can be created so that when the normal map is tiled across a surface it has no 
visible seams. The Seamless indicator field indicates if the normal image is seamless and has the values 
as given in Table 46. 
Table 46 — Normal image type

Image type 
Value 
Not seamless 

Seamless 

The image data shall be encoded using the image file format defined by the Normal Image Format field 
which can have the values as given in Table 47. 
Table 47 — Normal image encoding formats 
Image encoding format 
Value 
PNG 

TIFF 

The contents of a Normal Image shall be encoded as RGB pixels used to identify XYZ direction of the 
normal vector for each point in the image. RGBs are mapped to XYZ directions as follows: 
1) red maps from (0 − maximum red value) to X (−1,0 – 1,0); 
2) green maps from (0 − maximum green value) to Y (−1,0 – 1,0); 
3) blue maps from (0 − maximum blue value) to Z (0,0 – 1,0). 
Since normals point towards the observer, negative values of Z are not encoded. The maximum values for 
the red, green, and blue channels can be found by accessing the appropriate fields of the PNG and TIFF 
files. The length of the vector specified by the XYZ direction shall be equal to 1,0. 
The physical dimensions of the pixels in the image shall be encoded by using the appropriate encoding 
mechanisms of the image‐encoding format. The PNG format uses the pHYs chunk to specify the physical 
size of the image. The TIFF format uses the perResolutionUnit, XResolution and YResolution tags to 
specify the physical dimensions. 
10.2.9 float16ArrayType 
This type represents an array of generic 16‐bit encoded half‐precision floating point values. The number 
of values is determined from the size of the tag. 
When used, the byte assignment and encoding shall be as given in Table 48. 
Table 48 — float16ArrayType encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

'fl16' (666c3136h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..end 
2N 
An array of 16‐bit half‐precision floating point numbers 
float16Number[...] 
10.2.10 float32ArrayType 
This type represents an array of generic 32‐bit encoded single‐precision floating point numbers values. 
The number of values is determined from the size of the tag. 
When used, the byte assignment and encoding shall be as given in Table 49. 
Table 49 — float32ArrayType encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

'fl32' (666c3332h) type signature

4..7 

Reserved, shall be 0 
  
8..end 
4N 
An array of 32‐bit single‐precision floating point 
numbers 
float32Number[...] 
10.2.11  float64ArrayType 
This type represents an array of generic 64‐bit encoded double‐precision floating point numbers values. 
The number of values is determined from the size of the tag. 
When used, the byte assignment and encoding shall be as given in Table 50. 
Table 50 — float64ArrayType encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

'fl64' (666c3634h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..end 
8N 
An array of 64‐bit double‐precision floating point numbers 
float64Number[...]
10.2.12  gamutBoundaryDescriptionType 
The GamutBoundaryDescriptionType structure encodes a collection of vertices and faces that describe a 
gamut boundary. The vertices contain a PCS value and an optional device value. The faces contain a list 
of vertex IDs. The order of the vertex IDs shall be clockwise when viewed from outside of the gamut. The 
encoding shall be as shown in Table 51. 
Table 51 — Gamut boundary description encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

'gbd ' (67626420h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Number of PCS channels (P) 
uInt16Number 
10..11 

Number of device channels (Q) 
uInt16Number 
12..15 

Number of vertices (V) 
uInt32Number 
Table 51 (continued) 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
16..19 

Number of faces (F) 
uInt32Number 
20 .. 19+F*12 
F*12 
Array of vertex IDs for each face 
uInt32Number 
20+F*12 .. 
19+F*12+V*P*4 
V*P*4 
Array of PCS coordinates for each vertex 
float32Number 
20+F*12+V*P*4 
… end 
V*Q*4 
Array of device coordinates for each vertex 
float32Number 
The number of PCS channels (P) shall be three or greater. The number of output channels (Q) can be zero 
if device values are not included. 
The number of vertices shall be four or greater. 
The number of faces shall be four or greater.

The array of vertex IDs is an array that specifies the IDs of each vertex of each face. The array is organized 
so that the three IDs of the first face are specified first, the three IDs of the second face next, and so on. 
The ID of the vertex is a number that shall be between 0 and V‐1. This ID corresponds to the order of the 
vertices in the vertex array. 
The array of vertex PCS values contains one PCS value for each vertex. The order of the vertices 
corresponds with the vertex IDS from the face description. The range of the Output Channels is the range 
of values that can be represented as float32Number. 
The optional array of device values contains one device value for each vertex. The order of the vertices 
corresponds with the vertex IDS from the face description. The range of the Output Channels is the range 
of values that can be represented as float32Number. 
The set of faces should constitute a closed volume. 
NOTE 
Euler’s formula can be used to verify that the volume is closed. 
Annex B provides details of the encoding and use of a gamutBoundaryDescriptionType. 
10.2.13  lutAToBType