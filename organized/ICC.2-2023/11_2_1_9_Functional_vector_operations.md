# 11.2.1.9 Functional vector operations

A functional vector operation (optionally) takes one or two vector arguments off the evaluation stack and 
places onto the evaluation stack a single vector result. The Size parameter specifies the last index of a 
vector to use with zero‐based indexing. The encoding of a function vector operation encoding is shown 
in Table 101 with descriptions of the function operation signatures shown in Table 102. 
Table 101 — Functional vector operation encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

Operation signature 
  
4…5 

Zero based last index of vector selector (S) 
uInt16Number 
6…7 

Reserved, shall be 0 
  
Table 102 — Functional vector operations by signature 
Operation 
signature 
Stack 
arguments 
Operator definition 
Stack 
results 
‘noop’ (6e6f6f70h) 
None 
Performs no operation (S shall be zero) 
None 
‘scnt’ (73636e74h) 
X1 … XN 
Stack size count (S shall be zero) 
X1 … XN N 
'pi  ' (70692020h) 
None 
Mathematical value  (S shall be zero) 
 
‘+INF’ (2b494e46h) 
None 
Floating point value for positive infinity (S shall be zero) 
+INF 
‘‐INF’ (2d494e46h) 
None 
Floating point value for negative infinity (S shall be zero) 
‐INF 
‘NaN '(4e614e20h) 
None 
Floating point value for “Not a Number” (S shall be zero) 
NaN

Operation 
signature 
Stack 
arguments 
Operator definition 
Stack 
results 
'add ' (61646420h) 
X0 … XS Y0…YS 
Zi = Xi + Yi (for i=0…S) 
Z0 … ZS 
'sub ' (73756220h) 
X0… XS Y0…YS 
Zi = Xi ‐ Yi (for i=0…S) 
Z0… ZS 
'mul ' (6d756c20h) 
X0… XS Y0…YS 
Zi = Xi * Yi (for i=0…S) 
Z0… ZS 
'div ’ (64697620h) 
X0… XS Y0…YS 
Zi = Xi / Yi (for i=0….S) 
Z0… ZS 
'mod ’ (6d6f6420h) 
X0… XS Y0…YS 
Zi = Xi ‐ trunc(Xi / Yi)* Yi 
(for i=0….S) 
Z0… ZS 
'pow ' (706f7720h) 
X0… XS Y0…YS 

iY
i
i
Z
X
 (for i=0…S) 
Z0… ZS 
‘gama’ (67616d61h) 
X0… XS Y 

Y
i
i
Z
X
 (for i=0…S) 
Z0… ZS 
‘sadd’ (73616464h) 
X0… XS Y 


i
i
Z
X
Y  (for i=0…S) 
Z0… ZS 
'ssub' (73737562h) 
X0… XS Y 
Zi = Xi ‐ Y (for i=0…S) 
Z0… ZS 
‘smul’ (736d756ch) 
X0… XS Y 

*
i
i
Z
X
Y  (for i=0…S) 
Z0… ZS 
'sdiv’ (73646976h) 
X0… XS Y 
Zi = Xi / Y (for i=0….S) 
Z0… ZS 
‘sq  ‘ (73712020h) 
X0… XS 
Zi = Xi * Xi (for i=0…S) 
Z0… ZS 
'sqrt' (73717274h) 
X0… XS 

i
i
Z
X
 (for i=0…S) 
Z0… ZS 
‘cb  ‘ (63622020h) 
X0… XS 
Zi = Xi * Xi * Xi (for i=0…S) 
Z0… ZS 
'cbrt' (63627274h) 
X0… XS 
3
i
i
Z
X
 (for i=0…S) 
