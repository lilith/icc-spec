# 0.27  Media-relative colorimetric intents 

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