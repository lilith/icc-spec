# 0.180 multiProcessElementsType 

Table 51 — multiLocalizedUnicodeType 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘mluc’ (0x6D6C7563) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Number of records (n) 
uInt32Number 
12 to 15 

Record size: the length in bytes of every record. The value 
is 12. 
0000000Ch 
16 to 17 

First record language code: in accordance with the 
language code specified in ISO 639-1 
uInt16Number 
18 to 19 

First record country code: in accordance with the country 
code specified in ISO 3166-1 
uInt16Number 
20 to 23 

First record string length: the length in bytes of the string 
uInt32Number 
24 to 27 

First record string offset: the offset from the start of the tag 
to the start of the string, in bytes 
uInt32Number 
28 to 
28+[12(n−1)]−1 
(or 15+12n) 
12(n−1) 
Additional records as needed 
 
28+[12(n−1)]  
(or 16+12n) to end 
Variable 
Storage area of strings of Unicode characters 
 
 
10.14 multiProcessElementsType 
10.14.1 General 
This structure represents a colour transform, containing a sequence of processing elements. The processing 
elements contained in the structure are defined in the structure itself, allowing for a flexible structure. Currently 
supported processing elements are: a set of one dimensional curves, a matrix with offset terms, and a 
multidimensional lookup table (CLUT). Other processing element types may be added in the future. Each type 
of processing element may be contained any number of times in the structure. The processing elements 
support float32Number-encoded input and output ranges. 
If undefined processing element types are present in a multiProcessElementsType tag, the 
multiProcessElementsType tag shall not be used and fall back behaviour shall be followed. 
When using this type, it is necessary to assign each colour space component to an input and output channel. 
These assignments shall be as shown in Table 38. 
When used, the byte assignment and encoding shall be as given in Table 52. 
Table 52 — multiProcessElementsType encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘mpet’ (6D706574h) [multi-process elements table] type 
signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels 
uInt16Number 
10 to 11 

Number of output channels 
uInt16Number 
12 to 15 

Number of processing elements (n) 
uInt32Number 
16 to 15+8n 
8n 
Process element positions table  
positionNumber[...] 
16+8n to end 
 
Data