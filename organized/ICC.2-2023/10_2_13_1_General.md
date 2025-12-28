# 10.2.13.1 General

This structure represents a colour transform. The type contains up to five processing elements that are 
stored in the AToBTag tag in the following order: a set of one‐dimensional curves; a 3 × 3 matrix with 
offset terms; a set of one‐dimensional curves; a multi‐dimensional lookup table; and a set of one‐
dimensional output curves. Data are processed using these elements via the following sequence: 
("A" curves) ⇒ (multi‐dimensional lookup table, CLUT) ⇒ ("M" curves) ⇒ (matrix) ⇒ ("B" curves). 
NOTE 
The processing elements are not in this order in the tag to allow for simplified reading and writing of 
profiles. 
It is possible to use any or all of these processing elements. At least one processing element shall be 
included. Only the following combinations are permitted: 
— B; 
— M, Matrix, B; 
— A, CLUT, B; 
— A, CLUT, M, Matrix, B. 
Other combinations may be achieved by setting processing element values to identity transforms. The 
domain and range of the A and B curves and CLUT are defined to consist of all real numbers between 0,0 
and 1,0 inclusive. The first entry is located at 0,0, the last entry at 1,0, and intermediate entries are 
uniformly spaced using an increment of 1,0/(m−1). For the A and B curves m is the number of entries in 
the table. For the CLUT M is the number of grid points along each dimension. Since the domain and range 
of the tables are 0,0 to 1,0 it is necessary to convert all device values and PCSLAB values to this numeric 
range. It shall be assumed that the maximum value in each case is set to 1,0 and the minimum value to 
0,0 and all intermediate values are linearly scaled accordingly. 
When using this type, it is necessary to assign each data colour space component to an input and output 
channel. The channel order shall be the same as that associated with the colour space signature (see 7.2.8 
and 7.2.9) 
When used, the byte assignment and encoding shall be as given in Table 52. 
Table 52 — lutAToBType encoding

Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘mAB ’ (6D414220h) [multi‐function A‐to‐B 
table] type signature 
  
4 to 7 

Reserved, shall be 0 
  

Number of Input Channels (i) 
uInt8Number 

Number of Output Channels (o) 
uInt8Number 
10 to 11 

Reserved for padding, shall be 0 
  
12 to 15 

Offset to first "B" curve 
uInt32Number 
16 to 19 

Offset to matrix 
uInt32Number 
20 to 23 

Offset to first "M" curve 
uInt32Number 
24 to 27 

Offset to CLUT 
uInt32Number 
28 to 31 

Offset to first "A" curve 
uInt32Number 
32 to end 
Variable 
Data 
  
Each curve and processing element shall start on a 4‐byte boundary. To achieve this, each item shall be 
followed by up to three 00h pad bytes as needed. 
Curve data elements may be shared. For example, the offsets for A, B and M curves can be identical. 
The offset entries (bytes 12 to 31) point to the various processing elements found in the tag. The offsets 
indicate the number of bytes from the beginning of the tag to the desired data. If any of the offsets are 
zero, it is an indication that processing element is not present and the operation is not performed. 
This tag type may be used independent of the value of the PCS field specified in the header. 
10.2.13.2 "A" curves 
The number of "A" curves is the same as the number of input channels. The "A" curves may only be used 
when the CLUT is used. The curves are stored sequentially, with 00h bytes used for padding between 
them if needed. Each "A" curve is stored as an embedded curveType or a parametricCurveType (see 
10.2.2 or 10.2.17). The length is as indicated by the specification of the respective curve type. Note that 
the entire tag type, including the tag type signature and reserved bytes, is included for each curve.