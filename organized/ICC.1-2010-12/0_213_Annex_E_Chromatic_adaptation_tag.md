# 0.213 Annex E Chromatic adaptation tag

Annex E 
(informative) 
 
Chromatic adaptation tag 
E.1 General 
This annex describes the derivation and use of the Chromatic Adaptation Tag in more detail. The first part 
recommends a chromatic adaptation transform (CAT) for general use. The second part provides a 
mathematical description of this recommended CAT. The last part provides basic guidelines and instructions 
for possible use of the Chromatic Adaptation Tag.  
The chromatic adaptation tag is required in order to allow measurement values relative to adopted white 
chromaticities different from the PCS adopted white to be calculated from the profile data. Such values are not 
needed in the normal application of ICC colour management (see 6.3.1). Also, the chromatic adaptation tag 
may not apply to the perceptual intent (see D.7.3). 
Actual adopted white relative measurement values may be useful for comparison, and to allow users (or 
software) to deal with chromatic adaptation directly (for example, to ensure the same CAT method is used in 
going from source to output). There are several possibilities when using the chromatic adaptation tag for this 
purpose. 
E.2 Calculating the chromatic adaptation matrix 
The ICC profile format specification allows the use of different linear (matrix-based) CATs. This flexibility 
allows profile creators to select the most appropriate CAT for their applications. Criteria for selection include 
visual performance, the gamut of the image as transformed to the PCS, and other considerations. However, 
the use of different CATs will produce different results, which may be undesirable. Therefore, it is 
recommended that the linear Bradford CAT be used when there is no reason to use a different CAT. The 
linear Bradford CAT has been widely implemented in the digital imaging industry, with demonstrated excellent 
visual performance. If a profile creator decides to use a CAT other than linear Bradford, they should do so only 
to address specific known issues, recognizing that the resulting profile will most likely produce different results 
than profiles from other sources.  
A chromatic adaptation matrix for a linear CAT is a combination of three separate conversions: 
a) 
conversion of source nCIEXYZ values to cone response values; 
b) 
adjustment of the cone response values for an observer’s chromatic adaptation; 
c) 
conversion of the adjusted cone response values back to nCIEXYZ values. 
Equations (E.1) and (E.2) show how these conversions are used to produce the matrix. 
E.3 Linearized Bradford transformation 
When full adaptation is assumed and a negligible non-linearity in the blue channel is omitted, the Bradford 
transformation becomes a variant of a cone-space transform. The cone response values can be found through 
the matrix equation given in Equation (E.1).

BFD
0,895 1
0,266 4
0,1614
0,750 2
1,713 5
0,036 7
0,038 9
0,068 5
1,029 6
X
X
Y
M
Y
Z
Z
ρ
γ
β
−
⎡⎤
⎡
⎤⎡
⎤
⎡
⎤
⎢⎥
⎢
⎥⎢
⎥
⎢
⎥
= −
=
⎢⎥
⎢
⎥⎢
⎥
⎢
⎥
−
⎣⎦
⎣
⎦⎣
⎦
⎣
⎦
 
(E.1) 
The calculation of corresponding (visually equivalent) nCIEXYZ values between two white points is achieved 
by applying a chromatic adaptation matrix which can be derived as follows: 
PCS
SRC

PCS
adapt
BFD
BFD
SRC
PCS
SRC

M
M
M
ρ
ρ
γ
γ
β
β
−
⎡
⎤
⎛
⎞
⎢
⎥
⎜
⎟
⎢
⎥
⎝
⎠
⎢
⎥
⎛
⎞
⎢
=
⎜
⎟
⎢
⎥
⎝
⎠
⎢
⎥
⎛
⎞
⎢
⎥
⎜
⎟
⎢
⎥
⎝
⎠
⎣
⎦
⎥
 
(E.2) 
where 
SRC
NAW
SRC
BFD
NAW
NAW
SRC
X
M
Y
Z
ρ
γ
β
⎡
⎤
⎡
⎤
⎢
⎥
⎢
⎥
=
⎢
⎥
⎢
⎥
⎣
⎦
⎣
⎦
 
(E.3) 
PCS
W
PCS
BFD
W
W
PCS
X
M
Y
Z
ρ
γ
β
⎡
⎤
⎡
⎤
⎢
⎥
⎢
⎥
=
⎢
⎥
⎢
⎥
⎣
⎦
⎣
⎦
 
