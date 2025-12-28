# 11.2.3 CLUTElement

The CLUT appears as an n‐dimensional array, with each dimension having a number of entries 
corresponding to the number of grid points. 
The CLUT values are arrays of float32Number. 
The CLUT is organized as a P‐dimensional array with a variable number of grid points in each dimension, 
where p is the number of input channels in the transform. The dimension corresponding to the first 
channel varies least rapidly and the dimension corresponding to the last input channel varies most 
rapidly. Each grid point value is a Q‐float32Number array, where Q is the number of output channels. The 
first sequential float32Number of the entry contains the function value for the first output function, the 
second sequential float32Number of the entry contains the function value for the second output function 
and so on until all of the output functions have been supplied. Formula (9) gives the computation for the 
byte size of the CLUT. 

NGrid1×NGrid2×...× NGridP × number of output channels Q  × 4 
(9) 
When used, the byte assignment and encoding for the CLUT shall be as given in Table 113. 
Table 113 — CLUTElement encoding 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘clut’ (636C7574h) type signature 
  
4..6 

Reserved, shall be 0 
  

Interpolation Hint 
interpolationHintType
8..9 

Number of input channels (P) 
uInt16Number 
10..11 

Number of output channels (Q) 
uInt16Number

12..27 

Number of grid points in each dimension. Only the 
first P entries are used, where P is the number of 
input channels. Unused entries shall be 00h. 
uInt8Number 
28..end 
See Formula (9) 
CLUT data points (arranged as described in the text) 
float32Number[…] 
The input range for the CLUT is 0,0 to 1,0. For any input value outside this range, the nearest range limit 
value shall be the input value. The range of the Output Channels is the range of values that can be 
represented as float32Number. 
If the number of grid points in a particular dimension of the CLUT is two, the data for those points shall 
be set so that the correct results are obtained when linear interpolation is used to generate intermediate 
values. CLUT elements require a minimum of two grid points for each dimension. 
When the interpolation hint field is non zero the CMM should utilize the interpolation mechanism implied 
by the value of the interpolationTypeNumber (see 4.2.x) when applying a CLUTElement type processing 
element. 
11.2.4 emissionCLUTElement 
The emissionCLUTElement encodes spectral emission information as entries of a colour lookup table 
(CLUT) that are first converted to colorimetric information before applying interpolation to perform 
colour transformations. 
The emissionCLUTElement allows for the encoding of a colour lookup table (CLUT) using flexible and 
more efficient encoding of values. Values in the CLUT can be encoded using uInt8Number, uInt16Number, 
float16Number, and float32Number types. The encoding of an emission CLUT Element is defined in 
Table 114. 
Table 114 — emissionCLUTElement encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

'eclt' (65636c74h) type signature 
  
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
12…17 

Spectral data wavelength range: 
start (F), end(E), steps(S) 
spectralRange 
18..19 

CLUT Encoding type 
uInt16Number as a 
valueEncodingType 
20..35 

Array containing number of grid 
points for each input channel (G) 
uInt8Number[16] 
36…36+M‐1 
M 
Data for CLUT 
Defined by CLUT Encoding type 
36+M..36+M+S‐1 
S 
Spectral emission of White 
Defined by CLUT Encoding type 
The number of input channels (P) shall be greater than or equal to one and less than or equal to 16. 
The number of output channels (Q) shall be three. 
The CLUT appears as a P‐dimensional array, with each dimension having a number of entries 
corresponding to the number of grid points. 
The CLUT values are arrays of numbers defining emission vectors determined by the CLUT Encoding type 
in Formula (10).

matrix array = [e1, e2, …, eS] 
(10) 
The spectral data wavelength range field encoded as a spectralRange shall define the starting wavelength 
(F), ending wavelength (E), and number of steps (S) defined for the reference white emission vector and 
spectral CLUT elements. The number of steps shall be two or greater. 
The CLUT is organized as a P‐dimensional array with a variable number of grid points in each dimension, 
where P is the number of input channels in the transform. The dimension corresponding to the first 
channel varies least rapidly and the dimension corresponding to the last input channel varies most 
rapidly. Each grid point value is an S‐number array, where S is the number of steps in the spectral range. 
The first sequential entry contains the function value for the first emission array, the second sequential 
entry contains the function value for the second emission array, and so on until all of the emission arrays 
have been supplied. Formula (11) gives the computation for the byte size of the CLUT. 








