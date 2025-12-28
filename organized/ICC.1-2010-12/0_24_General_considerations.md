# 0.24  General considerations 

4.14 XYZNumber 
An XYZNumber is a set of three fixed signed 4-byte (32-bit) quantities used to encode CIEXYZ, nCIEXYZ, and 
PCSXYZ tristimulus values where byte usage is assigned as specified in Table 8. Although the CIE specifies 
that for reflecting and transmitting media Y should be normalized such that it has the value 100,0 for the 
perfect diffusing reflector or transmitter, in this 
, for reasons of coding efficiency, Y is 
specified such that it has the value 1,0 for the perfect diffusing reflector or transmitter for nCIEXYZ. 
ICC specification
NOTE 1 
Signed numbers are employed for this type to accommodate negative values arising during calculations. 
Table 8 — XYZNumber 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

CIEXYZ X, nCIEXYZ X, or PCSXYZ X 
s15Fixed16Number 
4 to 7 

CIEXYZ Y, nCIEXYZ Y, or PCSXYZ Y 
s15Fixed16Number 
8 to 11 

CIEXYZ Z, nCIEXYZ Z, or PCSXYZ Z 
s15Fixed16Number 
 
4.15 Seven-bit ASCII 
Alpha-numeric values, and other input and output codes, shall conform to the American Standard Code for 
Information Interchange (ASCII) specified in ISO/IEC 646. 

Conformance 
Any colour management system, application, utility or device driver that claims conformance with this ICC 
profile-generating software and/or hardware that claims conformance with this ICC specification shall have 
the ability to create profiles as they are defined in this ICC specification. ICC conforming software shall use 
the ICC profiles in an appropriate manner. 
specification shall have the ability to read the profiles as they are defined in this ICC specification. Any  
This 
 requires that signatures for CMM type, device manufacturer, device model, profile tags 
and profile tag types shall be registered to ensure that all profile data is uniquely defined. The registration 
authority for these data is the ICC Technical Secretary. 
ICC specification
NOTE 
See the ICC Web Site (www.color.org) for contact information. 

Profile connection space, rendering intents, and device encoding 
6.1 General considerations 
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
workflows. The colorimetric intents preserve the colorimetry of in-gamut colours at the expense of out-of-
gamut colours. The mapping of out-of-gamut colours is not specified but should be consistent with the 
intended use of the transform. The perceptual and saturation rendering intents modify colorimetric values to 
account for any differences between devices, media, and viewing conditions. 
The requirements for these rendering intents are given in 6.2 and discussed further in Annex D. 
Profiles are required to contain transformations for one, or more, of these rendering intents. Clause 6 specifies 
which rendering intents are required, and which are optional, for the various classes of profiles.  
NOTE 
When present, the colorimetricIntentImageStateTag indicates the image state of the colorimetry produced by 
the colorimetric intent transforms. 
6.2 Rendering intents 
6.2.1 General 
The colorimetric rendering intents operate on measurement-based colorimetric values as adapted to the PCS 
adopted white chromaticity. This adaptation, when required, shall be indicated in the chromaticAdaptationTag. 
For the purposes of this 
, chromatic adaptation should be calculated using the linear 
Bradford model. Details of this model are provided in Annex E. 
ICC specification
NOTE 1 
The original measurement values can be determined from PCS values by applying the inverse chromatic 
adaptation transformation. This inversion is not usually performed. Since the PCS values are already adapted to the PCS 
adopted white chromaticity when constructing the profiles, neither the forward nor the inverse chromatic adaptation 
transforms need to be applied by the CMM in normal use of the profiles. 
For the other intents transformations shall be assumed to be specified relative to the PCS illuminant. However, 
for these transformations profiles are not required to specify any chromatic adaptation that may have been 
employed in the calculation of the transformation data. 
In transforms for the media-relative and ICC-absolute colorimetric intents, for Input profiles the PCS values 
may represent a colour rendering of the actual original captured. Likewise for Output profiles, the PCS values 
may be colour rendered by the output device to the actual medium. However, wherever ICC profiles are used, 
unless the colorimetric intent image state tag is present, the PCS values resulting from such transforms shall 
be interpreted as the colorimetry of the original and reproduction, regardless of whether such colorimetry is 
the actual colorimetry. If the colorimetric intent image state tag is present, then the interpretation of the 
colorimetry of the resulting PCS values shall be according to the value recorded in that tag. 
NOTE 2 
All PCS colorimetry is picture-referred unless otherwise indicated in the colorimetric intent image state tag. 
6.2.2 Media-relative colorimetric intents 
Transformations for this intent shall re-scale the in-gamut, chromatically adapted tristimulus values such that 
the white point of the actual medium is mapped to the PCS white point (for either input or output) as defined in 
6.3.2. 
NOTE 
Transforms for the media-relative colorimetric intent represent media-relative measurements of the captured 
original (for Input profiles), or media-relative colour reproductions produced by the output device (for Output profiles) 
unless otherwise indicated in the colorimetricIntentImageStateTag. 
6.2.3 ICC-absolute colorimetric intent 
Transformations for this intent shall leave the chromatically adapted nCIEXYZ tristimulus values of the 
in-gamut colours unchanged.