# 8.8 ColorSpace profile

In addition to the tags listed in 8.2 a ColorSpace profile shall contain the following tags: 
— one or more of the following: AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), 
AToB3Tag (see 9.2.4), DToB0Tag (see 9.2.76), DToB1Tag (see 9.2.77), DToB2Tag (see 9.2.78) or 
DToB3Tag (see 9.2.79); 
— one or more of the following: BToA0Tag (see 9.2.38), BToA1Tag (see 9.2.39), BToA2Tag (see 9.2.40), 
BToA3Tag (see 9.2.41), BToD0Tag (see 9.2.42), BToD1Tag (see 9.2.43), BToD2Tag (see 9.2.44) or 
BToD3Tag (see 9.2.45). 
This profile provides the relevant information to perform a transformation between colour encodings 
and the PCS. This type of profile is based on modelling rather than device measurement or 
characterization data. ColorSpace profiles may be embedded in images. 
For ColorSpace profiles, the device profile dependent fields are set to zero if irrelevant. 
The gamutBoundaryDescriptor0Tag (see 9.2.80), gamutBoundaryDescriptor1Tag (see 9.2.81), 
gamutBoundaryDescriptor2Tag (see 9.2.82) and/or gamutBoundaryDescriptor3Tag (see 9.2.83) may be 
included.