Z0… ZS 
'abs ' (61627320h) 
X0… XS 
If (Xi < 0,0) 
Zi = ‐ Xi 
Else 
Zi = Xi 
(for i=0…S) 
Z0… ZS 
‘neg ‘ (6e656720h) 
X0… XS 
Zi = ‐ Xi (for i=0…S) 
Z0… ZS 
‘rond‘ (726f6e64h) 
X0… XS 
If (Xi < 0,0) 
Zi = trunc(Xi – 0,5) 
Else 
Zi = trunc(Xi + 0,5) 
(for i=0…S) 
Z0… ZS 
‘flor‘ (666c6f72h) 
X0… XS 
Zi = floor(Xi) (for i=0…S) 
Z0… ZS 
‘ceil‘ (6365696ch) 
X0… XS 
Zi = ceil(Xi) (for i=0…S) 
Z0… ZS 
‘trnc‘ (74726e63h) 
X0… XS 
Zi = trunc(Xi) (for i=0…S) 
Z0… ZS 
‘sign‘ ( 7369676eh) 
X0… XS 
If (Xi < 0,0) 
Zi = ‐ 1 
Else If (Xi > 0,0) 
Zi = ‐1 
Else 
Zi = 0 
(for i=0…S) 
Z0… ZS

Operation 
signature 
Stack 
arguments 
Operator definition 
Stack 
results 
'exp ' (65787020h) 
X0… XS 

i
X
i
Z
e
 (for i=0…S) 
Z0… ZS 
'log ' (6c6f6720h) 
X0… XS 
Zi = log(Xi) (for i=0…S) 
Z0… ZS 
'ln  ' (6c6e2020h) 
X0… XS 
Zi = ln(Xi) (for i=0…S) 
Z0… ZS 
'not ' (6e6f7420h) 
X0… XS 
If (Xi <0.5i) 
Zi = 1,0 
Else 
Zi = 0,0 
(for i=0…S) 
Z0… ZS 
'sin ' (73696e20h) 
X0… XS 
Zi = sin(Xi) (for i=0…S) 
NOTE   X is in radians 
Z0… ZS 
'cos ' (636f7320h) 
X0… XS 
Zi = cos(Xi) (for i=0…S) 
NOTE   X is in radians 
Z0… ZS 
'tan ' (74616e20h) 
X0… XS 
Zi = tan(Xi) (for i=0…S) 
NOTE   X is in radians 
Z0… ZS 
'asin' (6173696eh) 
X0… XS 





sin
i
i
Z
X
 (for i=0…S) 
NOTE   result is in radians 
Z0… ZS 
'acos' (61636f73h) 
X0… XS 





cos
i
i
Z
X
 (for i=0…S) 
NOTE   result is in radians 
Z0… ZS 
'atan' (6174616eh) 
X0… XS 





tan
i
i
Z
X
 (for i=0…S) 
NOTE   result is in radians 
Z0… ZS 
'atn2' (61746e32h) 
X0… XS Y0…YS 








tan
i
i
i
Y
Z
X
 (for i=0…S) 
NOTE   result is in radians 
 
Z0… ZS 
'ctop' (63746f70h) 
X0… XS Y0…YS 











tan
i
i
i
i
i
i
R
X
Y
Y
A
X
 
(for i=0…S) 
NOTE   resulting Ai in degrees ranging from 0 to 360 
R0… RS 
A0…AS

Operation 
signature 
Stack 
arguments 
Operator definition 
Stack 
results 
'ptoc' (70746f63h) 
R0… RS A0…AS 
















cos

sin

i
i
i
s
i
i
X
R
A
Y
R
A
 
