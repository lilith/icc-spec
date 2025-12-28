# 22.23 Reserved, must be set to 0

16+20..end  
 
Curve Definition 
calculatorElement 
 
The output value for an input shall be the result of applying a sampled lookup table that is populated 
using the associated calculatorElement. The first element of the populated lookup table shall be 
associated with the starting input range value of the curve (S).  The last element of the populated lookup 
table shall be associated with the ending input range value of the curve (E). 
The number of entries in the populated lookup table for the curve should be determined by the 
recommended number of entry values (R).  The value for R shall be greater than or equal to 2. 
Input values for each intermediate entry in the populated lookup table shall be associated with a linear 
sampling of the values between (S) and (E). 
The lookup extension type (L) defines how to determine output values for input values that are less than 
(S) or greater than (E). 
If the lookup extension type (L) is zero (0) then clipping shall be performed by using the value of the first 
entry if the input value is less than (S) or using the value of the last entry if the input value is greater than 
(E). 
If the lookup extension type (L) is one (1) then linear extrapolation shall be used. If the input value is less 
than (S) then the output shall be determined by the corresponding output value of a line defined by the 
first and second data entries (and their corresponding input values). If the input value is greater than (E) 
then the output value shall be determined by the corresponding output value of a line defined by the last 
two data entries (and their corresponding input values). 
The encoding of the calculatorElement data as defined by section 11.2.1. 
The embedded calculatorElement shall use one input channel and one output channel. 
11.2.2.4 segmentedCurve 
A segmentedCurve is stored using one or more curve segments, with break‐points specified between 
curve segments. The first curve segment always starts at −∞, and the last curve segment always ends at 
+∞. The ϐirst and last curve segments shall be speciϐied in terms of a formula, whereas the other segments 
shall be specified either in terms of a formula, or by a sampled curve.

If a curve has a single curve segment, no break‐points shall be specified, and the curve shall be specified 
in terms of a formula. 
If a curve has more than one curve segment, break‐points shall be specified between curve segments. If 
there are n segments, n−1 break‐points are specified. The encoding for such a curve is shown in Table 109. 
 
Table 109 — segmentedCurve encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘curf’ (63757266h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Number of segment(s) (N) 
uInt16Number 
10..11 

Reserved, shall be 0 
  
12..4N+7 
4 × (N‐1) 
N‐1 Break‐Points 
float32Number[…] 
4N+8..end 
  
Segments 1 to N 
  
Break‐points separate two curve segments. The first curve segment is defined between −∞ and break‐
point 1 (included). The kth curve segment (k in the range 2 to N−1) is deϐined between the break‐point 
k−1 (not included) and the break‐point k (included). The Nth curve‐segment is defined between break‐
point N−1 (not included) and +∞. Curve segments that are speciϐied in terms of a formula shall be 
encoded as shown in Table 110. 
Table 110 — Curve segments encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘parf’ (70617266h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..9 

Encoded value of the function type 
uInt16Number 
10..11 

Reserved, shall be 0 
  
12..end 
See Table 111 
Parameters (see Table 111) 
float32Number[…] 
The encoding for the function type field and the parameters is shown in Table 111. 
Table 111 — Formula curve segments function encoding 
Field length 
(bytes) 
Function type 
Encoded value 
Parameters 

Y = (a * X + b)γ + c 
0000h 
γ, a, b, c 

Y = a * log (b * X γ + c) + d 
0001h 
γ, a, b, c, d 

Y = a * b(c*X+d) + e 
0002h 
a, b, c, d, e 

Y = a * (b * X + c)γ + d 
0003h 
γ, a, b, c, d 

ܻൌܽ∗݈݊ሺ݀∗ܺെܾሻ൅ܿ 
0004h 
γ a, b, c, d 

ܻൌ݁∗݁ݔ݌ሺሺ݀∗ܺെܿሻܽ
⁄ ሻ൅ܾ 
0005h 
γ, a, b, c, d, e 

ܻൌ݀∗ቆ݉ܽݔሾሺ݁∗ܺെܽሻ, 0ሿ
ܾെܿ∗ܺ
ቇ
ன
 
0006h 
ω, γ, a, b, c, d, e 

ܻൌ݀∗൬ܽ൅ܾ∗ܺ
1 ൅ܿ∗ܺ൰
ன
 
0007h 
ω, γ, a, b, c, d 
NOTE 
ISO 15076‐1 does not include definition for a curve segment function encodings of 0003h through 
0007h.

The functional inputs and outputs are defined over the values that can be represented as float32Number. 
The curve‐segment shall be defined to result in float32Number values for the entire curve‐segment. 
Curve segments that are specified as sampled curves shall be encoded as shown in Table 112. 
Table 112 — Sampled curve segment encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘samf’ (73616D66h) type signature 
  
4..7 

Reserved, shall be 0 
  
8..11 

Count (N) specifying the number of entries that 
follow 
uInt32Number 
12..end 
4 × N 
Curve entries 
float32Number[…] 
The count (N) shall be greater than or equal to 1. 
The curve samples shall be equally‐spaced within the segment, and shall include one break‐point, as 
previously described. If the sampled curve represents the curve‐segment between break‐point 
k (BPk) and break‐point k+1 (BP, k+1), the jth sample (j ∈ [1, N]) shall correspond to the input value 
BP, k + j (BP, k+1 − BP, k) / N. Thus BP, k is excluded. 
NOTE 
The first point used for interpolation of a sampled curve segment is not directly stored in a sampled 
curve segment.