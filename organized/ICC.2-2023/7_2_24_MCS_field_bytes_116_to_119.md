# 7.2.24 MCS field (bytes 116 to 119)

The MCS for AToM0/MToA0/MToB0/MToS0 tags shall always be defined by the MCS field. The field 
represents the colour space on the M‐side of the transform. When this field is non‐zero the multiplex 
channel identification shall be encoded by a multiplexTypeArrayTag (see 9.2.85). 
For the MultiplexIdentification and MultiplexVisualization profile classes (see Table 14), the MCS 
encoding shall be one of the signatures as defined in Table 22. 
NOTE 
Multiplex colour space signatures use the same 32‐bit binary encoding mechanism as N colour device 
data signatures (see 6.2.1), with each having a six‐character signature representation. 
Table 22 —AToM0/MToA0/MToB0/MToS0 MCS signatures 
Multiplex colour space type 
Signature 
identifier 
Signature 
channels 
Combined 
hexadecimal 
encoding 
Signature 
representation 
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
For the input profile class (Table 14) the MCS encoding shall be one of the signatures as defined in 
Table 23. 
Table 23 —AToM0/MToA0/MToB0/MToS0 MCS signatures 
Multiplex colour space type 
Signature 
identifier 
Signature 
channels 
Combined 
hexadecimal 
encoding 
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
For all other profile classes (Table 14) the MCS encoding shall be zero.