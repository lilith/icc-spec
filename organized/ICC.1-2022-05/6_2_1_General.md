# 6.2.1 General

The colorimetric rendering intents operate on measurement-based colorimetric values as adapted to the PCS 
adopted white chromaticity. This adaptation, when required, shall be indicated in the chromaticAdaptationTag. 
Chromatic adaptation should be calculated using the linear Bradford model. Details of this model are provided 
in Annex E. 
NOTE 1 
The original measurement values can be determined from PCS values by applying the inverse chromatic 
adaptation transformation. This inversion is not usually performed. Since the PCS values are already adapted to the PCS 
adopted white chromaticity when constructing the profiles, neither the forward nor the inverse chromatic adaptation 
transforms need to be applied by the CMM in normal use of the profiles. 
For the other intents transformations shall be assumed to be specified relative to the PCS illuminant. However, 
for these transformations profiles are not required to specify any chromatic adaptation that may have been 
employed in the calculation of the transformation data. 
In transforms for the media-relative and ICC-absolute colorimetric intents, for Input profiles the PCS values may 
represent a colour rendering of the actual original captured. Likewise for Output profiles, the PCS values may 
be 
colour 
rendered 
by 
the 
output 
device 
to 
the 
actual 
medium. 
However, 
unless 
the 
colorimetricIntentImageStateTag is present, the PCS values resulting from such transforms shall be interpreted 
as the colorimetry of the original and reproduction, regardless of whether such colorimetry is the actual 
colorimetry. If the colorimetricIntentImageStateTag is present, then the interpretation of the colorimetry of the 
resulting PCS values shall be according to the value recorded in that tag. 
NOTE 2 
All PCS colorimetry is picture-referred unless otherwise indicated in the colorimetricIntentImageStateTag.