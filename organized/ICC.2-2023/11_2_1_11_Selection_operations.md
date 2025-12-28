# 11.2.1.11 Selection operations

The selection operations allow the encoding and conditional evaluation of operation streams based upon 
the rounded integer value of the topmost evaluation stack entry to select a single stream of associated

operations to be evaluated. The selection 'sel ' (73656c20h) operation shall be immediately followed by 
one or more ‘case’ (63617365h) operations with associated ‘case’ streams of operations. Additionally, a 
‘dflt’ (64666c74h) operation with its stream of associated operations can follow immediately after the 
last ‘case’ operation which has an associated stream of operations. 
At most only one associated stream of operations shall be evaluated depending upon the rounded integer 
value of the topmost evaluation stack entry. 
The list of case following a 'sel ' operation can be considered as a zero‐based array of case streams of 
length N+1. 
All associated streams of operations shall result in the same number of values on the evaluation stack. 
Evaluation of a 'sel ' operation shall be performed by removing the top value from the evaluation stack 
and rounding to its nearest integer value (in identical manner as the ‘rond’ operation) to define the 
selection index S. 
Then, if S is in the range between and including zero and N then S shall be used to index the subsequent 
zero‐based array of ‘case’ operations to select which associated stream of operations to evaluate. If S is 
less than zero or greater than or equal to N and a ‘dflt’ operation with its associated stream of operations 
follows the list of case streams then the stream of operations associated with the ‘dflt’ operation shall be 
evaluated. Otherwise if S is less than zero or greater than or equal to N and no ‘dflt’ operation follows the 
last ‘case’ stream then no stream of operations shall be evaluated and the next operation to be evaluated 
shall be the operation immediately after last ‘case’ stream. 
A 'sel ' operation shall always be followed by one or more ‘case’ operations. 
A ‘case’ operation shall always be preceded by a 'sel ' or ‘case’ operation. 
A ‘dflt’ operation shall always be preceded by a ‘case’ operation. 
The topmost value shall be removed from the stack before evaluating either the associated ‘case’ or ‘dflt’ 
operation streams (if one of these streams is selected), and no further arguments shall be placed on the 
stack before evaluating the selected operation stream. 
The number of associated operations for either a ‘case‘ or ‘dflt’ operation stream shall be zero or more. 
The encoding of the 'sel ' conditional operation with ‘case’ operations and ‘dflt’ operation is shown in 
Table 105; the encoding of the 'sel ' conditional operation with ‘case operations and no ‘dflt’ operation is 
shown in Table 106. 
Table 105 — Selection 'sel ' operation with ‘dflt’ encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

'sel ' (73656c20h) 
  
4…7 

Reserved: shall be zero 
  
8..11 

'case' (63617365h) 
  
12…15 

Number of operations (U0) to evaluate if the rounded 
stack argument evaluated by the 'sel ' operation 
selected case 0 to be evaluated. 
uInt32Number 
16..19 

'case' (63617365h) 
  
20…23 

Number of operations (U1) to evaluate if the rounded 
stack argument evaluated by the 'sel ' operation 
selected case 1 to be evaluated. 
uInt32Number 
… 
  
  
  
12+8N... 
15+8N 

'case' (63617365h)

16+8N… 
19+8N 

Number of operations (UN) to evaluate if the rounded 
stack argument evaluated by the 'sel ' operation 
selected case N to be evaluated. 
uInt32Number 
20+8N.. 
23+8N 

'dflt' (64666c74h) 
  
24+8N… 
27+8N 

Number of operations (T) to evaluate if the rounded 
stack argument is less than zero or greater than or 
equal to N. 
uInt32Number 
28+8N… 
27+8N + 8U0 
8U0 
Operations to evaluate if the rounded stack 
argument evaluated by a 'sel ' operation selected 
case 0 to be evaluated 
  
28+8N+8U0… 
27+8N+8U0+8U1 
8U1 
Operations to evaluate if the rounded stack 
argument evaluated by the 'sel ' operation 
selected case 1 to be evaluated 
  
… 
  
  
  
28+8N+

N

8U i
i
… 
27+8N+

N

8U i
i
 
8UN 
Operations to evaluate if the rounded stack 
argument evaluated by the 'sel ' operation 
selected case N to be evaluated 
  
32+8N+

N

8U i
i
… 
31+8N+

N

8U i
i
+8T 
8T 
Operations to evaluate if the rounded argument is 
less than zero or greater than N 
  
Table 106 — Selection 'sel ' operation without ‘dflt’ encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

'sel ' (73656c20h) 
  
4…7 

Reserved: shall be zero 
  
8..11 

'case' (63617365h) 
  
12…15 

Number of operations (U0) to evaluate if the 
rounded stack argument evaluated by the 'sel ' 
operation selected case 0 to be evaluated. 
uInt32Number 
16..19 

'case' (63617365h) 
  
20…23 

Number of operations (U1) to evaluate if the 
rounded stack argument evaluated by the 'sel ' 
operation selected case 1 to be evaluated. 
uInt32Number 
… 
  
  
  
12+8N.. 
15+8N 

'case' (63617365h)

16+8N… 
19+8N 

Number of operations (UN) to evaluate if the 
rounded stack argument evaluated by the 'sel ' 
operation selected case N to be evaluated. 
uInt32Number 
16+8N… 
19+8N + 8U0 
8U0 
Operations to evaluate if the rounded stack 
argument evaluated by a 'sel ' operation selected 
case 0 to be evaluated 
  
Table 106 (continued) 
16+8N+8U0… 
19+8N+8U0+8U1 
8U1 
Operations to evaluate if the rounded stack 
argument evaluated by the 'sel ' operation 
selected case 1 to be evaluated 
 
  
… 
  
  
  
16+8N+

N

8U i
i
… 
19+8N+

N

8U i
i
 
8UN 
Operations to evaluate if the rounded stack 
argument evaluated by the 'sel ' operation 
selected case N to be evaluated 
  
11.2.2 curveSetElement