(E.4) 
XW, YW, ZW are the nCIEXYZ values of the PCS adopted white and XNAW, YNAW, ZNAW are the nCIEXYZ 
values of the actual adopted white. 
E.4 Possible uses of the chromatic adaptation matrix 
The application of the chromaticAdaptationTag is under active study by the ICC. The chromaticAdaptationTag 
may not apply to the perceptual intent (see D.7.3). The user may look at the set of profiles to determine what 
adjustments can be made. There are several possibilities as follows. 
⎯ No profile has the chromaticAdaptationTag. No action can be taken. 
⎯ All profiles have the chromaticAdaptationTag. If the same method is used, no action should be taken. If 
different methods are used, the user may choose to undo them first before using a consistent method of 
their choice. 
⎯ Only one profile has the chromaticAdaptationTag. Processing is implementation dependent. 
Here is a step by step example of how to do the adjustments if the colour transformation is created from two 
RGB Display profiles containing the chromaticAdaptationTag. 
a) 
Step 1: Determine if the two methods are the same. If the two matrices are identical, the chromatic 
adaptation methods are the same. If the matrices are different, the methods could still be the same while 
the actual viewing illuminants are different. One easy way to test this is: if M1 and M2 represent the 
chromatic adaptation matrices from profile 1 and 2 respectively, it can be proven that chromatic 
adaptation algorithms are the same if the following matrix equation holds true: 
M1 × M2 == M2 × M1 
NOTE 
This conclusion is only correct so long as the diagonal coefficients of the matrices are all different, as is 
normally the case). Stop here if two algorithms are the same.

b) 
Step 2: Determine the actual adopted white for profile 1. This can be achieved by applying the inverse 
chromatic adaptation matrix to the nCIEXYZ values of the PCS adopted white. 
c) 
Step 3: Invert the red, green, and blue values stored in the colorant tags to the actual values. This is 
accomplished by applying the inverse of the chromatic adaptation matrix for each colorant. 
d) 
Step 4: Calculate the new chromatic adaptation matrix. Although you may your use your favourite cone 
response matrix it is recommended that you use the Bradford Transform defined in E.3. 
e) 
Step 5: Generate new PCS adopted white relative colorant values for red, green, and blue by applying 
the matrix calculated in step 4 to colorant values in the device illuminant derived in step 3. 
f) 
Step 6: Repeat steps 2 to 5 for profile 2. 
For profiles with LUT tags, the adjustments can be made after the values are converted into the PCS by 
adding an extra processing step of undoing and redoing the chromatic adaptation.

Annex F 
(normative) 
 
Profile computational models 
F.1 Inversion of one dimensional curves 
A one-dimensional non-constant curve y = f(x), defined in its domain [x0,xn], is invertible if the curve is 
monotonically increasing or monotonically decreasing over the entire domain. The inverse is obtained by 
interchanging the coordinate values (x, y). However, two special cases have to be discussed explicitly: 
a) 
If in a subdomain the original curve is flat and the end point of the subdomain is different from 1, 
i.e. [x1, x2] is mapped to y1 and x2 < xn, the corresponding inverse value for y1 is given by the highest x 
value with which y1 can be obtained. If, however, in a subdomain the original curve is flat and the end 
point of the subdomain is xn, i.e. [x1, xn] is mapped to y1, the corresponding inverse value for y1 is given 
by the lowest x value with which y1 can be obtained. 
b) 
If for the one-dimensional curve there is no x value that maps to a y value in the domain of the inverse 
function, the closest y value in the range of the original curve is looked for and the corresponding x value 
is considered to be the inverse for the given y value. 
F.2 grayTRCTag 
The mathematical model represented by the data in a grayTRCTag is: 
connection = grayTRC[device] 
(F.1) 
This represents a simple tone reproduction curve adequate for most monochrome input devices. The 
connection values in this equation should represent the achromatic channel of the PCS in the range of 0 to 1,0 
where 0 represents black and 1,0 represents white. Multiplying the normalized TRC value between 0 and 1,0 
by the PCSXYZ or PCSLAB values of the PCS white point derives the PCSXYZ or PCSLAB value. If the 
inverse of this is desired, then Equation (F.2) is used: 
device = grayTRC−1 [connection] 
(F.2) 
where grayTRC−1 indicates the inverse function of the grayTRC function. 
If the grayTRC function is not invertible the behaviour of the grayTRC−1 function is undefined. If the one-
dimensional curve is constant, the curve cannot be inverted. 
NOTE 1 
The grayTRCTag is usually derived from the luminance channel of the PCS (either PCSXYZ Y or PCSLAB L*). 
F.3 Three-component matrix-based profiles 
This model describes transformation from device colour space to PCS. The transformation is based on three 
non-interdependent per-channel tone reproduction curves to convert between non-linear and linear RGB 
values and a 3 × 3 matrix to convert between linear RGB values and relative XYZ values. The mathematical 
model represented by this data is: 
r
r
linear
redTRC device
=
⎡
⎤
⎣
⎦ 
(F.3)

g⎤⎦
b ⎤⎦
⎥
⎥
g
linear
greenTRC device
⎡
=
⎣
 
(F.4) 
b
linear
blueTRC device
=
⎡⎣
 
