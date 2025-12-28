# 4.2.6.3 Fixed block size padding

When a colour space uses sparse matrix encoding it is useful for the internal encoding to use a fixed block 
size determined by the number of samples associated with the colour space. 
NOTE 
One method of internally encoding Sparse Matrices within a CMM adjusts the index and data padding to 
allow the number of matrix entries to vary without the size of the encoded data block size changing. The block size 
therefore determines a fixed upper limit to the number of entries that can be encoded. 
When fixed block size padding is used, the maximum number of matrix entries (M) that can be encoded 
for each of the sparse matrix encodings is determined by the fixed data block size (B) used to store the 
sparse matrix, the number of rows (R) and the byte size (S) of a matrix entry data value as shown in 
Formula (1): 
M = floor ((B – 8 – 2*R – (S − 1)]/(S + 2))  
(1) 
When fixed block size padding is used for each of the sparse matrix encodings in Table 1 to Table 4 the 
offset of the matrix entry data array (O) is determined by the number of rows (R) and the maximum 
number of matrix entries (M), as well as the byte size (S) of a matrix entry data value as shown in Formula 
(2): 
O = floor ((8 + 2*R + 2*M + (S − 1))/S) *S 
(2) 
4.2.7 sparseMatrixEncodingType 
When encoding sparse matrices the exact data encoding type used shall be specified using a 
sparseMatrixEncodingType parameter. Where used, values for a sparseMatrixEncodingType parameter 
shall be encoded as defined in Table 5. 
Table 5 — sparseMatrixEncodingType selection of sparse matrix encoding in SparseMatrixLut 
sparseMatrixEncodingType 
Sparse matrix encoding 

sparsematrixUInt8 

sparseMatrixUInt16 

sparseMatrixFloat16 

sparseMatrixFloat32 
4.2.8 spectralRange 
The spectralRange data type shall be used to specify spectral ranges. This data type shall be made up of 
two float16Number values and a uInt16Number value that define the starting wavelength, ending 
wavelength and total number of steps in the range. The encoding of a spectralRange data type is shown 
in Table 6. 
Table 6 — spectralRange encoding 
Byte 
position 
Field length 
(bytes) 
Field contents 
Encoded as… 
0 to 1 

Start wavelength 
float16Number 
2 to 3 

End wavelength 
float16Number 
4 to 5 

Steps in wavelength range 
uInt16Number

4.2.9 tintArray 
A tintArray defines the relationship between a single input value (tint) and multiple output values. A 
tintArray is used by both the multiprocessing element tintArrayElement (11.2.14) as well as the 
namedColorStructure (12.2.5). Any of the numeric array types (e.g. uInt8ArrayType) are permitted in a 
tintArray. The relationship between N tints (each made up of M samples per tint) in a tintArray is depicted 
in Table 7. 
Table 7 — tintArray sample index assignments 
Tint index 
Sample 1 
Sample 2 
... 
Sample M‐1 
Sample M 

... 
M‐2 
M‐1 

M 
M+1 
... 
2M‐2 
2M‐1 
... 
... 
... 
... 
... 
... 
N‐2 
(N‐2)M 
(N‐2)M+1 
... 
(N‐1)M‐2 
(N‐1)M‐1 
N‐1 
(N‐1)M 
(N‐1)M+1 
... 
NM‐2 
NM‐1 
A tint array shall have N × M entries in the array. 
NOTE 
Assignment of tint values ranging from 0,0 to 1,0 to tint indices can vary and is specific to the use case 
in which a tint array is used. 
4.2.10 valueEncodingType 
When encoding values in sampled curves and colour lookup tables (CLUTs) the exact data encoding type 
used shall be specified using a valueEncodingType parameter. Values for a valueEncodingType parameter 
shall be as defined in Table 8. Encoded values for the float32Number and float16Number types shall 
represent the actual encoding number. Encoded values for the uInt16Number and uInt8Number types 
shall represent an encoding between the range of 0,0 to 1,0. 
Table 8 — valueEncodingType values 
valueType 
value Encoding 

float32Number 

float16Number 

uInt16Number 

uInt8Number 
Values for a valueEncodingType may be encoded as either a uInt16Number or a uInt32Number. 
4.2.11 verticalNumber 
A verticalNumber corresponds to the vertical relative position of a viewing field for directional 
transformations. For example, the viewing field of a display represents the physical limits of the display. 
A verticalNumber shall be encoded as a floating point number that is provided as input to a 
multiProcessElementsType 
in 
any 
of 
the 
directional 
function 
tags 
(directionalAToB0Tag, 
directionalAToB1Tag, 
directionalAToB2Tag, 
directionalAToB3Tag, 
directionalBToA0Tag, 
directionalBToA1Tag, 
directionalBToA2Tag, 
directionalBToA3Tag, 
directionalBToD0Tag, 
directionalBToD1Tag, 
directionalBToD2Tag, 
directionalBToD3Tag, 
directionalDToB0Tag, 
directionalDToB1Tag, directionalDToB2Tag, directionalDToB3Tag). 
The verticalNumber encoding range shall be from −1,0 to 1,0 with −1,0 representing the topmost position, 
0,0 representing the center and 1,0 representing the bottommost position.

4.2.12 zenithNumber 
A zenithNumber can be used to specify to a zenith angle θ for BRDF and directional transformations or 
to define geometry of measurement. It shall be encoded as a floating point number that is provided as 
input to a multiProcessElementsType in any of the BRDF function tags (brdfAToB0Tag, brdfAToB1Tag, 
brdfAToB2Tag, 
brdfAToB3Tag, 
brdfBToA0Tag, 
brdfBToA1Tag, 
brdfBToA2Tag, 
brdfBToA3Tag, 
brdfBToD0Tag, brdfBToD1Tag, brdfBToD2Tag, brdfBToD3Tag, brdfDToB0Tag, brdfDToB1Tag, 
brdfDToB2Tag, brdfDToB3Tag, directionalAToB0Tag, directionalAToB1Tag, directionalAToB2Tag, 
directionalAToB3Tag, 
directionalBToA0Tag, 
directionalBToA1Tag, 
directionalBToA2Tag, 
directionalBToA3Tag, 
directionalBToD0Tag, 
directionalBToD1Tag, 
directionalBToD2Tag, 
directionalBToD3Tag, 
directionaDToB0Tag, 
directionalDToB1Tag, 
directionalDToB2Tag, 
directionalDToB3Tag). 
The zenithNumber encoding range shall be from 0,0 to 1,0, with 0,0 representing 0,0 degrees and 
1,0 representing 90,0 degrees. Figure 2 shows the zenith angle in relation to the normal and azimuth 
angles. 
 
Key 
a 
surface normal 
b 
lighting/viewer 
c 
zenith angle 
d 
azimuth angle 
Figure 2 — Normal, zenith and azimuth angles