# 8.4.3 Three-component matrix-based Display profiles

In addition to the tags listed in 8.2, a three-component matrix-based Display profile shall contain the following 
tags:  
 redMatrixColumnTag (see 9.2.44);  
 greenMatrixColumnTag (see 9.2.30); 
 blueMatrixColumnTag (see 9.2.4); 
 redTRCTag (see 9.2.45); 
 greenTRCTag (see 9.2.31); 
 blueTRCTag (see 9.2.5). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in three-component matrix-based Display profiles. 
If these are present, their usage shall be as defined in Table 25 (see 9.1).

In addition a gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles. 
Only the PCSXYZ encoding can be used with matrix/TRC models. This profile may be used for any device 
which has a three-component colour space suitably related to PCSXYZ by this model.  
NOTE 
If the PCSLAB encoding is to be used the profile is required to be an N-component LUT-based Display profile 
instead of the matrix-based profile. 
The computational model supported by three-component matrix-based Display profiles shall be that defined in 
F.3.