(F.5) 
X
X
X
X
Y
Y
Y
Y
Z
Z
Z
Z
connection
redMatrixColumn
greenMatrixColumn
blueMatrixColumn
connection
redMatrixColumn
greenMatrixColumn
blueMatrixColumn
connection
redMatrixColumn
greenMatrixColumn
blueMatrixColumn
⎡
⎤
⎡
⎤
⎢
⎥
⎢
=
⎢
⎥
⎢
⎣
⎦
⎣
r
g
b
linear
linear
linear
⎡
⎤
⎢
⎥
⎢
⎥
⎢
⎥
⎦
⎣
⎦
  
(F.6) 
This represents a simple linearization followed by a linear mixing model. The three tone reproduction curves 
linearize the raw values with respect to the luminance (Y) dimension of the PCSXYZ encoding of the PCS. 
The 3 × 3 matrix converts these linearized values into XYZ values which can then be encoded into PCSXYZ 
PCS values as specified in 6.3.4. The inverse model is given by the following equations: 

r
X
X
X
g
Y
Y
Y
Z
Z
Z
b
linear
redMatrixColumn
greenMatrixColumn
blueMatrixColumn
conne
linear
redMatrixColumn
greenMatrixColumn
blueMatrixColumn
redMatrixColumn
greenMatrixColumn
blueMatrixColumn
linear
−
⎡
⎤
⎡
⎤
⎢
⎥
⎢
⎥
=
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
X
Y
Z
ction
connection
connection
⎡
⎤
⎢
⎥
⎢
⎥
⎣
⎦
 
(F7) 
r
for linear
0,
<
 
 
(F.8) 

r
device
redTRC

−
=
⎡⎤
⎣⎦
r
for 0
linear
1,
u
u
 
 
(F.9) 

r
device
redTRC
linear
−
=
⎡⎣
r ⎤⎦
r
for linear
1,  
>
 
 
(F.10) 

r
 device =redTRC

−⎡⎤
⎣⎦
g
for linear
0,
<
 

g
device
greenTRC

−
=
⎡⎤
⎣⎦ 
(F.11) 
g
for 0
linear
1,
u
u
 

g
device
greenTRC
linear
−
g
⎡
⎤
=
⎣
⎦ 
(F.12) 
g
for linear
1,  
>
 

g
 device
greenTRC

−
=
⎡⎤
⎣⎦ 
(F.13) 
b
for linear
0,
<
 

b
device
blueTRC

−
=
⎡⎤
⎣⎦ 
(F.14) 
b
for 0
linear
1,
u
u
 

b
device
blueTRC
linear
−
=
b
⎡
⎤
⎣
⎦ 
(F.15) 
b
for linear
1,  
>
 

b
 device
blueTRC

−
=
⎡⎤
⎣⎦ 
(F.16) 
where redTRC−1, greenTRC−1, and blueTRC−1 indicate the inverse functions of the redTRC greenTRC and 
blueTRC functions respectively. 
If the redTRC, greenTRC, or blueTRC function is not invertible the behaviour of the corresponding redTRC−1, 
greenTRC−1, and blueTRC−1 function is undefined. If a one-dimensional curve is constant, the curve cannot 
be inverted. 
Only the PCSXYZ encoding can be used with matrix/TRC models. This profile may be used for any device 
which has a three-component colour space suitably related to XYZ by this model. An AToB0Tag is required to 
be included if the PCSLAB encoding is to be used. 
NOTE 
A three-component Matrix-based model can alternatively be represented in a lutAToBType tag with M curves, 
a matrix with zero offsets, and identity B curves. While the M curves are set to the corresponding TRC curves, matrix 
values from the three-component Matrix-based model need to be scaled by (32 768/65 535) before being stored in the 
lutAToBType matrix in order to produce equivalent PCS values. (32 768/65 535) represents the encoding factor for the 
PCS PCSXYZ encoding.

Annex G 
(informative) 
 
Tables of required tags and tag list 
Tables G.1 to G.13 summarize the required tags for each profile type and provide a complete listing of all 
currently registered tags. 
Table G.1 — N-component LUT-based Input profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
AToB0Tag 
Device to PCS: 8-bit or 16-bit data 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
Table G.2 — Three-component matrix-based Input profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
redMatrixColumnTag 
The first column in the matrix used in matrix/TRC transforms. (This 
column is combined with the linear red channel during the matrix 
multiplication) 
greenMatrixColumnTag 
The second column in the matrix used in matrix/TRC transforms. 
(This column is combined with the linear green channel during the 
matrix multiplication.) 
blueMatrixColumnTag 
The third column in the matrix used in matrix/TRC transforms. (This 
column is combined with the linear blue channel during the matrix 
multiplication.) 
redTRCTag 
Red channel tone reproduction curve 
greenTRCTag 
Green channel tone reproduction curve 
blueTRCTag 
Blue channel tone reproduction curve 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
NOTE 
Only the PCSXYZ encoding can be used with matrix/TRC models.