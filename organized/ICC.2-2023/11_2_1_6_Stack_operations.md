# 11.2.1.6 Stack operations

A stack operation is used to manipulate multiple elements of the evaluation stack directly. The encoding 
of a stack operation is shown in Table 95 with descriptions of the stack operation signatures shown in 
Table 96. 
Table 95 — Stack operation encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

Operation signature 
  
4…5 

Zero based index of last element (number of 
extra elements) selector S 
uInt16Number 
6…7 

Number of extra times selector T 
uInt16Number 
Table 96 — Stack operations by signature 
Operation signature 
Stack 
arguments 
Operator definition 
Stack results 
'copy' (636f7079h) 
A0 … AS 
Duplicate top S+1 elements T+1 
times (stack results shown for T=0) 
A0 … AS A0 … AS 
'rotl' (726f746ch) 
A0 … AS 
Rotate left top S+1 elements T+1 
positions on stack (stack results 
shown for T=0) 
A1 … AS A0 
'rotr' (726f7472h) 
A0 … AS 
Rotate right top S+1 elements T+1 
positions on stack (stack results 
shown for T=0) 
AS A0 … AS‐1 
'posd' (706f7364h) 
AS … A0 
Duplicate the element at the Sth 
position from top of stack T+1 times 
(stack results shown for T=0) 
AS … A0 AS

‘flip’ (666c6970h) 
A0 … AS+1 
Reverse the top S+2 elements on the 
stack (T shall be zero) 
As+1 … A0 
‘pop ‘ (706f7020h) 
A0 … AS 
Remove top S+1 elements on the 
stack (T shall be zero) 
  
NOTE 
In the above table the last element listed is the first item in the evaluation stack.