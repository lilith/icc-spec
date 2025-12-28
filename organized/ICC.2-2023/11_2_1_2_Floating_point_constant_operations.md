# 11.2.1.2 Floating point constant operations

The floating point constant operation is used to push a single float32Number onto the evaluation stack. 
The floating point constant operation encoding is shown in Table 87. 
Table 87 — Floating point constant operation encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

'data' (64617461h) 
  
4…7 

float32Number to put on stack 
float32Number