(for i=0…S) 
NOTE   Ai in degrees ranging from 0 to 360 
X0… XS 
Y0…YS 
‘rnum’ (726e756dh) 
X0 … Xs 
Checks for real numbers 
If (Xi=+INF or 
Xi=‐INF or 
Xi=NaN) 
Zi = 0,0 
Else 
Zi = 1,0 
Z0… ZS 
'lt  ' (6c742020h) 
X0… XS Y0…YS 
If (Xi < Yi) 
Zi = 1,0 
Else 
Zi = 0,0 
(for i=0…S) 
Z0… ZS 
'le ' (6c652020h) 
X0… XS Y0…YS 
If (Xi ≤ Yi) 
Zi = 1,0 
Else 
Zi = 0,0 
(for i=0…S) 
Z0… ZS 
'eq  ' (65712020h) 
X0… XS Y0…YS 
If (Xi = Yi) 
Zi = 1,0 
Else 
Zi = 0,0 
(for i=0…S) 
NOTE   Differences in encoding might result in Z=0,0. Use 
‘near’ to account for such differences 
Z0… ZS 
'near' (6e656172h) 
X0… XS Y0…YS 
If (Yi ‐ξ ≤ Xi and Xi ≤ Yi + ξ) 
Zi = 1,0 
Else 
Zi = 0,0 
(for i=0…S) 
NOTE   ξ = 1x10−8 to allow for small differences in 
floating point encoding. 
Z0… ZS 
'ge  ' (67652020h) 
X0… XS Y0…YS 
If (Xi ≥ Yi) 
Z0… ZS

Operation 
signature 
Stack 
arguments 
Operator definition 
Stack 
results 
Zi = 1,0
Else 
Zi = 0,0 
(for i=0…S) 
'gt  ' (67742020h) 
X0… XS Y0…YS 
If (Xi > Yi) 
Zi = 1,0 
Else 
Zi = 0,0 
(for i=0…S) 
Z0… ZS 
'vmin' (766d696eh) 
X0 … XS Y0…YS 
Zi = min(Xi , Yi) (for i=0…S) 
Z0 … ZS 
'vmax' (766d6178h) 
X0 … XS Y0…YS 
Zi = max(Xi , Yi) (for i=0…S) 
Z0 … ZS 
'vand' (76616e64h) 
X0 … XS Y0…YS 
if (Xi ≥ 0,5 and Yi ≥ 0,5) 
Zi = 1,0 
Else 
Zi = 0 
(for i=0…S) 
Z0 … ZS 
'vxor' (76786f72h) 
X0 … XS Y0…YS 
if ((Xi ≥ 0,5 and Yi < 0,5) or  
     (Xi < 0,5 and Yi ≥ 0,5)) 
Zi =1,0 
Else 
Zi =0 
(for i=0…S) 
Z0 … ZS 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
'vor ' (766f7220h) 
X0 … XS Y0…YS 
if (Xi ≥ 0,5 or Yi ≥ 0,5) 
Z0 … ZS

Operation 
signature 
Stack 
arguments 
Operator definition 
Stack 
results 
Zi =1,0
Else 
Zi =0 
(for i=0…S) 
‘tLab’ (744c6162h) 
X0…XS Y0 … YS 
Z0 … ZS 

























i
i
i
i
i
i
i
i
L
f Y
a
f X
f Y
b
f Y
f Z
 
(for i=0…S) 
Where: 



































                   when 

( )

    when 

t
t
f t
t
t
 
NOTE   Xi, Yi, Zi represent normalized values. 
L0…LS a0 … 
aS b0…bS 
‘tXYZ’ (7458595ah) 
L0…LS a0 … aS 
b0…bS 






























i
i
i
i
i
i
i
i
L
Y
f
L
a
X
f
L
b
Z
f
 
(for i=0…S) 
where: 


























                   when 

   when 

t
t
f
t
t
t
 
NOTE   Xi, Yi, Zi represent normalized values. 
X0…XS Y0 … 
YS Z0 … ZS 
‘fJab’ (664a6061h) 
J0…JS a0 … aS 
b0…bS 
See Annex C. 
X0…XS Y0 … 
YS Z0 … ZS 
‘tJab’ (744a6061h) 
X0…XS Y0 … YS 
Z0 … ZS 
See Annex C. 
J0…JS a0 … aS 
b0…bS 
NOTE 
The last element listed in the argument stack is the first item in the evaluation stack.