# 8.5.1 General

Output profiles are used to support devices such as printers and film recorders. The types of profiles available 
for use as Output profiles are N-component LUT-based and Monochrome. 
8.5.2 N-component LUT-based Output profiles 
In addition to the tags listed in 8.2 an N-component LUT-based Output profile shall contain the following tags: 
 AToB0Tag (see 9.2.1); 
 AToB1Tag (see 9.2.2); 
 AToB2Tag (see 9.2.3); 
 BToA0Tag (see 9.2.6); 
 BToA1Tag (see 9.2.7); 
 BToA2Tag (see 9.2.8); 
 gamutTag (see 9.2.28); 
 colorantTableTag (see 9.2.18), for the xCLR colour spaces (see 7.2.6) 
The colorantTableTag (9.2.18) is a required tag only for xCLR colour spaces. It enables the names and PCSXYZ 
or PCSLAB values of the colorants to be specified for these colour spaces (Table 19), as these names are not 
otherwise implicit in the choice of the colour space. 
DToB0Tag (see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag (see 9.2.26), DToB3Tag (see 9.2.27), BToD0Tag 
(see 9.2.9), BToD1Tag (see 9.2.10), BToD2Tag (see 9.2.11), and BToD3Tag (see 9.2.12) may also be included 
in an N-component LUT-based Output profile.