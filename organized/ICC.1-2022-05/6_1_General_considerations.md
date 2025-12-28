# 6.1 General considerations

The PCS is the reference colour space in which colours are encoded in order to provide an interface for 
connecting source and destination transforms. The PCS values constitute an encoding of a CIE colorimetric 
specification. 
Four rendering intents are specified in this ICC specification: 
a) 
ICC-absolute colorimetric; 
b) 
media-relative colorimetric; 
c) 
perceptual; 
d) 
saturation. 
Each represents a type of colour rendering (mapping of colour values) that is useful for various imaging 
workflows. The colorimetric intents preserve the colorimetry of in-gamut colours at the expense of out-of-gamut 
colours. The mapping of out-of-gamut colours is not specified but should be consistent with the intended use of 
the transform. The perceptual and saturation rendering intents modify colorimetric values to account for any 
differences between devices, media, and viewing conditions. 
The requirements for these rendering intents are given in 6.2 and discussed further in Annex D. 
Profiles are required to contain transformations for one, or more, of these rendering intents. Clause 6 specifies 
which rendering intents are required, and which are optional, for the various classes of profiles.

NOTE 
When present, the colorimetricIntentImageStateTag indicates the image state of the colorimetry produced by 
the colorimetric intent transforms.