G 0  × G 1  ×... × G P 1  × number of spectral steps S  × number of encoding type bytes 
(11) 
The reference white emission vector shall be organized as an array of s elements with the first element 
corresponding to the start wavelength (F), and the last element corresponding to the ending wavelength 
(E) with the intervening S‐2 elements corresponding to evenly spaced wavelengths between the starting 
and ending wavelengths. The array is organized as shown in Formula (12): 
white array = [w1, w2, …, wS] 
(12) 
The colorimetric conversion of the emissive CLUT shall be determined by applying white normalized 
observer CMFs associated with the PCC to each CLUT value array, resulting in a CLUT containing value 
arrays of tristimulus values. This CLUT shall then be used for transforming input channels to output 
channels with the output channels being defined by the converted colorimetric arrays in the CLUT, as 
shown in Formulae (13) to (15). 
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
e
O
e
O
kC
O
e
, 
(13) 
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
,1
,2
,
,1
,2
,
,1
,2
,
x
x
x S
y
y
y S
z
z
z S
c
c
c
C
c
c
c
c
c
c
, 
(14) 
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
 
(15) 
If the observer CMFs have a different sampling range they shall first be resampled to the spectral range 
defined by the processing element. For CIE relative colorimetric processing, normalization shall be 
performed by dividing by the scalar product of the reference white vector and the second CMF (cy).  
When the interpolation hint field is non zero the CMM should utilize the interpolation mechanism implied 
by the value of the interpolationTypeNumber (see 4.2.x) when applying an emissionCLUTElement type 
processing element. 
11.2.5 emissionMatrixElement 
The emissionMatrixElement encodes spectral emission information for chromatic primaries and offset 
that shall be first converted to colorimetric information which forms a matrix that is used for pixel 
information.

