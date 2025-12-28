# 4.2.6.1 General

Sparse matrices shall be encoded using compressed row order, which facilitates efficient multiplication 
of column vectors as well as the interpolation between sparse matrices. A sparse matrix shall be encoded 
as a variable structure with internal padding within a fixed size data block. The use of a fixed data block 
size allows for the efficient indexing of arrays of sparse matrices. 
In addition to encoding the number of rows, number of columns and number of matrix data entries, the 
compressed row order encoding shall include three sub‐arrays: a padded array of matrix entry data 
values, a padded array of matrix entry column identifiers, and an array of offsets to successive rows 
stored in the matrix data and column index arrays. 
Successive offset values in the row start offset array shall be greater than or equal to preceding values. 
The number of matrix data entries associated with a row can therefore be found by subtracting the offset 
of the row by the offset of the succeeding row. 
Successive matrix entry column index values associated with any single row shall be monotonically 
increasing. 
Information about operations with sparse matrices can be found in Annex E. 
Multiple sparse matrix encodings are permitted, but shall differ in the encoding of the matrix entry data 
values as follows: 
— The sparseMatrixUInt8 encoding shall use uInt8Numbers to encode matrix data values (Table 1). The 
internal representation of the values 0 to 255 shall represent matrix values 0,0 to 1,0. 
— The sparseMatrixUInt16 encoding shall use uInt16Numbers to encode matrix data values (Table 2). 
The internal representation of the values 0 to 65 535 shall represent matrix values 0,0 to 1,0. 
— The sparseMatrixFloat16 encoding shall use float16Numbers to encode matrix values (Table 3). 
— The sparseMatrixFloat32 encoding shall use float32Numbers to encode matrix values (Table 4). 
Table 1 — sparseMatrixUInt8 encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…1 

Rows (R) 
uInt16Number 
2…3 

Columns (C) 
uInt16Number 
4…3+R*2 
R*2 
Row start offset array 
uInt16Number[R] 
4+R*2…5+R*2 

Number of matrix entries (N) 
uInt16Number 
6+R*2…5+R*2 + N*2 
N*2 
Matrix entry column index array 
uInt16Number[N] 
6+R*2+N*2…O‐1 
  
Index padding, shall be 0 
  
O…O+N‐1 
N 
Matrix entry data array 
uInt8Number[N] 
O+N…end 
  
Data padding, shall be 0

Table 2 — sparseMatrixUInt16 encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…1 

Rows (R) 
uInt16Number 
2…3 

Columns(C) 
uInt16Number 
4…3+R*2 
R*2 
Row start offset array 
uInt16Number[R] 
4+R*2…5+R*2 

Number matrix entries (N) 
uInt16Number 
6+R*2…5+R*2 + N*2 
N*2 
Matrix entry column indices 
uInt16Number[N] 
6+R*2+N*2…O‐1 
  
Index padding, shall be 0 
  
O…O+N*2‐1 
N*2 
Matrix entry data values 
uInt16Number[N] 
O+N*2…end 
  
Data padding, shall be 0 
  
Table 3 — sparseMatrixFloat16 encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…1 

Rows (R) 
uInt16Number 
2…3 

Columns (C) 
uInt16Number 
4…3+R*2 
R*2 
Row start offset array 
uInt16Number[R] 
4+R*2…5+R*2 

Number matrix entries (N) 
uInt16Number 
6+R*2…5+R*2 + N*2 
N*2 
Matrix entry column indices 
uInt16Number[N] 
6+R*2+N*2…O‐1 
  
Index padding, shall be 0 
  
O…O+N*2‐1 
N*2 
Matrix entry data values 
float16Number[N] 
O+N*2…end 
  
Data padding, shall be 0 
  
Table 4 — sparseMatrixFloat32 encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…1 

Rows (R) 
uInt16Number 
2…3 

Columns (C) 
uInt16Number 
4…3+R*2 
R*2 
Row start offset array 
uInt16Number[R] 
4+R*2…5+R*2 

Number matrix entries (N) 
uInt16Number 
Table 4 (continued) 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
6+R*2…5+R*2 + N*2 
N*2 
Matrix entry column indices 
uInt16Number[N] 
6+R*2+N*2…O‐1 
  
Index padding, shall be 0 
  
O…O+N*4‐1 
N*4 
Matrix entry data values 
float32Number[N] 
O+N*4…end 
  
Data padding, shall be 0