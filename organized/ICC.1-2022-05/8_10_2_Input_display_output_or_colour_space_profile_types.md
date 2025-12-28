# 8.10.2 Input, display, output, or colour space profile types

For input, display, output, or colour space profile types, the precedence order of the tag usage for a designated 
rendering intent shall be the following. 
a) 
Use the BToD0Tag, BToD1Tag, BToD2Tag, BToD3Tag, DToB0Tag, DToB1Tag, DToB2Tag, or 
DToB3Tag designated for the rendering intent if the tag is present, except where this tag is not needed or 
supported by the CMM (if a particular processing element within the tag is not supported the tag is not 
supported). 
b) 
Use the BToA0Tag, BToA1Tag, BToA2Tag, AToB0Tag, AToB1Tag, or AToB2Tag designated for the 
rendering intent if present, when the tag in a) is not used. 
c) 
Use the BToA0Tag or AToB0Tag if present, when the tags in a) and b) are not used. 
d) 
Use 
TRCs 
(redTRCTag, 
greenTRCTag, 
blueTRCTag, 
or 
grayTRCTag) 
and 
colorants 
(redMatrixColumnTag, greenMatrixColumnTag, blueMatrixColumnTag) when tags in a), b), and c) are not 
used. 
See Table 25.