# 11.2.16 XYZToJabElement

The XYZToJabElement allows for the encoding of appearance parameters for the purpose of converting 
from colorimetry under the viewing conditions to CIECAM02 Cartesian appearance correlates Jab. 
The encoding of an XYZToJabElement is shown in Table 125. 
 
 
Table 125 — XYZToJabElement encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

‘XtoJ’ (58746f4ah) type signature 
  
4…7 

Reserved, shall be 0

8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12…23 

White Point XYZ 
floatXYZNumber 
24…27 

Luminance in cd/m2 
float32Number 
28…31 

Background luminance in cd/m2 
float32Number 
32…35 

Impact of surround 
(ranging from 0,0 to 1,0) 
float32Number 
36..39 

Chromatic induction factor 
float32Number 
40…43 

Adaptation factor 
float32Number 
Both the number of input channels (P) and number of output channels (Q) shall be three. 
The logic to convert XYZToJab is given in Annex C. 
11.2.17 “Future” expansion elements 
The ‘bACS’ and ‘eACS’ element types were provided in version 4.3 as placeholders for future expansion. 
The intent of these elements has been superseded by the full specification of a spectrally‐based PCS in 
this document. If used, these elements shall be considered as pass through elements with no modification 
of channel data. Their encoding shall be as shown in Table 126 and Table 127. 
Table 126 — bACS element encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

‘bACS’ (62414353h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12…15 

Signature 
  
Table 127 — eACS element encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0…3 

‘eACS’ (65414353h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12…15 

Signature 
  
For both the ‘bACS’ and ‘eACS’ element types the number of input channels (P) shall be the same as the 
number of output channels (Q).