The emission matrix element encoding is shown in Table 115. 
Table 115 — emissionMatrixElement encoding 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘emtx’ (656d7478h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Number of input channels (P) 
uInt16Number 
10..11 

Number of output channels (Q) 
uInt16Number 
12..17 

Spectral data wavelength range: start (F), end (E), 
steps(S) 
spectralRange 
 
18..19 

Absolute flag 
uInt16Number 
20..20+ 
4×S‐1 
4xS 
Spectral emission of White 
float32Number[…] 
20+4×S..end 
4x(Q+1)xS 
Spectral Matrix Elements 
float32Number[…] 
The number of input channels (P) shall match the number of input channels to the processing element. 
The number of output channels (Q) shall be three. 
The spectral data wavelength range field encoded as a spectralRange shall define the starting wavelength 
(F), ending wavelength (E), and number of steps (S) defined for the reference white emission vector and 
spectral matrix elements. The number of steps shall be two or greater. 
The reference white emission vector shall be organized as an array of S elements with the first element 
corresponding to the start wavelength (F), and the last element corresponding to the ending wavelength 
(E) with the intervening S‐2 elements corresponding to evenly spaced wavelengths between the starting 
and ending wavelengths. The array is organized as shown in Formula (16): 
white array = [w1, w2, …, wS] 
(16) 
The spectral matrix encoding shall be organized as an array of S × Q elements, and Q is the number of 
output channels to the matrix. Wavelengths shall be assigned to the elements of each row with the first 
element corresponding to the start wavelength (F), and the last element corresponding to the ending 
wavelength (E) with the intervening S‐2 elements corresponding to evenly spaced wavelengths between 
the starting and ending wavelengths. Each matrix array element is a float32Number. The matrix array is 
organized as shown in Formula (17): 
matrix array = [e11, e12, …, e1S, e21, e22, …, e2S, e31, e32, …, e3S, e1, e2, …, eS] 
(17) 
The elements of this array shall first be converted to colorimetric vectors that form a matrix (M) and 
offset vector, and then the matrix M and offset vector shall be used to perform colour transformations by 
the processing element as shown in Formula (18): 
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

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







Y
X
O
Y
M X
O
Y
X
O
 
(18) 
The range of the input values X1, X2, …, XP and output values Y1, Y2, …, YQ is the range of values that can be 
represented as float32Number. 
The colorimetric matrix M and offset vector shall be determined by applying white normalized observer 
CMFs associated the PCC. If the observer CMFs have a different sampling range they shall first be 
resampled to the spectral range defined by the processing element as shown in Formulae (19) to (21).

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










P
P
S
S
PS
e
e
e
e
e
e
M
kC
e
e
e
,  
(19) 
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
e
O
e
O
kC
O
e
, 
(20) 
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
,1
,2
,
,1
,2
,
,1
,2
,
x
x
x S
y
y
y S
z
z
z S
c
c
c
C
c
c
c
c
c
c
 
(21) 
If the Absolute flag is zero (for CIE relative colorimetric processing) then normalization scalar k shall be 
performed by dividing by the scalar product of the reference white vector and the second CMF (cy) as 
shown in Formula (22): 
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
 
(22) 
Otherwise, if the Absolute flag is set to 1 then the normalization scalar k shall be 1. 
11.2.6 emissionObserverElement 
The emissionObserverElement transforms input channel data into output channel data as colorimetric 
representation of the incoming spectral emission. 
The emission observer element encoding is shown in Table 116. 
Table 116 — emissionObserverElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0..3 

‘eobs’ (656f6273h) type signature 
  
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
Spectral emission of white 
float32Number[…] 
The number of input channels (P) shall match the number of input channels to the processing element. 
The number of output channels (Q) shall be three.

The spectral data wavelength range field encoded as a spectralRange shall define the starting wavelength 
(F), ending wavelength (E), and number of steps (S) defined for the reference white emission vector and 
spectral matrix elements. The number of steps shall be two or greater. 
The reference white emission vector shall be organized as an array of S elements with the first element 
corresponding to the start wavelength (F), and the last element corresponding to the ending wavelength 
(E) with the intervening S‐2 elements corresponding to evenly spaced wavelengths between the starting 
and ending wavelengths. The array is organized as shown in Formula (23): 
white array = [w1, w2, …, wS] 
(23) 
The colorimetric output channels shall be determined by applying white normalized observer CMFs 
associated the PCC. If the observer CMFs have a different sampling range they shall first be resampled to 
the spectral range defined by the processing element. For CIE relative colorimetric processing, 
normalization shall be performed by dividing by the scalar product of the reference white vector and the 
second CMF (cy). 
The conversion of input emission spectral channel data to colorimetric output channel data shall be 
calculated as shown in Formulae (24) to (26): 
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
X
Y
X
Y
kC
Y
X
, 
(24) 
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
,1
,2
,
,1
,2
,
,1
,2
,
x
x
x S
y
y
y S
z
z
z S
c
c
c
C
c
c
c
c
c
c
, 
(25) 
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
 
(26) 
11.2.7 extendedCLUTElement 
The extendedCLUTElement allows for the encoding of a colour lookup table (CLUT) using a flexible and 
more efficient encoding of values. Values in the CLUT can be encoded using uInt8Number, uInt16Number, 
float16Number, and float32Number types. The encoding of an extended CLUT Element is defined in 
Table 117. 
Table 117 — extendedCLUTElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

'xclt' (78636c74h) type 
signature 
  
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

CLUT encoding type 
uInt32Number as a 
valueEncodingType

16..31 

Number of grid points for each 
input channel (G) 
uInt8Number[16] 
32…end 
  
Data for CLUT 
Defined by CLUT Encoding 
type 
The number of input channels (P) shall be greater than or equal to 1 and less than or equal to 16. 
The CLUT appears as an n‐dimensional array, with each dimension having a number of entries 
corresponding to the number of grid points. 
The CLUT values are arrays of numbers determined by the CLUT encoding type. 
The CLUT is organized as a P‐dimensional array with a variable number of grid points in each dimension, 
where P is the number of input channels in the transform. The dimension corresponding to the first 
channel varies least rapidly and the dimension corresponding to the last input channel varies most 
rapidly. Each grid point value is a Q‐number array, where Q is the number of output channels. The first 
sequential entry contains the function value for the first output function, the second sequential entry 
contains the function value for the second output function and so on until all of the output functions have 
been supplied. Formula (27) gives the computation for the byte size of the CLUT. 

NGrid1 × NGrid2 ×... × NGridP × number of output channels Q
 × number of encoding type bytes
 
(27) 
When the interpolation hint field is non zero the CMM should utilize the interpolation mechanism implied 
by the value of the interpolationTypeNumber (see 4.2.x) when applying an extendedCLUTElement type 
processing element. 
11.2.8 inverseEmissionMatrixElement 
The inverseEmissionMatrixElement encodes spectral emission row vector information for three 
trichromatic primaries and offset that shall be first converted to colorimetric column vector information 
which forms a matrix that is inverted before applying pixel information. 
The inverse emission matrix element shall be encoded as shown in Table 118. 
 
Table 118 — inverseEmissionMatrixElement encoding 
Byte 
position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0..3 

‘iemx’ (69656d78h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Number of input channels (P) 
uInt16Number 
10..11 

Number of output channels (Q) 
uInt16Number 
12..17 

Spectral data wavelength range: start (F), end 
(E), steps(S) 
spectralRange 
18..19 

Reserved, shall be 0 
  
20..20+ 
4×S ‐ 1 
4×S 
Spectral emission of white 
float32Number[…] 
20+ 4×S .. 
end 
4× (Q+1) 
×S 
Spectral matrix elements 
float32Number[…]

The number of input channels (P) shall be 3. 
The number of output channels (Q) shall be 3. 
The spectral data wavelength range field encoded as a spectralRange shall define the starting wavelength 
(F), ending wavelength (E), and number of steps (S), defined for the reference white emission vector and 
spectral matrix elements. The number of steps shall be two or greater. 
The reference white emission vector shall be organized as an array of S elements, with the first element 
corresponding to the start wavelength (F), and the last element corresponding to the ending wavelength 
(E), and with the intervening S‐2 elements corresponding to evenly spaced wavelengths between the 
starting and ending wavelengths. The array is organized as shown in Formula (28): 
white array = [w1, w2, …, wS] 
(28) 
The spectral matrix encoding shall be organized as an array of S × Q element, and Q is the number of 
output channels to the matrix. Wavelengths shall be assigned to the elements of each row with the first 
element corresponding to the start wavelength (F), and the last element corresponding to the ending 
wavelength (E) with the intervening S‐2 elements corresponding to evenly spaced wavelengths between 
the starting and ending wavelengths. Each matrix array element is a float32Number. The matrix array is 
organized as shown in Formula (29): 
matrix array = [e11, e12, …, e1S, e21, e22, …, e2S, e31, e32, …, e3S, e1, e2, …, eS] 
(29) 
The elements of this array shall first be converted to colorimetric vectors that form a matrix (M) and 
offset vector, and then the inverse of the colorimetric matrix M‐1 and offset vector shall be used to perform 
colour transformations by the processing element as shown in Formula (30): 
















































Y
X
O
Y
M
X
O
Y
X
O
 
(30) 
The range of the input values X1, X2, …, XP and output values Y1, Y2, …, YQ is the range of values that can be 
represented as float32Number. 
The colorimetric matrix M and offset vector shall be determined by applying white normalized observer 
CMFs associated the PCC. If the observer CMFs have a different sampling range they shall first be 
resampled to the spectral range defined by the processing element. For CIE relative colorimetric 
processing, normalization shall be performed by dividing by the scalar product of the reference white 
vector and the second CMF (cy), as shown in Formulae (31) to (33). 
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






S
S
S
e
e
e
e
e
e
M
kC
e
e
e
,  
(31) 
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
e
O
e
O
kC
O
e
, 
(32) 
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
,1
,2
,
,1
,2
,
,1
,2
,
x
x
x S
y
y
y S
z
z
z S
c
c
c
C
c
c
c
c
c
c
 
(33)

If the Absolute flag is zero (for CIE relative colorimetric processing) then normalization scalar k shall be 
calculated by dividing by the scalar product of the reference white vector and the second CMF (cy) as 
shown in Formula (34): 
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
 
(34) 
Otherwise, if the Absolute flag is set to 1 then the normalization scalar k shall be 1.