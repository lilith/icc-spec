# 8.9 NamedColor profile

In addition to the tags listed in 8.2, a NamedColor profile shall contain the following tag: 
 namedColor2Tag (see 9.2.35). 
NamedColor profiles can be thought of as sibling profiles to device profiles. For a given device there would be 
one or more device profiles to handle process colour conversions and one or more named colour profiles to 
handle named colours.  
The namedColor2Tag provides a PCS and optional device representation for each named colour in a list of 
named colours. NamedColor profiles are device-specific in that their data is shaped for a particular device. 
There might be multiple NamedColor profiles to account for different consumables or multiple named colour 
vendors. The PCS representation is provided to support general colour management functionality. It is very 
useful for display and emulation of the named colours. 
When using a NamedColor profile with the device for which it is intended, the device representation of the colour 
specifies the exact device coordinates for each named colour, if available. The PCS representation in 
conjunction with the device’s Output profile can provide an approximation of these exact coordinates. The 
exactness of this approximation is a function of the accuracy of the Output profile and the colour management 
system performing the transformations. 
The combination of the PCS and device representations provides for flexibility with respect to accuracy and 
portability.