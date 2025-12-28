# 0.89  Monochrome Display profiles 

In addition a gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles. 
Only the PCSXYZ encoding can be used with matrix/TRC models. This profile may be used for any device 
which has a three-component colour space suitably related to PCSXYZ by this model.  
NOTE 
If the PCSLAB encoding is to be used the profile is required to be an N-component LUT-based Display profile 
instead of the matrix-based profile. 
The computational model supported by three-component matrix-based Display profiles shall be that defined in 
F.3. 
8.4.4 Monochrome Display profiles 
In addition to the tags listed in 8.2 a monochrome Display profile shall contain the following tag: 
⎯ grayTRCTag (see 9.2.29). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in monochrome Display profiles. If these are 
present, their usage shall be as defined in Table 25 (see 9.1). 
The computational model supported by the grayTRCTag shall be that defined in F.2. 
8.5 Output profiles 
8.5.1 General 
Output profiles are used to support devices such as printers and film recorders. The types of profiles available 
for use as Output profiles are N-component LUT-based and Monochrome. 
8.5.2 N-component LUT-based Output profiles 
In addition to the tags listed in 8.2 an N-component LUT-based Output profile shall contain the following tags: 
⎯ AToB0Tag (see 9.2.1); 
⎯ AToB1Tag (see 9.2.2); 
⎯ AToB2Tag (see 9.2.3); 
⎯ BToA0Tag (see 9.2.6); 
⎯ BToA1Tag (see 9.2.7); 
⎯ BToA2Tag (see 9.2.8); 
⎯ gamutTag (see 9.2.28); 
⎯ colorantTableTag (see 9.2.18), for the xCLR colour spaces (see 7.2.6) 
The colorantTableTag (9.2.18) is a required tag only for xCLR colour spaces. It enables the names and 
PCSXYZ or PCSLAB values of the colorants to be specified for these colour spaces (Table 19), as these 
names are not otherwise implicit in the choice of the colour space. 
DToB0Tag (see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag (see 9.2.26), DToB3Tag (see 9.2.27), 
BToD0Tag (see 9.2.9), BToD1Tag (see 9.2.10), BToD2Tag (see 9.2.11), and BToD3Tag (see 9.2.12) may 
also be included in an N-component LUT-based Output profile.