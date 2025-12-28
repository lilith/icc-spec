# 6.4.2 MCS signature encoding

To define the use of MCS connection with multiplex channel identification the signatures in Table 11 shall 
be used to encode the MCS field of the profile header. These colour space signatures define both the colour 
space type and the number of channels associated with the colour space. 
Table 11 —Multiplex colour space signatures 
Multiplex colour space type 
Signature 
identifier 
Signature 
channels 
Combined 
hex encoding 
Signature 
representation 
None (no MCS is used) 

Multiplex channel values with N channels 
’mc’ 
(6d63h) 
1 … 65 535 
(0001h … 
FFFFh) 
6d630001h … 
6d63FFFFh 
“mc0001” … 
“mcFFFF” 
NOTE 
Multiplex colour space signatures use the same 32‐bit binary encoding mechanism as N colour device 
data signatures (see 6.2.1), with each having a six‐character signature representation.