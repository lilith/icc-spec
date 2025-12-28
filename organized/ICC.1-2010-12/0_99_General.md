# 0.99  General 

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

8.10.2 Input, display, output, or colour space profile types 
For input, display, output, or colour space profile types, the precedence order of the tag usage for a 
designated rendering intent shall be the following. 
a) 
Use the BToD0Tag, BToD1Tag, BToD2Tag, BToD3Tag, DToB0Tag, DToB1Tag, DToB2Tag, or 
DToB3Tag designated for the rendering intent if the tag is present, except where this tag is not needed or 
supported by the CMM (if a particular processing element within the tag is not supported the tag is not 
supported). 
b) 
Use the BToA0Tag, BToA1Tag, BToA2Tag, AToB0Tag, AToB1Tag, or AToB2Tag designated for the 
rendering intent if present, when the tag in a) is not used. 
c) 
Use the BToA0Tag or AToB0Tag if present, when the tags in a) and b) are not used. 
d) 
Use 
TRCs 
(redTRCTag, 
greenTRCTag, 
blueTRCTag, 
or 
grayTRCTag) 
and 
colorants 
(redMatrixColumnTag, greenMatrixColumnTag, blueMatrixColumnTag) when tags in a), b), and c) are not 
used. 
See Table 25. 
8.10.3 DeviceLink or Abstract profile types 
For DeviceLink or Abstract profile types, the precedence order of the tag usage shall be: 
a) 
Use the DToB0Tag if present, except where this tag is not needed or supported by the CMM (if a 
particular processing element within the tag is not supported the tag is not supported). 
b) 
Use the AToB0Tag if the DToB0Tag is not used. 
See Table 25. 

Tag definitions 
9.1 General 
The public tags currently defined by the ICC are listed in 9.2 in alphabetical order. All tags, including private 
tags, have as their first four bytes a tag signature to identify to profile readers what kind of data is contained 
within a tag. Each entry in 9.2 contains the tag signatures that shall be used for that tag, the permitted tag 
types for each tag (see Clause 10), and a brief description of the purpose of each tag. A short form tabular 
listing of all publicly available tags is given in Table G.13. 
These individual tags are used to create all possible profiles. The tag signature indicates only the type of data 
and does not imply anything about the use or purpose for which the data is intended. Clause 8 specifies the 
tags that shall be included for each type of profile. Any other tag in 9.2 may be used as an optional tag as long 
as they are not specifically excluded in the definition of a profile class. 
The interpretation of some tags is context dependent. This dependency is described in Table 25 which 
provides a useful summary of the rendering intent associated with each of the main profile classes and 
models. The term “undefined” means that the use of the tag in that situation is not specified by the ICC. The 
ICC recommends that such tags not be included in profiles. If the tag is present, its use is implementation 
dependent. In general, the BToAxTags represent the inverse operation of the AToBxTags. Note that the 
AToB1Tag and BToA1Tag are used to provide both of the colorimetric intents. 
The AToBxTags and BToAxTags represent a model that can include a multi-dimensional lookup table. These 
models are described in detail in 10.8, 10.9, 10.10 and 10.11