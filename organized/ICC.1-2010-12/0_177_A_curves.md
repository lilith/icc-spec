# 0.177  “A” curves 

The range of input values X1, X2 and X3 is 0,0 to 1,0. The resultant values Y1, Y2 and Y3 shall be clipped to the 
range 0,0 to 1,0 and used as inputs to the “M” curves. 
The matrix is permitted only if the number of output channels, or “M” curves, is 3. 
10.11.4 “M” curves 
There are the same number of “M” curves as there are input channels. The curves are stored sequentially, 
with 00h bytes used for padding between them if needed. Each “M” curve is stored as an embedded 
curveType or a parametricCurveType (see 10.5 or 10.16). The length is as indicated by the convention of the 
proper curve type. Note that the entire tag type, including the tag type signature and reserved bytes, are 
included for each curve. The “M” curves may only be used when the matrix is used. 
10.11.5 CLUT 
The CLUT appears as an n-dimensional array, with each dimension having a number of entries corresponding 
to the number of grid points. 
The CLUT values are arrays of 8-bit or 16-bit unsigned values, normalized to the range of 0 to 255 or 0 to 
65 535.The CLUT is organized as an i-dimensional array with a variable number of grid points in each 
dimension, where i is the number of input channels in the transform. The dimension corresponding to the first 
channel varies least rapidly and the dimension corresponding to the last input channel varies most rapidly. 
Each grid point value is an o-integer array, where o is the number of output channels. The first sequential 
integer of the entry contains the function value for the first output function, the second sequential integer of the 
entry contains the function value for the second output function and so on until all of the output functions have 
been supplied. The size of the CLUT in bytes is (nGrid1 × nGrid2 ×…× nGridN) × number of output channels 
(o) × size of (channel component). 
When used the byte assignment and encoding for the CLUT shall be as given in Table 45. 
Table 45 — lutBToAType CLUT encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 15 

Number of grid points in each dimension. 
Only the first i entries are used, where i is the 
number of input channels. Unused entries shall 
be set to 00h. 
uInt8Number[16] 

Precision 
of 
data 
elements 
in 
bytes. 
Shall be either 01h or 02h. 
uInt8Number 
17 to 19 

Reserved for padding. 
 
20 to end 
Variable 
CLUT data points (arranged as described in the 
text). 
uInt8Number [...] or 
uInt16Number [...] 
 
If the number of grid points in a one-dimensional curve, or in a particular dimension of the CLUT, is two, the 
data for those points shall be set so that the correct results are obtained when linear interpolation is used to 
generate intermediate values. 
If the number of input channels does not equal the number of output channels, the CLUT shall be present. 
10.11.6 “A” curves 
There are the same number of “A” curves as there are output channels. The “A” curves may only be used 
when the CLUT is used. The curves are stored sequentially, with 00h bytes used for padding between them if 
needed. Each “A” curve is stored as an embedded curveType or a parametricCurveType (see 10.5 or 10.16). 
The length is as indicated by the convention of the proper curve type. Note that the entire tag type, including 
the tag type signature and reserved bytes, is included for each curve.

10.12 measurementType 
The measurementType information refers only to the internal profile data and is meant to provide profile 
makers an alternative to the default measurement specifications. When used the byte assignment and 
encoding shall be as given in Table 46. 
Table 46 — measurementType structure 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘meas’ (6D656173h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Encoded value for standard observer 
see Table 47  
12 to 23 

nCIEXYZ tristimulus values for measurement backing 
XYZNumber 
24 to 27 

Encoded value for measurement geometry 
see Table 48  
28 to 31 

Encoded value for measurement flare 
see Table 49 
32 to 35 

Encoded value for standard illuminant 
see Table 50 
 
The encoding for the standard observer field is shown in Table 47. 
Table 47 — Standard observer encodings 
Standard observer 
Hex encoding 
Unknown 
00000000h 
CIE 1931 standard colorimetric observer 
00000001h 
CIE 1964 standard colorimetric observer 
00000002h 
 
The encoding for the measurement geometry field is shown in Table 48. 
Table 48 — Measurement geometry encodings 
Geometry 
Hex encoding 
Unknown 
00000000h 
0°:45° or 45°:0° 
00000001h 
0°:d or d:0° 
00000002h 
 
The encoding for the measurement flare value is shown in Table 49, and is equivalent to the basic numeric 
type u16Fixed16Number in 4.7. 
Table 49 — Measurement flare encodings 
Flare 
Hex encoding 
0 (0 %) 
00000000h 
1,0 (or 100 %) 
00010000h