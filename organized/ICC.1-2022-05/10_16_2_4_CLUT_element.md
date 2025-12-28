# 10.16.2.4 CLUT element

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
nGrid1  nGrid2 ...  nGridp  number of output channels (q)  4 
(22) 
When used, the byte assignment and encoding for the CLUT shall be as given in Table 63. 
Table 63 — CLUT element encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘clut’ (636C7574h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to 27 

Number of grid points in each dimension. Only the first p entries 
are used, where p is the number of input channels. Unused 
entries shall be set to 00h. 
uInt8Number 
28 to end 
See 
Equation (22) 
CLUT data points (arranged as described in the text) 
float32Number[…]

The input range for the CLUT is 0,0 to 1,0. For any input value outside this range, the nearest range limit value 
shall be the input value. The range of the Output Channels is the range of values that can be represented as 
float32Number. 
If the number of grid points in a particular dimension of the CLUT is two, the data for those points shall be set 
so that the correct results are obtained when linear interpolation is used to generate intermediate values. CLUT 
elements require a minimum of two grid points for each dimension.