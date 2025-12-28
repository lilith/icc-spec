# 11.2.1.1 General

A calculatorElement allows for the encoding of arbitrary functions of multiple data inputs. 
A calculatorElement can be used to augment the other multi‐processing elements. A calculatorElement 
can also contain sub‐elements that can be conditionally evaluated within the context of the 
calculatorElement’s main function. 
In addition to defining input and output channels, a calculatorElement can also define and use temporary 
channel storage, which provides additional channels of data outside the channel data persisted between 
processing elements within a single Multi Processing Element Tag. Input and output channel data are 
maintained separately. 
Temporary channel data are maintained and stored only within the context of a single Multi Processing 
Element Tag. Temporary channel data shall not be persisted from one Multi Processing Element tag to 
another when Multi Processing Element tags are connected or referenced as sub‐calculator elements. At 
each invocation of a calculator (or sub‐calculator) element it shall be assumed that all Temporary channel 
data are initialized to zero. 
For performance purposes it is recommended that temporary channel data be initialized before being 
referenced. 
The maximum number of input, output and temporary channels shall be 65 535. 
The encoding of a calculatorElement is shown in Table 85. 
Table 85 — calculatorElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

‘calc’ (63616C63h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12…13 

Reserved, shall be 0 
 
14…15 

Number of sub‐elements (E) 
uInt16Number 
16…23 

Main function position 
positionNumber 
24…24+8*E‐1 
8*E 
Sub‐element positions 
Array of 
positionNumber 
24+8*E … end 
  
Data for calculator element 
  
The sub‐element positions array provides indexing to sub‐elements accessible by the calculator’s main 
function. Each sub‐element positionNumber entry offset shall be relative to the start of the calculator 
element, and the positionNumber entry size shall fit within the size of the calculator element. Sub‐
elements pointed to by the sub‐element positions shall either be unique and non‐overlapping or shall 
refer to shared sub‐elements (having the same offset and size). Sub‐elements shall be stored next to one 
another with no additional data between sub‐elements aside from zero filled 32‐bit alignment padding 
(as needed)

When the first 4 bytes of the “Data for calculator element” section (starting a byte position 24+8*E) 
contains the signature ‘clmt’ (636c6d74h) then an additional extension structure shall be used to indicate 
limits that the calculator element and its sub‐elements shall follow.  The encoding of a calculatorLimits is 
shown in in Table 85b. 
Table 85b — calculatorLimits encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
24+8*E 

‘clmt’ (636c6d74h) type signature 
  
28+8*E 

Reserved, shall be 0 
  
32+8*E 

Maximum stack size  
(if 0 then no maximum shall apply) 
uInt32Number 
36+8*E 

Maximum number of temporary channels  
(if 0 then no maximum shall apply) 
uInt32Number 
40+8*E 

Maximum total number of operations including 
operations in sub‐elements 
(if 0 then no maximum shall apply) 
uInt32Number 
44+8*E 

Reserved, shall be 0 
 
52+8*E 
 
Data for calculator element 
 
 
The sub‐element positions shall not overlap with the main function. Multiple sub‐elements can share data 
having the same position and size, but sub‐elements shall not overlap in any other way.  
There shall be no voids between the calculatorElement header, (optional) calculatorLimits, main 
function, and embedded sub‐elements. 
The main function defines a sequence of operations using RPN (reverse polish notation). A data stack of 
numeric results is kept as operations are evaluated. The data stack is assumed to be empty at the start of 
each main function evaluation. Each operation in a function can use a constant parameter, input channel 
data, or temporary channel data to place results onto the data stack or otherwise manipulate the data 
stack. 
During the course of interpretation, the main calculator function can place data results into the output 
channels or into temporary channel storage. Output channels shall be assumed to be zero until set by the 
main calculator function. 
Main function validity checking shall be performed by checking for valid operations, valid channel index 
addressing, and valid stack access (with no stack underflow or overflow) before main function evaluation 
is performed to ensure system data integrity.  
When calculatorLimits are provided then they shall be used by main function validity checking to ensure 
that temporary variable and stack size are within the stated limits for temporary channel indexing and 
data stack size. The calculatorLimits shall also apply to any sub‐calculator elements for their main 
function validation.   
When a calculatorLimits extension is not provided then the reserved storage for the data stack shall be 
for at least 65 535 values. 
All arithmetic operations should fully implement IEEE 754. 
Mathematical error handling is the responsibility of the calculatorElement script implementer. 
calculatorElement operations generally take data from the stack and place results on the stack. In some 
cases the operation has no defined result (like dividing by zero) and non‐real numbers (+INF, ‐INF, or

NaN) may be placed on the stack as the result. Operations that use such non‐real values as input may also 
result in non‐real values as output. Regardless, the number of values consumed and produced by each 
operation shall be as specified for the operation. The ‘rnum’ (726e756dh) operator can be used to 
determine if values on the stack are real numbers, or stack values can be compared to the results of the 
‘+INF’, ‘‐INF’, and ‘NaN ' operators. The behaviour of a CMM for non‐real values placed in the output 
channels or passed to calculatorElement sub‐elements is implementation dependent. 
The encoding of a calculatorElement function is shown in Table 86. 
 
Table 86 — calculatorElement Function encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

‘func’ (66756e63h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…11 

Number of operations (N) 
uInt32Number 
12…12 + N*8 ‐ 1 

Function operations 
  
Individual operations shall be encoded as a signature followed by four data bytes. There are eight types 
of operation encodings (Push floating point constant, channel vector, sub‐element invocation, stack 
operation, matrix, sequence functional, function vector, and conditional). 
NOTE 
Information about a textual representation of calculator elements with examples can be found in 
Annex F.