# 11.2.1.8 Sequence functional operations

The sequence functional operations take two or more arguments off the evaluation stack and place onto 
the evaluation stack a single value that represents the result. The Size parameter specifies how many 
more than two arguments to use. The encoding of a sequence function vector operation encoding is 
shown in Table 99 with descriptions of the function operation signatures shown in Table 100. 
Table 99 — Sequence functional operation encoding

Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

Operation signature 
  
4…5 

Additional Size (S) 
uInt16Number 
6…7 

Reserved, shall be 0 
  
Table 100 — Variable length functional operations by signature 
Operation signature 
Stack arguments 
Operator definition 
Stack results 
'sum ' (73756d20h) 
X0 …XS+1 
Z = X0 + … + XS+1 
Z 
‘prod' (70726f64h) 
X0 … XS+1 
Z = X0 * … * XS+1 
Z 
'min ' (6d696e20h) 
X0 …XS+1 
Z is minimum of X0 through XS+1 
Z 
'max ' (6d617820h) 
X0 …XS+1 
Z is maximum of X0 through XS+1 
Z 
'and ‘ (616e6420h) 
X0 …XS+1 
Z=1 if ALL X0 through XS+1 are 
greater than or equal to 0,5. Else 
Z=0 
Z 
'or ‘ (6f722020h) 
X0 …XS+1 
Z=1 if ANY X0 through XS+1 is 
greater than or equal to 0,5. Else 
Z=0 
Z