# 11.2.1.3 Channel vector operations

A channel vector operation is used to operate on input, output or temporary channel data either by 
pushing it onto the evaluation stack or storing evaluation stack data into channel storage. The encoding 
of a channel vector operation is shown in Table 88 with descriptions of the channel vector operation 
signatures shown in Table 89. 
The in channel operation is limited to retrieving pixel data from input channels defined in the calculator 
element header. The out channel operator is limited to storing pixel data to output channels defined in 
the calculator element. Input channels are read only and therefore the use of the out channel operator 
shall not affect input channel values. Temporary channels are assumed to be zero at the start of each 
calculator element’s main function evaluation. 
Table 88 — Channel vector operation encoding

Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

Operation signature 
  
4…5 

Zero based starting index (S) 
uInt16Number 
6…7 

Relative last index (additional count from 
start) (T) 
uInt16Number 
The index (S) is the starting index of the input, output, or temporary data channel to use. 
 
Table 89 — Channel vector operations by signature 
Operation signature 
Stack 
arguments 
Operator definition 
Stack results 
‘in ‘ (696e2020h) 
None 
Load from input pixel channel number S 
through S+T 
in[S] … in[S+T] 
‘out ‘ (6f757420h) 
A0 … AT 
Store to output pixel channel number S 
through S+T. Thus: 
out[S]=A0, …., out[S+T]=AT 
None 
‘tget’ (74676574h) 
None 
Get temporary channels S through S+T 
temp[S]… 
temp[S+T] 
‘tput‘ (74707574h) 
A0 … AT 
Put temporary channels S+T through S. Thus: 
temp[S]=A0, …., temp[S+T]=AT 
None 
‘tsav‘ (74736176h) 
A0 … AT 
Saves arguments on stack as temporary 
channels S+T through S without affecting 
arguments on the stack. Thus: 
temp[S]=A0, …., temp[S+T]=AT 
A0 … AT 
NOTE 
For the out, tput, and tsav operators the topmost element on the stack is stored at the S+T channel 
position.