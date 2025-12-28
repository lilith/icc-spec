# 8.5 Output profiles

Output profiles are used to support devices such as printers and film recorders. The types of profiles 
available for use as output profiles are N‐component LUT‐based and Monochrome. 
In addition to the tags listed in 8.2 an output profile shall contain the following tags: 
— one or more of the following: AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), 
AToB3Tag (see 9.2.4), DToB0Tag (see 9.2.76), DToB1Tag (see 9.2.76), DToB2Tag (see 9.2.76), 
DToB3Tag (see 9.2.76); 
— one or more of the following: BToA0Tag (see 9.2.38), BToA1Tag (see 9.2.39), BToA2Tag (see 9.2.40), 
BToA3Tag (see 9.2.41), BToD0Tag (see 9.2.42), BToD1Tag (see 9.2.43), BToD2Tag (see 9.2.44), 
BToD3Tag (see 9.2.45). 
The colorantInfoTag (9.2.52) is a recommended tag for colour spaces with either an ‘xCLR’ signature or 
a signature represented by “ncXXXX”. It enables the names and optionally colorimetric and/or spectral 
values of the colorants to be specified for these colour spaces (Table 15), as these names are not 
otherwise implicit in the choice of the colour space. 
The gamutBoundaryDescriptor0Tag (see 9.2.80), gamutBoundaryDescriptor1Tag (see 9.2.81), 
gamutBoundaryDescriptor2Tag (see 9.2.82) and/or gamutBoundaryDescriptor3Tag (see 9.2.83) may be 
included.