# 11.2.1.7 Matrix operations

A matrix operation performs operations to matrix data or matrix data plus column vector data placed on 
the evaluation stack directly. The encoding of a matrix operation is shown in Table 97 with descriptions 
of the matrix operation signatures shown in Table 98. 
Table 97 — Stack operation encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

Operation signature 
  
4…5 

Zero based index of last matrix row S 
uInt16Number 
6…7 

Zero based index of last matrix column T 
uInt16Number 
 
 
 
Table 98 — Stack operations by signature 
Operation signature 
Stack arguments
Operator definition 
Stack results 
‘solv’ (736f6c76h) 
A0,0 … A0,T 
… 
AS,0 … AS,T 
Y0 … YS 
Solve for x in matrix vector equation 
y=Ax where x and y are column vectors 
and A is a matrix containing S+1 rows 
and T+1 columns. 
Z=1 indicates operation was successful 
and supported by implementation. Z=0 
results in contents of x set to zero and 
indicates failure to invert A or lack of 
support by implementation. 
X0 … XT Z 
‘tran’ (7472616eh) 
A0,0 … A0,T 
… 
AS,0 … AS,T 
Transpose matrix elements on stack 
with S+1 rows and T+1 columns 
A0,0 … AS,0 
… 
A0,T… AS,T