# 9.2.79 DToB2Tag

Tag signature ‘D2B2’ (44324232h). 
Permitted tag types: multiProcessElementsType. 
This tag has a different behaviour to the DToB2Tag in ISO 15076‐1. It defines a colour transform from 
device to a spectrally‐based PCS (determined by the spectralPCS field in the header). When this tag is 
present, the spectralPCS header field shall be non‐zero. This tag defines a device to spectrally‐based PCS 
transform with the spectral PCS defined by the spectralPCS, spectralRange, and biSpectralRange fields in 
the profile header. It supports float32Number‐encoded input range, output range and transforms. As with 
the AToB0Tag, it defines a transform to achieve a saturation rendering. The processing mechanism is 
described in multiProcessElementsType (see 10.2.16).