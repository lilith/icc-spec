# 10.16.2.1 General

Processing elements in the multiProcessElementsType are processed in the order that they are defined in the 
processing elements position table. The results of a processing element are passed on to the next processing 
element. The last processing element provides the final result for the containing multiProcessElementsType. 
Therefore, the input/output channels specified by the processing elements and the containing 
multiProcessElementsType need to be in agreement. 
The first processing element’s input channels shall be the same as the input channels of the containing 
multiProcessElementsType. The input channels of a processing element shall be the same as the previous 
processing element’s output channels. The last processing element’s output channels shall be the same as the 
output channels of the containing multiProcessElementsType. 
Clipping of the results of a processing element shall not be performed. Some processing elements may perform 
clipping as needed on input. 
The specification for each processing element will indicate whether that element will perform clipping on input. 
The general element encoding for multiProcessElementsType elements is shown in Table 56. 
Table 56 — General element encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

Element signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of input channels (p) 
uInt16Number 
10 to 11 

Number of output channels (q) 
uInt16Number 
12 to end 
 
Data