# 10.16.1 General

This structure represents a colour transform, containing a sequence of processing elements. The processing 
elements contained in the structure are defined in the structure itself, allowing for a flexible structure. Currently 
supported processing elements are: a set of one dimensional curves, a matrix with offset terms, and a 
multidimensional lookup table (CLUT). Other processing element types may be added in the future. Each type 
of processing element may be contained any number of times in the structure. The processing elements support 
float32Number-encoded input and output ranges. 
If undefined processing element types are present in a multiProcessElementsType tag, the 
multiProcessElementsType tag shall not be used and fall back behaviour shall be followed. 
Each colour component shall be assigned to an input and output channel. These assignments shall be as shown 
in Table 41. 
The byte assignment and encoding shall be as given in Table 55. 
Table 55 — multiProcessElementsType encoding 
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
16 to 158n 
8n 
Process element positions table  
positionNumber[...] 
168n to end 
 
Data 
 
The number of processing elements (n) shall be greater than or equal to 1. The process element positions table 
contains information on where and how large the process elements are. Offset locations are relative to the start 
of the multiProcessElementsType tag. Thus the offset of first stored process element shall be 168n.

Each processing element shall start on a 4-byte boundary. To achieve this, each item shall be followed by up 
to three 00h pad bytes as needed. 
It is permitted to share data between processing elements. For example, the offsets for some processing 
elements can be identical. 
10.16.2 multiProcessElementsType Elements