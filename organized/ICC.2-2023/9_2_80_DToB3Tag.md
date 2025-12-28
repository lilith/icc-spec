# 9.2.80 DToB3Tag

Tag signature ‘D2B3’ (44324233h). 
Permitted tag types: multiProcessElementsType. 
This tag has a different behaviour to the DToB3Tag in ISO 15076‐1. It defines a colour transform from 
device to a spectrally‐based PCS (determined by the spectralPCS field in the header). When this tag is 
present, the spectralPCS header field shall be non‐zero. This tag defines a device to spectrally‐based PCS 
transform with the spectral PCS defined by the spectralPCS, spectralRange, and biSpectralRange fields in 
the profile header. It supports float32Number‐encoded input range, output range and transforms. As with 
the AToB0Tag, it defines a transform to achieve an absolute rendering. The processing mechanism is 
described in multiProcessElementsType (see 10.2.16). 
If this tag is not present then absolute colorimetric processing shall be performed by using the relative 
DToB1Tag and then adjusting the PCS values by the media white point. 
9.2.81 gamutBoundaryDescription0Tag 
Tag signature: ‘gbd0’ (67626430h). 
Permitted tag types: gamutBoundaryDescriptionType. 
This tag defines the gamut boundary of the reference medium gamut that was used for the creation of the 
perceptual transform. 
9.2.82 gamutBoundaryDescription1Tag 
Tag signature: ‘gbd1’ (67626431h). 
Permitted tag types: gamutBoundaryDescriptionType. 
This tag defines the gamut boundary for the relative colorimetric transform. 
9.2.83 gamutBoundaryDescription2Tag 
Tag signature: ‘gbd2’ (67626432h). 
Permitted tag types: gamutBoundaryDescriptionType. 
This tag defines the gamut boundary for the saturation intent transform. 
9.2.84 gamutBoundaryDescription3Tag 
Tag signature: ‘gbd3’ (67626433h). 
Permitted tag types: gamutBoundaryDescriptionType.

This tag defines the gamut boundary for the absolute colorimetric intent transform. The presence of the 
DToB3 or BToD3 tags may require a gamut boundary description that is different from 
gamutBoundaryDescription1Tag.