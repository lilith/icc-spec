# 10.16.2.3 Matrix element

The matrix is organized as an array of p  q elements, where p is the number of input channels to the matrix, 
and q is the number of output channels. The matrix elements are each float32Numbers. The array is organized 
as follows: 
array  [e11, e12, …, e1p, e21, e22, …, e2p, …, eq1, eq2, …, eqp, e1, e2, …, eq] 
(20) 
The matrix element encoding is shown in Table 62.

Table 62 — Matrix element encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘matf’ (6D617466h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to end 
4q(p1) 
Matrix elements 
float32Number[…] 
 
The matrix is used to convert data to a different colour space, according to Equation (21): 

ܻଵ
ܻଶ
⋯
ܻ௤
൪ൌ൦
݁ଵଵ
݁ଵଶ
⋯
݁ଵ௣
݁ଶଵ
݁ଶଶ
⋯
݁ଶ௣
⋯
⋯
⋯
⋯
݁௤ଵ
݁௤ଶ
⋯
݁௤௣

ܺଵ
ܺଶ
⋯
ܺ௣
൪൅቎
݁ଵ
݁ଶ
⋯
݁௤
቏ 
(21) 
The range of the input values X1, X2, …, Xp and output values Y1, Y2, …, Yq is the range of values that can be 
represented as float32Number.