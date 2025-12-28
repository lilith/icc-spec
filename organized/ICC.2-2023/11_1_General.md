# 11.1 General

The multiProcessElementsType and several of the processing elements presented in this subclause are 
defined by ISO 15076‐1. The use of multiProcessElementsType‐based tags is more extensively utilized by 
this extended version of ICC colour management with both modifications/extensions to the processing 
elements defined by ISO 15076‐1 as well as the inclusion of additional processing elements. 
Processing elements in the multiProcessElementsType are processed in the order that they are defined 
in the processing elements position table. The results of a processing element are passed on to the next 
processing element. The last processing element provides the final result for the containing 
multiProcessElementsType tag. Therefore, the input/output channels specified by the processing 
elements and the containing multiProcessElementsType tag need to be in agreement. 
The first processing element’s input channels shall be the same as the input channels of the containing 
multiProcessElementsType tag. The input channels of a processing element shall be the same as the 
previous processing element’s output channels. The last processing element’s output channels shall be 
the same as the output channels of the containing multiProcessElementsType tag. 
Clipping of the results of a processing element shall not be performed. Some processing elements may 
perform clipping as needed on input. 
The specification for each processing element shall indicate whether that element performs clipping on 
input. 
The general element encoding for multiProcessElementsType tag elements is shown in Table 84. 
Table 84 — generalElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

Element type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number

12..end 

Element Data