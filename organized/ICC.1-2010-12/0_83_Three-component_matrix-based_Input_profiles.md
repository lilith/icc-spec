# 0.83  Three-component matrix-based Input profiles

If the image state produced in the PCS using the ICC-absolute or media-relative colorimetric rendering intents 
is 
not 
picture-referred, 
the 
colorimetricIntentImageStateTag 
should 
be 
included. 
If 
the 
colorimetricIntentImageStateTag is not included, colorimetry represented in the PCS should be interpreted to 
be picture-referred, with the media class as indicated in the profile header attributes. 
For all profiles it is permissible to reference the same tag data for all rendering intents, and to use the 
media-relative colorimetric intent tag when ICC-absolute colorimetry is specified. 
8.3 Input profiles 
8.3.1 General 
Input profiles are generally used with devices such as scanners and digital cameras. The types of profiles 
available for use as Input profiles are N-component LUT-based, Three-component matrix-based, and 
monochrome. 
8.3.2 N-component LUT-based Input profiles 
In addition to the tags listed in 8.2 an N-component LUT-based Input profile shall contain the following tag: 
⎯ AToB0Tag (see 9.2.1). 
The AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag (see 9.2.7), BToA2Tag 
(see 9.2.8) may also be included in an N-component LUT-based Input profile. If these are present, their usage 
shall be as defined in Table 25 (see 9.1). The DToB0Tag (see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag 
(see 9.2.26), DToB3Tag (see 9.2.27), BToD0Tag (see 9.2.9), BToD1Tag (see 9.2.10), BToD2Tag (see 
9.2.11), and BToD3Tag (see 9.2.12) may also be included.  
A gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles. 
8.3.3 Three-component matrix-based Input profiles 
In addition to the tags listed in 8.2, a three-component matrix-based Input profile shall contain the following 
tags: 
⎯ redMatrixColumnTag (see 9.2.44); 
⎯ greenMatrixColumnTag (see 9.2.30); 
⎯ blueMatrixColumnTag (see 9.2.4); 
⎯ redTRCTag (see 9.2.45); 
⎯ greenTRCTag (see 9.2.31); 
⎯ blueTRCTag (see 9.2.5). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in a three-component matrix-based Input profile. 
If these are present, their usage shall be as defined in Table 25 (see 9.1). 
In addition a gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles. 
Only the PCSXYZ encoding can be used with matrix/TRC models. This profile may be used for any device 
which has a three-component colour space suitably related to PCSXYZ by this model. 
NOTE 
If the PCSLAB encoding is to be used, the profile is required to be an N-component LUT-based Input profile, 
which includes an AToB0Tag (see 8.3.2), instead of the matrix-based profile. 
The computational model supported by three-component matrix-based Input profiles shall be that defined in 
F.3.

8.3.4 Monochrome Input profiles 
In addition to the tags listed in 8.2, a monochrome Input profile shall contain the following tag: 
⎯ grayTRCTag (see 9.2.29). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in monochrome Input profiles. If these are 
present, their usage shall be as defined in Table 25 (see 9.1). 
The computational model supported by the grayTRCTag shall be that defined in F.2. 
8.4 Display profiles 
8.4.1 General 
This class of profiles represents display devices such as monitors. The types of profiles available for use as 
Display profiles are N-component LUT-based, Three-component matrix-based, and monochrome. 
8.4.2 N-Component LUT-based Display profiles 
In addition to the tags listed in 8.2 an N-component LUT-based Input profile shall contain the following tags:  
⎯ AToB0Tag (see 9.2.1); 
⎯ BToA0Tag (see 9.2.6). 
The AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA1Tag (see 9.2.7), and BToA2Tag (see 9.2.8) may 
also be included in an N-component LUT-based Display profile. If these are present, their usage shall be as 
defined in Table 25 (see 9.1).  
The DToB0Tag (see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag (see 9.2.26), DToB3Tag (see 9.2.27), 
BToD0Tag (see 9.2.9), BToD1Tag (see 9.2.10), BToD2Tag (see 9.2.11), BToD3Tag (see 9.2.12) may also be 
included. 
A gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles. 
8.4.3 Three-component matrix-based Display profiles  
In addition to the tags listed in 8.2, a three-component matrix-based Display profile shall contain the following 
tags:  
⎯ redMatrixColumnTag (see 9.2.44);  
⎯ greenMatrixColumnTag (see 9.2.30); 
⎯ blueMatrixColumnTag (see 9.2.4); 
⎯ redTRCTag (see 9.2.45); 
⎯ greenTRCTag (see 9.2.31); 
⎯ blueTRCTag (see 9.2.5). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in three-component matrix-based Display 
profiles. If these are present, their usage shall be as defined in Table 25 (see 9.1).