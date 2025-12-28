# 0.184  Curve Set element 

The number of processing elements (n) shall be greater than or equal to 1. The process element positions 
table contains information on where and how large the process elements are. Offset locations are relative to 
the start of the multiProcessElementsType tag. Thus the offset of first stored process element shall be 16+8n. 
Each processing element shall start on a 4-byte boundary. To achieve this, each item shall be followed by up 
to three 00h pad bytes as needed. 
It is permitted to share data between processing elements. For example, the offsets for some processing 
elements can be identical. 
10.14.2 multiProcessElementsType Elements 
10.14.2.1 General 
Processing elements in the multiProcessElementsType are processed in the order that they are defined in the 
processing elements position table. The results of a processing element are passed on to the next processing 
element. The last processing element provides the final result for the containing multiProcessElementsType. 
Therefore, the input/output channels specified by the processing elements and the containing 
multiProcessElementsType need to be in agreement. 
The first processing element’s input channels shall be the same as the input channels of the containing 
multiProcessElementsType. The input channels of a processing element shall be the same as the previous 
processing element’s output channels. The last processing element’s output channels shall be the same as 
the output channels of the containing multiProcessElementsType. 
Clipping of the results of a processing element shall not be performed. Some processing elements may 
perform clipping as needed on input. 
The specification for each processing element will indicate whether that element will perform clipping on input. 
The general element encoding for multiProcessElementsType elements is shown in Table 53. 
Table 53 — General element encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

Element signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to end 
 
Data 
 
 
10.14.2.2 Curve Set element 
The Curve Set element encodes multiple one dimensional curves. The encoding is shown in Table 54.

Table 54 — Curve Set element encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘cvst’ (6D666C74h) [curve set element table] type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to 11+8p 
8p 
Curve positions (offset and size) 
positionNumber[…] 
12+8p to end 
 
