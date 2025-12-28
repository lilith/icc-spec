# 8.3 Input profiles

Input profiles are generally used with devices such as scanners and digital cameras. 
In addition to the tags listed in 8.2 an input profile shall contain one or more of the following: AToB0Tag 
(see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), AToB3Tag (see 9.2.4), DToB0Tag (see 9.2.76), 
DToB1Tag (see 9.2.77), DToB2Tag (see 9.2.78), DToB3Tag (see 9.2.79). 
The colorantInfoTag (9.2.53) should be used for colour spaces with either an ‘xCLR’ signature or a 
signature represented by “ncXXXX”. It enables the names and optionally colorimetric and/or spectral 
values of the colorants to be specified for these colour spaces (Table 15), as these names are not 
otherwise implicit in the choice of the colour space. 
The BToA0Tag (see 9.2.30), BToA1Tag (see 9.2.39), BToA2Tag (see 9.2.40), BToA3Tag (see 9.2.41), 
BToD0Tag (see 9.2.42), BToD1Tag (see 9.2.43), BToD2Tag (see 9.2.44) and BToD3Tag (see 9.2.45) may 
also be included in an N‐component LUT‐based input profile. If these are present, their usage shall be as 
defined in Table 25 (see 9.2.1). 
The gamutBoundaryDescriptor0Tag (see 9.2.80), gamutBoundaryDescriptor1Tag (see 9.2.81), 
gamutBoundaryDescriptor2Tag (see 9.2.82) and/or gamutBoundaryDescriptor3Tag (see 9.2.83) may be 
included. 
MCS connection may be included in addition to PCS based tags. When the MCS header field is non‐zero 
the input class shall also include an AToM0Tag (see 9.2.5) and a multiplexTypeArrayTag (see 9.2.85).