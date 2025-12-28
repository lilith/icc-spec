# 11.2.9 JabToXYZElement

The XYZToJabElement allows for the encoding of appearance parameters for the purpose of converting 
from colorimetry under the viewing conditions to CIECAM02 Cartesian appearance correlates Jab. 
The encoding of a JabToXYZElement is shown in Table 119. 
Table 119 — JabToXYZElement encoding 
Byte position 
Field length (bytes) 
Content 
Encoded as… 
0…3 

‘JtoX’ (4a746f58h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12…23 

White point XYZ 
floatXYZNumber
24…27 

Luminance in cd/m2 
float32Number 
28…31 

Background luminant in cd/m2 
float32Number 
32…35 

Impact of surround (ranging from 0,0 to 1,0) 
float32Number 
36..39 

Chromatic induction factor 
float32Number 
40…43 

Adaptation factor 
float32Number 
Both the number of input channels (P) and number of output channels (Q) shall be three. 
The logic to convert XYZToJab is given in Annex C. 
11.2.10 matrixElement 
The matrix is organized as an array of P × Q elements, where P is the number of input channels to the 
matrix, and Q is the number of output channels. Each matrix elements is a float32Number. The array is 
organized as shown in Formula (35): 
array = [e11, e12, …, e1P, e21, e22, …, e2P, …, eQ1, eQ2, …, eQP, e1, e2, …, eQ] 
(35) 
The matrix element encoding is shown in Table 120. 
Table 120 — Matrix Element encoding 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘matf’ (6D617466h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Number of input channels (P) 
uInt16Number 
10..11 

Number of output channels (Q) 
uInt16Number

12..end 
4x(P+1)xQ 
Matrix elements 
float32Number[…] 
The matrix is used to convert data to a different colour space, according to Formula (36): 




























































...
...
...
...
...
...
...
...
...
P
P
Q
Q
Q
QP
Q
P
Y
e
e
e
e
X
Y
e
e
e
e
X
Y
e
e
e
e
X
 
(36) 
The range of the input values X1, X2, …, XP and output values Y1, Y2, …, YQ is the range of values that can be 
represented as float32Number. 
11.2.11 sparseMatrixElement 
The sparseMatrixElement is organized as a P‐dimensional LUT with a variable number of grid points in 
each dimension, where P is the number of input channels in the transform. The dimension corresponding 
to the first channel varies least rapidly and the dimension corresponding to the last input channel varies 
most rapidly. Each grid point value is a sparse matrix of B bytes. 
When used, the byte assignment and encoding for the sparseMatrixElement shall be as given in Table 121. 
Table 121 — sparseMatrixElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

'smet' (736d6574h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of equivalent output channels 
reserved for internal sparse matrix 
encoding (Q) 
uInt16Number 
12..13 

Sparse matrix LUT encoding type 
sparseMatrixEncodingType 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
14..15 

Reserved, shall be 0 
  
16..31 

Number of grid points for each input 
channel (G) 
uInt8Number[16] 
32…end 
  
LUT of sparse matrices 
sparseMatrixUInt8[] or 
sparseMatrixUInt16[] or 
sparseMatrixFloat16[] or 
sparseMatrixFloat32[] 
The equation for computing the number of sparse matrices in the LUT of sparse matrices is as shown in 
Formula (37): 
numMatrices = NGrid1 * NGrid2 *... * NGridP 
(37) 
The sparse matrices encoded in the LUT of sparse matrices shall use compact padding resulting in the 
Matrix Entry Data Values and end of each sparse matrix being aligned on a 4‐byte boundary.

All sparse matrices in the sparseMatrixElement shall have the same number of rows and columns. 
11.2.12 reflectanceCLUTElement 
The reflectanceCLUTElement encodes spectral reflectance information as entries of a colour lookup table 
(CLUT) that are first converted to colorimetric information before applying interpolation to perform 
colour transformations. 
The reflectanceCLUTElement allows for the encoding of a colour lookup table (CLUT) using flexible and 
more efficient encoding of values. Values in the CLUT can be encoded using uInt8Number, uInt16Number, 
float16Number, and float32Number types. The encoding of a reflectanceCLUTElement is defined in 
Table 122. 
Table 122 — reflectanceCLUTElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

'rclt' (72636c74h) type signature 
  
4…6 

Reserved, shall be 0 
  

Interpolation Hint 
interpolationHintType 
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12..15 

Flags 
uInt16Number 
16..21 

Spectral data wavelength range: 
start (F), end (E), steps (S) 
spectralRange 
22..23 

CLUT Encoding type (T) 
uInt16Number as a valueEncodingType 
24..39 

Number of grid points for each 
input channel (G) 
uInt8Number[16] 
40…40+M‐1 
M 
Data for CLUT 
Defined by CLUT Encoding type (T) 
40+M..40+M+N‐1 
N 
Spectral reflectance of white 
Defined by CLUT Encoding type (T) 
The number of input channels (P) shall be greater than or equal to one and less than or equal to 16. 
The number of output channels (Q) shall be 3. 
The CLUT appears as an n‐dimensional array, with each dimension having a number of entries 
corresponding to the number of grid points. 
The CLUT values are arrays of numbers defining reflectance vectors determined by the CLUT Encoding 
type (T), as shown in Formula (38). 
matrix array = [r1, r2, …, rS] 
(38) 
The spectral data wavelength range field encoded as a spectralRange shall define the starting wavelength 
(F), ending wavelength (E), and number of steps (S) defined for the reference white media vector and 
spectral CLUT elements. The number of steps shall be two or greater. 
The CLUT is organized as a P‐dimensional array with a variable number of grid points in each dimension, 
where P is the number of input channels in the transform. The dimension corresponding to the first 
channel varies least rapidly and the dimension corresponding to the last input channel varies most 
rapidly. Each grid point value is an S‐number array, where S is the number of steps in the spectral range. 
The first sequential entry contains the function value for the first reflectance array, the second sequential 
entry contains the function value for the second reflectance array and so on until all of the reflectance 
arrays have been supplied. Formula (39) gives the computation for the byte size of the CLUT.

NGrid1 × NGrid2 ×... × NGridP × number of spectral steps (S) × number of encoding type bytes (39) 
The reference white reflectance vector shall be organized as an array of s elements with the first element 
corresponding to the start wavelength (F), and the last element corresponding to the ending wavelength 
(E) with the intervening S‐2 elements corresponding to evenly spaced wavelengths between the starting 
and ending wavelengths. The array is organized as shown in Formula (40): 
white array = [w1, w2, …, wS] 
(40) 
The colorimetric conversion of the reflectance CLUT shall be determined by applying normalized 
observer CMFs associated the PCC to each CLUT value array resulting in a CLUT containing value arrays 
of tristimulus values. This CLUT shall then be used for transforming input channels to output channels 
with the output channels being defined by the converted colorimetric arrays in the CLUT, as shown in 
Formulae (41) and (42). 



























S
r
O
r
O
kC
O
r
, 
(41) 















,1 1
,2 2
,
,1 1
,2 2
,
,1 1
,2 2
,
x
x
x S S
y
y
y S S
z
z
z S S
c
l
c
l
c
l
C
c
l
c
l
c
l
c
l
c
l
c
l
, and 
(42) 



,

S
y i
i
i
k
c
w
 
where 
  
cx, cy and cz are normalized observer colour matching functions with S entries. 
The spectral reflectances and observer CMFs shall be resampled if they differ from the sampling range of 
the illuminant. 
For relative colorimetric processing (when the Absolute flag is zero) the illuminant white point from the 
PCC and media white point (calculated based on the white array, observer and illuminant from the PCC 
used to determine the initial reflectance CLUT colorimetry) shall be used additionally to normalize each 
of the entries in the CLUT, as shown in Formulae (43) to (46). 






















'
'
'
O
O
O
M O
O
O
, 
(43) 




















,
,
,
,
,
,

w x
w x
w y
w y
w z
w z
l
m
l
M
m
l
m
, 
(44)



,
,

S
w x
x i i
i
l
c
l , 


,
,

S
w y
y i i
i
l
c
l , 


,
,

S
w z
z i i
i
l
c
l , and 
(45) 





























,

,
,
w x
w y
w z
S
w
m
w
m
kC
m
w
 
(46) 
where 
  
l 
is the spectral power distribution of the PCC illuminant white point.
 
When the interpolation hint field is non zero the CMM should utilize the interpolation mechanism implied 
by the value of the interpolationTypeNumber (see 4.2.x) when applying a reflectanceCLUTElement type 
processing element. 
11.2.13 reflectanceObserverElement 
The reflectanceObserverElement transforms input channel data into output channel data as colorimetric 
representation of the incoming spectral reflectance. 
The emission observer element encoding is shown in Table 123. 
Table 123 — reflectanceObserverElement encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘robs’ (726f6273h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Number of input channels (P) 
uInt16Number 
10..11 

Number of output channels (Q) 
uInt16Number 
12..17 

Spectral data wavelength range: start (F), 
end(E), steps(S) 
spectralRange 
18..19 

Absolute flag 
uInt16Number 
20..20+ 4×S ‐ 1 
4×S 
Spectral reflectance of white 
float32Number[…] 
The number of input channels (P) shall match the number of input channels to the processing element. 
The number of output channels (Q) shall be three. 
The spectral data wavelength range field encoded as a spectralRange shall define the starting wavelength 
(F), ending wavelength (E), and number of steps (S) defined for the reference white emission vector and 
spectral matrix elements. The number of steps shall be two or greater. 
The reference white reflectance vector shall be organized as an array of S elements with the first element 
corresponding to the start wavelength (F), and the last element corresponding to the ending wavelength 
(E) with the intervening S‐2 elements corresponding to evenly spaced wavelengths between the starting 
and ending wavelengths. The array is organized as shown in Formula (47): 
white array = [w1, w2, …, wS] 
(47) 
The colorimetric conversion of incoming reflectance vectors shall be determined by applying normalized 
observer CMFs associated the PCC to each CLUT value array resulting in a CLUT containing value arrays 
of tristimulus values. This CLUT shall then be used for transforming input channels to output channels

with the output channels being defined by the converted colorimetric arrays in the CLUT, as shown in 
Formulae (48) to (50). 



























S
r
O
r
O
kC
O
r
, 
(48) 















,1 1
,2 2
,
,1 1
,2 2
,
,1 1
,2 2
,
x
x
x S S
y
y
y S S
z
z
z S S
c
l
c
l
c
l
C
c
l
c
l
c
l
c
l
c
l
c
l
, and 
(49) 



,

S
y i
i
i
k
c
w
 
(50) 
The spectral reflectances and observer CMFs shall be resampled if they differ from the sampling range of 
the illuminant. 
For relative colorimetric processing (when the Absolute flag is zero) the illuminant white point from the 
PCC and media white point (calculated based on the white array, observer and illuminant from the PCC 
used to determine the initial reflectance colorimetry) shall be used to additionally normalize the output 
colorimetry, as shown in Formulae (51) to (54). 






















'
'
'
O
O
O
M O
O
O
, 
(51) 




















,
,
,
,
,
,

w x
w x
w y
w y
w z
w z
l
m
l
M
m
l
m
, 
(52) 


,
,

S
w x
x i i
i
l
c
l , 


,
,

S
w y
y i i
i
l
c
l , 


,
,

S
w z
z i i
i
l
c
l , and 
(53) 





























,

,
,
w x
w y
w z
S
w
m
w
m
kC
m
w
 
(54) 
11.2.14 tintArrayElement 
The tint tintArrayElement allows for the encoding of a one‐dimensional input to n‐dimensional output 
colour lookup transform using flexible encoding of values. 
NOTE 
This processing element differs from the segmentedCurve, which defines independent 1‐dimension 
transformations for n‐dimensional input, thus resulting in an N‐dimension to N‐dimension transform.

Values in the tint array can be encoded using uInt8Number, uInt16Number, float16Number, and 
float32Number types. The range of uInt8Number and uInt16Number values shall correspond to output 
channel values ranging from 0,0 to 1,0. The encoding of a tintArrayElement is defined in Table 124. 
Table 124 — tintArrayElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

'tint' (74696e74h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12..15 

Tint encoding type 
uInt32Number as a 
valueEncodingType 
16..19 

Reserved, shall be 0 
  
20…end 
  
Tint array 
Defined by Tint Encoding type 
The number of input channels (P) shall be one. 
The number of entries in the tint array shall be evenly divisible by the number of Output Channels (Q) 
and there shall be at least 2Q entries in the TintArray. 
The first Q values in the tint array shall define the output channel values for an input tint of 0,0. The last 
Q values in the tint array shall define the output channel values for an input tint of 1,0. Intermediate 
entries in the tint array shall define output values for a uniform sampling of the input tint value. 
Output values for intermediate tint values shall be defined using linear interpolation of corresponding 
channel entries. 
If an input tint is less than 0,0 then the output shall be for an input tint of 0,0. If an input tint is greater 
than 1,0 then the output shall be for an input tint of 1,0. 
11.2.15 toneMapElement 
The toneMapElement allows for luminance‐based tone mapping to be applied to a set of input channels. 
The luminance will have been determined prior to applying this element as the last input channel value. 
Tone mapping involves applying a curve to the luminance value and then a mapping function is applied 
to each of the non‐luminance input values along with the adjusted luminance. 
The number of output channels (P) shall be equal to one less than the number of input Channels (Q). 
The encoding of a toneMapElement shall be as found in Table 124. 
Table 124 — toneMappingElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

'tmap' (746d6170h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12..19 

Luminanc curve position (offset and 
size 
positionNumber

20..19+8Q 
8Q 
Output channel tone mapping 
function positions 
positionNumber 
20+8Q..end 
 
Data 
 
The toneMapElement is applied to input channels as follows: 
First the luminance curve is applied to the last input channel (index P‐1) to get a mapped luminance value 
(M).  The luminance curve shall be encoded as a singleSampledCurve (see 11.2.2.2), a 
sampledCalculatorCurve (see 11.2.2.3), or a segmentedCurve (see 11.2.2.4). 
Then output channel values are determined by applying respective output channel tone mapping 
functions to the first (Q) input channels along with (M) value.  (see functions in Table 124c). 
Table 124b — Tone mapping function 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘mapf’ (6d617066h type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Encoded value of the mapping function type 
uInt16Number 
10..11 

Reserved, shall be 0 
  
12..end 
See  
Parameters (see Table 124c) 
float32Number[…] 
 
The encoding for the mapping function type field and the parameters is shown in Table 124c. 
Table 124c — Mapping function type encoding 
Field length 
(bytes) 
Function type 
Encoded value 
Parameters 

Y=a*M*(X + b) + c 
0000h 
a, b 
 
The encoding of the luminance curve shall be padded with up to 3 zero bytes to result in 4 byte alignement 
The encoding of a channel tone mapping function shall be as found in Table 124b. 
Output tone mapping functions can be shared between output channels by having identical 
positionNumber values.  Otherwise, there shall be no overlaps of or voids between the luminance curve 
and the ouput tone mapping functions.