Data 
 
 
Encoding values for both input and output channels is for consistency with other processing elements. Since 
each one dimensional curve maps a single input to a single output the number of outputs will be the same as 
the number of inputs. Thus, the number of output channels (q) shall be set to the same value as the number of 
input channels (p). 
The output value for an input shall be specified by the first segment in the segment list that contains that input. 
Successive break-points shall not be decreasing. 
Each channel shall have a curve position element. Offset locations are relative to the start of the containing 
curveSetElement. Thus the offset of first stored curve in the curve set shall be 12+8p. 
The one-dimensional curves are stored sequentially. Each curve shall start on a 4-byte boundary. To achieve 
this, each curve shall be followed by up to three 00h pad bytes as needed. 
It is permitted to share data between one dimensional curves. For example, the offsets for some one 
dimensional curves can be identical. 
Each curve is stored in one or more curve segments, with break-points specified between curve segments. 
The first curve segment always starts at −∞, and the last curve segment always ends at +∞. The first and last 
curve segments shall be specified in terms of a formula, whereas the other segments shall be specified either 
in terms of a formula, or by a sampled curve. 
If a curve has a single curve segment, no break-points shall be specified, and the curve shall be specified in 
terms of a formula. 
If a curve has more than one curve segment, break-points shall be specified between curve segments. If there 
are n segments, n−1 break-points are specified. The encoding for such a curve is shown in Table 55. 
Table 55 — One-dimensional curves encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘curf’ (63757266h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of segment(s) (n) 
uInt16Number 
10 to 11 

Reserved, shall be set to 0 
 
12 to 4n+7 
4 × (n−1) 
n−1 break-points 
float32Number[…] 
4n+8 to end 
 
Segments 1 to n

Break-points separate two curve segments. The first curve segment is defined between −∞ and break-point 1 
(included). The kth curve segment (k in the range 2 to n−1) is defined between the break-point k−1 (not 
included) and the break-point k (included). The nth curve-segment is defined between break-point n−1 (not 
included) and +∞. Curve segments that are specified in terms of a formula shall be encoded as shown in 
Table 56. 
Table 56 — Formula curve segments encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘parf’ (70617266h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Encoded value of the function type 
uInt16Number 
10 to 11 

Reserved, shall be set to 0 
 
12 to end 
See Table 57 
Parameters (see Table 57) 
float32Number[…] 
 
The encoding for the function type field and the parameters is shown in Table 57. 
Table 57 — Formula curve segments encoding 
Field length  
bytes 
Function type 
Encoded value 
Parameters 

Y = (aX + b)γ + c 
0000h 
γ, a, b, c 

Y = alog10 (bXγ + c) + d 
0001h 
γ, a, b, c, d 

Y = abcX+d + e 
0002h 
a, b, c, d, e 
 
The functional inputs and outputs are defined over the values that can be represented as float32Number. The 
curve-segment shall be defined to result in float32Number values for the entire curve-segment. 
Curve segments that are specified as sampled curves shall be encoded as shown in Table 58. 
Table 58 — Sampled curve segment encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘samf’ (73616D66h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Count (n) specifying the number of entries that follow 
uInt32Number 
12 to end 
4n 
Curve entries 
float32Number[…] 
 
The count (n) shall be greater than or equal to 1. 
The curve samples shall be equally-spaced within the segment, and shall include one break-point, as 
previously described. If the sampled curve represents the curve-segment between break-point k (BPk) and 
break-point k+1 (BP,k+1), the jth sample (j ∈ [1, n) shall correspond to the input value BP,k + j (BP,k+1 − BP,k) / n. 
Thus BP,k is excluded. 
NOTE 
The first point used for interpolation of a sampled curve segment is not directly stored in a sampled curve 
segment.

The value to interpolate from for the sampled curve at point BP,k shall be defined by the output of the 
immediately preceding curve segment in the curve segment list at the point BP,k. 
If the number of grid points in a particular segment of a one-dimensional curve is one, the data generated for 
intermediate values shall be set so that the correct results are obtained when linear interpolation is used. 
10.14.2.3 Matrix element 
The matrix is organized as an array of p × q elements, where p is the number of input channels to the matrix, 
and q is the number of output channels. The matrix elements are each float32Numbers. The array is 
organized as follows: 
array = [e11, e12, …, e1p, e21, e22, …, e2p, …, eq1, eq2, …, eqp, e1, e2, …, eq] 
(20) 
The matrix element encoding is shown in Table 59. 
Table 59 — Matrix element encoding 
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
4q(p+1) 
Matrix elements 
float32Number[…] 
 
The matrix is used to convert data to a different colour space, according to Equation (21): 

...
...
...
...
...
...
...
...
...
p
p
q
p
q
q
qp
e
e
e
Y
X
Y
e
e
e
X
e
Y
X
e
e
e
⎡
⎤
⎡
⎤
⎡
⎤
⎡
⎤
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥=
⎢
⎥+ ⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎢
⎥
⎣
⎦
⎣
⎦
⎣
⎦
⎣
⎦
 1

q
e
e
 
(21) 
The range of the input values X1, X2, …, Xp and output values Y1, Y2, …, Yq is the range of values that can be 
represented as float32Number. 
10.14.2.4 CLUT element 
The CLUT appears as an n-dimensional array, with each dimension having a number of entries corresponding 
to the number of grid points. 
The CLUT values are arrays of float32Number. 
The CLUT is organized as an p-dimensional array with a variable number of grid points in each dimension, 
where p is the number of input channels in the transform. The dimension corresponding to the first channel 
varies least rapidly and the dimension corresponding to the last input channel varies most rapidly. Each grid 
point value is a q-float32Number array, where q is the number of output channels. The first sequential 
float32Number of the entry contains the function value for the first output function, the second sequential 
float32Number of the entry contains the function value for the second output function and so on until all of the 
output functions have been supplied. Equation (22) gives the computation for the byte size of the CLUT. 
nGrid1 × nGrid2 ×... × nGridp × number of output channels (q) × 4 
(22)