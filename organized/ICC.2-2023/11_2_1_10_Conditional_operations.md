# 11.2.1.10 Conditional operations

The conditional operations allow the encoding and conditional evaluation of operation streams based 
upon comparing the topmost evaluation stack entry to 0,5. An 'if  ' (69662020h) operation with its 
associated stream of operations can optionally be immediately followed by an ‘else’ operation with its 
stream of associated operations.

Only one associated stream of operations shall be evaluated depending upon the value on top of the 
evaluation stack. 
If the topmost value is greater than or equal to 0,5 or ‘NaN ’ then the stream associated with the 'if  ' 
operation shall be evaluated. 
If the topmost value is less than 0,5 and an ‘else’ operation immediately succeeds an 'if  ' operation, then 
the stream of operations associated with the succeeding ‘else’ operation shall be evaluated. 
If the topmost value is less than 0,5 and an ‘else’ operation does not immediately succeed an 'if  ' 
operation, the stream of operations associated with the 'if  ' operation shall be skipped. 
An ‘else’ operation shall always be preceded by an 'if  ' operation. 
Before evaluating either the associated 'if  ' or ‘else’ operation streams (or skipping the associated 'if  ' 
stream of operations) the topmost value shall be removed from the stack and no further arguments are 
placed on the stack before evaluating the selected operation stream. 
The number of operations in an 'if  ' or ‘else’ associated operation stream shall be zero or more. 
All associated streams of operations shall result in the same number of values on the evaluation stack. 
The encoding of the 'if  ' conditional operation is shown in Table 103, and the encoding of an 'if  ' with 
accompanying ‘else’ conditional operation is shown in Table 104. 
Table 103 — Conditional if operation encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

'if  ' (69662020h) 
  
4…7 

Number of operations (T) to evaluate if stack 
argument is greater than or equal to 0,5 or NaN 
uInt32Number 
8…7 + 8T 
8T 
Operations to evaluate if stack argument was 
greater than or equal to 0,5 
  
Table 104 — Conditional if with else operation encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

'if  ' (69662020h) 
  
4…7 

Number of operations (T) to evaluate if stack 
argument is greater than or equal to 0,5 or NaN 
uInt32Number 
8…11 

'else' (656c7365h) 
  
12…15 

Number of operations (U) to evaluate if either 
the previous 'if  ' conditional operation found a 
stack argument less than 0,5 
uInt32Number 
8…7 + 8T 
8T 
Operations to evaluate if stack argument was 
greater than or equal to 0,5 
  
8+8T…7 + 8T+8U 
8U 
Operations to evaluate if either the previous 
'if  ' conditional operation found a stack 
argument less than 0,5