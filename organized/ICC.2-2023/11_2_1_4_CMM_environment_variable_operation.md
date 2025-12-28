# 11.2.1.4 CMM environment variable operation

The CMM environment variable operation is used to provide environmental data information that can 
optionally be provided to the CMM as input onto the evaluation stack, thus allowing control or operations 
within the calculator element to be guided by external configuration. The encoding of the CMM 
environment variable operation is shown in Table 90 with the description of the CMM environment 
variable operation signature shown in Table 91. 
Table 90 — Environment variable operation encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

Operation signature 
  
4…7 

Environment variable signature (X) 
uInt32Number 
Signature values for the environment variable signature (X) are open ended and workflow dependent. 
Interoperable usage of CMM environment variables shall use environment variable signatures that are 
specified in separate ICSs separate from this document’s specifications or registered separately with the 
ICC. 
Table 91 — Environment variable operation by signature

Operation 
signature 
Stack 
arguments
Operator definition 
Stack results 
‘env ‘ 
(656e7620h) 
None 
Places 32‐bit floating point CMM environment 
variable value on stack (denoted by env(X)) if 
variable with signature X is available and 
supported. Additional value placed to indicate 
whether variable is supported 
env(X) 1,0 
if X is available and supported 
0,0 0,0 
otherwise 
The env operation shall consume no values from the evaluation stack and shall always place two values 
onto the evaluation stack. The first value placed on the stack shall be the 32‐bit floating point CMM 
environment variable value associated with the 32‐bit environment variable signature (represented by 
the function env(X) in Table 91) if the CMM environment variable (X) is available to and supported by the 
CMM, or 0,0 otherwise. The second value placed on the stack shall be 1,0 if the CMM environment variable 
X is available to and supported by the CMM, or 0,0 otherwise. 
It is the responsibility of the calculatorElement script implementer to provide appropriate handling of 
operations when a desired CMM environment variable is not available or supported. 
All CMM environment variables that are supported and accessible by a calculator element shall also be 
supported and accessible by all of its sub‐element calculator elements 
Two CMM environment variables shall always be handled with the resulting stack values as shown in 
Table 92. 
Table 92 — Required CMM environment variable support by signature 
'true' (74727565h) 
1,0 1,0 
‘ndef’ (6e646566h) 
0,0 0,0 
NOTE 
Support for and methods of supplying additional CMM environment values to the CMM are 
implementation dependent.