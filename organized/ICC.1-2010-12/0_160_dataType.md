# 0.160  dataType 

The curveType embodies a one-dimensional function which maps an input value in the domain of the function 
to an output value in the range of the function. The domain and range values are in the range of 0,0 to 1,0. 
⎯ When n is equal to 0, an identity response is assumed.  
⎯ When n is equal to 1, then the curve value shall be interpreted as a gamma value, encoded as a 
u8Fixed8Number. Gamma shall be interpreted as the exponent in the equation y = xγ and not as an 
inverse. 
⎯ When n is greater than 1, the curve values (which embody a sampled one-dimensional function) shall be 
defined as follows: 
⎯ The first entry is located at 0,0, the last entry at 1,0, and intermediate entries are uniformly spaced using 
an increment of 1,0/(n−1). These entries are encoded as uInt16Numbers (i.e. the values represented by 
the entries, which are in the range 0,0 to 1,0 are encoded in the range 0 to 65 535). Function values 
between the entries shall be obtained through linear interpolation. 
If the input is PCSXYZ, 1+(32 767/32 768) shall be mapped to the value 1,0. If the output is PCSXYZ, the 
value 1,0 shall be mapped to 1+(32 767/32 768). 
10.6 dataType 
The dataType is a simple data structure that contains either 7-bit ASCII or binary data, i.e. textType data or 
transparent 8-bit bytes. The length of the string is obtained by subtracting 12 from the tag data element size 
portion of the tag itself as defined in 7.3.5. If this type is used for ASCII data, it shall be terminated with a 
00h byte. When used, the byte assignment shall be as given in Table 35. 
Table 35 — dataType encoding 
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

Data flag, 00000000h represents ASCII data, 00000001h represents binary data, other 
values are reserved for future use 
12 to end 
(tag data 
element size) 
− 12 
A string of [(tag data element size) − 12] ASCII characters or  
[(tag data element size) − 12] bytes  
 
10.7 dateTimeType 
This dateTimeType is a 12-byte value representation of the time and date. The actual values are encoded as 
a dateTimeNumber described in 4.2. When used the byte assignment shall be as given in Table 36. 
Table 36 — dateTimeType encoding 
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