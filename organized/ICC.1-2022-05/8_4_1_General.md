# 8.4.1 General

This class of profiles represents display devices such as monitors. The types of profiles available for use as 
Display profiles are N-component LUT-based, Three-component matrix-based, and monochrome. 
8.4.2 N-Component LUT-based Display profiles 
In addition to the tags listed in 8.2 an N-component LUT-based Input profile shall contain the following tags:  
 AToB0Tag (see 9.2.1); 
 BToA0Tag (see 9.2.6). 
The AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA1Tag (see 9.2.7), and BToA2Tag (see 9.2.8) may also 
be included in an N-component LUT-based Display profile. If these are present, their usage shall be as defined 
in Table 25 (see 9.1).  
The DToB0Tag (see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag (see 9.2.26), DToB3Tag (see 9.2.27), 
BToD0Tag (see 9.2.9), BToD1Tag (see 9.2.10), BToD2Tag (see 9.2.11), BToD3Tag (see 9.2.12) may also be 
included. 
A gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles.