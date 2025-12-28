# 8.10 NamedColor profile

In addition to the tags listed in 8.2 a NamedColor profile shall contain the following tag: namedColorTag 
(see 9.2.99). 
NamedColor profiles can be thought of as sibling profiles to device profiles. For a given device there would 
be one or more device profiles to handle process colour conversions and one or more named colour 
profiles to handle named colours. 
The namedColorTag provides a combination of PCS, spectral PCS and optional device representation for 
each named colour in a list of named colours. NamedColor profiles can be device specific in that their data 
are shaped for a particular device. There might be multiple NamedColor profiles to account for different 
consumables or multiple named colour vendors. The PCS and spectral PCS representations are provided 
to support general colour management functionality, and are useful for display and emulation of the 
named colours. 
When using a NamedColor profile with the device for which it is intended, the device representation of 
the colour specifies the exact device coordinates for each named colour, if available. The PCS and spectral 
PCS representations in conjunction with the device’s output profile can provide an approximation of 
these exact coordinates. The exactness of this approximation is a function of the accuracy of the output 
profile and the colour management system performing the transformations. 
The combination of the PCS, spectral PCS and device representations provides for flexibility with respect 
to accuracy and portability. 
Additional information about NamedColor profiles can be found in Annex D.