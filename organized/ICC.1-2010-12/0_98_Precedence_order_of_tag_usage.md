# 0.98  Precedence order of tag usage 

This profile provides the relevant information to perform a transformation between colour encodings and the 
PCS. This type of profile is based on modelling rather than device measurement or characterization data. 
ColorSpace profiles may be embedded in images. 
For ColorSpace profiles, the device profile dependent fields are set to zero if irrelevant. 
The AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA1Tag (see 9.2.7), BToA2Tag (see 9.2.8) DToB0Tag 
(see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag (see 9.2.26), DToB3Tag (see 9.2.27), BToD0Tag (see 
9.2.9), BToD1Tag (see 9.2.10), BToD2Tag (see 9.2.11), and BToD3Tag (see 9.2.12) may also be included in 
a ColorSpace profile. If these are present, their usage shall be as defined in Table 25 (see 9.1).  
A gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles. 
8.8 Abstract profile 
In addition to the tags listed in 8.2, an Abstract profile shall contain the following tag: 
⎯ AToB0Tag (see 9.2.1).  
This profile represents abstract transforms and does not represent any device model. Colour transformations 
using Abstract profiles are performed from PCS to PCS. Abstract profiles cannot be embedded in images. 
An Abstract profile may contain a DToB0Tag (see 9.2.24). 
8.9 NamedColor profile 
In addition to the tags listed in 8.2, a NamedColor profile shall contain the following tag: 
⎯ namedColor2Tag (see 9.2.35). 
NamedColor profiles can be thought of as sibling profiles to device profiles. For a given device there would be 
one or more device profiles to handle process colour conversions and one or more named colour profiles to 
handle named colours.  
The namedColor2Tag provides a PCS and optional device representation for each named colour in a list of 
named colours. NamedColor profiles are device-specific in that their data is shaped for a particular device. 
There might be multiple NamedColor profiles to account for different consumables or multiple named colour 
vendors. The PCS representation is provided to support general colour management functionality. It is very 
useful for display and emulation of the named colours. 
When using a NamedColor profile with the device for which it is intended, the device representation of the 
colour specifies the exact device coordinates for each named colour, if available. The PCS representation in 
conjunction with the device’s Output profile can provide an approximation of these exact coordinates. The 
exactness of this approximation is a function of the accuracy of the Output profile and the colour management 
system performing the transformations. 
The combination of the PCS and device representations provides for flexibility with respect to accuracy and 
portability. 
8.10 Precedence order of tag usage 
8.10.1 General 
There are several methods of colour transformation that can function within a single CMM. If data for more 
than one method are included in the same profile, the following selection algorithm shall be used by the 
software implementation.