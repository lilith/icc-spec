# 11.2.1.5 Sub‐element invocation operations

A sub‐element invocation operation allows for processing elements associated with the calculator 
element to be selectively applied. When a sub‐processing element is invoked the input channels 
associated with the processing element are first taken from the evaluation stack. These values are then 
used by the sub‐element to perform its processing to get output channel values which are then placed 
onto the evaluation stack.  
Sub‐elements are separate processing elements and therefore use their own temporary variables and 
evaluation stacks. In other words, if a sub‐element is a calculator element it shall have independent scope 
from the calling calculator element.  
The indexed sub‐element of curv, mtx, and clut operators shall have appropriate type. The elem operator 
performs no type check on the type of the element. 
The Index parameter specifies the index of the element type to use. The Index parameter refers to the 
index of the positionNumber in the calculator element’s sub‐element positions array that points to the 
sub‐element in the data area for the calculator element to be invoked. The encoding of a sub‐element 
operation encoding is shown in Table 93 with descriptions of the sub‐element operation signatures 
shown in Table 94. 
Table 93 — Sub‐element operation encoding 
Byte position 
Field length (bytes)
Content 
Encoded as… 
0…3 

Operation signature 
  
4…5 

Zero based element Index (S) 
uInt16Number 
6…7 

Reserved (shall be 0)

Table 94 — Sub‐element operations by signature 
Operation signature 
Stack arguments 
Operator definition 
Stack results 
‘curv' (63757276h) 
X1 … XInput 
Applies sub‐element (S) which shall be 
a curvSetElement 
Y1 … YOutput 
‘mtx ' (6d747820h) 
X1 … XInput 
Applies sub‐element (S) which shall be 
a matrixElement 
Y1 … YOutput 
'clut' (636c7574h) 
X1 … XInput 
Applies sub‐element (S) which shall be 
a CLUTElement 
Y1 … YOutput 
'calc' (63616c63h) 
X1 … XInput 
Applies sub‐element (S) which shall be 
a calculatorElement 
Y1 … YOutput 
‘tint’ (74696e74h) 
X1 … XInput 
Applies sub‐element (S) which shall be 
a tintElement 
Y1 … YOutput 
'elem' (656c656dh) 
X1 … XInput 
Applies sub‐element (S) (see 11.2) 
Y1 … YOutput 
'tJab' (744a6162h) 
X1 … XInput 
Applies sub‐element(S) which shall be 
a XYZToJabElement 
Y1 … YOutput 
‘fJab’ (664a6162h) 
X1 … XInput 
Applies sub‐element(S) which shall be 
a JabToXYZElement 
Y1 … YOutput