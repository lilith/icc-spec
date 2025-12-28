# 9.2.43 BToD1Tag

Tag signature ‘B2D1’ (42324431h). 
Permitted tag types: multiProcessElementsType. 
This tag defines a colour transform from a spectrally‐based PCS (determined by the spectralPCS and PCS 
fields in the header) to Device. The spectralPCS header field shall be non‐zero when this tag is present. 
This tag defines a spectrally‐based PCS to device transform with the spectral PCS defined by the 
spectralPCS, spectralRange, and biSpectralRange fields in the profile header. It supports float32Number‐
encoded input range, output range and transform. As with the BToA0Tag, it defines a transform to achieve 
a media relative rendering (see Table 30). The processing mechanism is described in 
multiProcessElementsType (see 10.2.16). 
If this tag is not present then relative processing shall be performed by adjusting the PCS values by the 
media white point and then using the absolute rendering BToD3Tag.