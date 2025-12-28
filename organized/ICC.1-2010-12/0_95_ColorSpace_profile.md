# 0.95  ColorSpace profile 

8.5.3 Monochrome Output profiles 
In addition to the tags listed in 8.2 a monochrome Output profile shall contain the following tag: 
⎯ grayTRCTag (see 9.2.29). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in a monochrome Output profile. If these are 
present, their usage shall be as defined in Table 25 (see 9.1). 
The computational model supported by the grayTRCTag shall be that defined in F.2. 
8.6 DeviceLink profile 
A DeviceLink profile shall contain the following tags: 
⎯ profileDescriptionTag (see 9.2.41); 
⎯ copyrightTag (see 9.2.21);  
⎯ profileSequenceDescTag (see 9.2.42); 
⎯ AToB0Tag (see 9.2.1); 
⎯ colorantTableTag (see 9.2.18) which is required only if the data colour space field is xCLR, where x is 
hexadecimal 2 to F (see 7.2.6); 
⎯ colorantTableOutTag (see 9.2.19), required only if the PCS field is xCLR, where x is hexadecimal 2 to F 
(see 7.2.6) 
This profile contains a pre-evaluated transform that cannot be undone, which represents a one-way link or 
connection between devices. It does not represent any device model nor can it be embedded into images. 
The single AToB0Tag may contain data for any one of the four possible rendering intents. The rendering 
intent used is indicated in the header of the profile. 
The data colour space field (see 7.2.6) in the DeviceLink profile will be the same as the data colour space field 
of the first profile in the sequence used to construct the device link. The PCS field (see 7.2.7) will be the same 
as the data colour space field of the last profile in the sequence.  
If the data colour space field is set to xCLR, where x is hexadecimal 2 to F, the colorantTableTag (9.2.18) is a 
required tag to specify the names and PCSLAB values of the input colorants (Table 19), as these names are 
not otherwise implicit in the choice of the colour space. These colorants represent the input values of the 
profile.  
Correspondingly, if the PCS field is set to xCLR where x is hexadecimal 2 to F, the colorantTableOutTag 
(9.2.19) is required, and represents the output colorants (Table 19). Only PCSLAB values are permitted.  
A DeviceLink profile may contain a DToB0Tag (see 9.2.24). 
NOTE 
The colorantOrderType tag ‘clro’ specifies the laydown order of the output colorants.  
 
8.7 ColorSpace profile 
In addition to the tags listed in 8.2, a ColorSpace profile shall contain the following tags: 
⎯ BToA0Tag (see 9.2.6); 
⎯ AToB0Tag (see 9.2.1).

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