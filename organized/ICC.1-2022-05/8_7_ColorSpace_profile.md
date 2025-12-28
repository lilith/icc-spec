# 8.7 ColorSpace profile

In addition to the tags listed in 8.2, a ColorSpace profile shall contain the following tags: 
 BToA0Tag (see 9.2.6); 
 AToB0Tag (see 9.2.1).

This profile provides the relevant information to perform a transformation between colour encodings and the 
PCS. This type of profile is based on modelling rather than device measurement or characterization data. 
ColorSpace profiles may be embedded in images. 
For ColorSpace profiles, the device profile dependent fields are set to zero if irrelevant. 
The AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA1Tag (see 9.2.7), BToA2Tag (see 9.2.8) DToB0Tag 
(see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag (see 9.2.26), DToB3Tag (see 9.2.27), BToD0Tag (see 9.2.9), 
BToD1Tag (see 9.2.10), BToD2Tag (see 9.2.11), and BToD3Tag (see 9.2.12) may also be included in a 
ColorSpace profile. If these are present, their usage shall be as defined in Table 25 (see 9.1).  
A gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles.