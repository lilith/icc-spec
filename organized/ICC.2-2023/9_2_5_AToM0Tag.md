# 9.2.5 AToM0Tag

Tag signature: ‘A2M0’ (41324d30h). 
Permitted tag type: multiProcessElementsType. 
This tag provides a transformation using a multiProcessElementsType (see Clause 11) tag that converts 
from device channel values to multiplex channel values. 
The number of data channels provided to the transform shall match the number of channels defined by 
the deviceColor field in the Profile header.

The number of data channels resulting from the transform shall match the number of channels associated 
with the MCS field in the Profile header. MCS connection shall result in multiplex channel values for 
channels with matching multiplex channel identifications (see 9.2.85) being passed to the appropriate 
MCS transform in the connecting profile. 
Channels in an AToM0Tag that have no match in the connecting profile MCS shall be ignored. 
9.2.6 brdfColorimetricParameter0Tag 
Tag signature: ‘bcp0’ (62637030h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for perceptual rendering. Specifically, it describes a 
BRDF model that transforms viewing angle, lighting angle, and Device or Colour Encoding to the 
colorimetric‐based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.7 brdfColorimetricParameter1Tag 
Tag signature: ‘bcp1’ (62637031h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for media‐relative colorimetric intent rendering. 
Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, and Device or Colour 
Encoding to the colorimetric‐based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.8 brdfColorimetricParameter2Tag 
Tag signature: ‘bcp2’ (62637032h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for colorimetric saturation intent rendering. 
Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, and Device or Colour 
Encoding to the colorimetric‐based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome  type  models  the  output  of  the  transform  subtag  shall  be the  number  of  parameters 
defined  by  the  BRDF  model  type.  For chromatic type models the number of output values shall be the

number of parameters defined by the BRDF model type multiplied by the number of channels implied by 
the PCS signature in the profile header. 
9.2.9 brdfColorimetricParameter3Tag 
Tag signature: ‘bcp3’ (62637033h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for absolute intent rendering. Specifically, it describes 
a BRDF model that transforms viewing angle, lighting angle, and Device or Colour Encoding to the 
colorimetric‐based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.10 brdfSpectralParameter0Tag 
Tag signature: ‘bsp0’ (62737030h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for perceptual rendering. Specifically, it describes a 
BRDF model that transforms viewing angle, lighting angle, and Device or Colour Encoding to the spectral‐
based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the subtag transform depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the spectral 
PCS signature in the profile header. 
9.2.11 brdfSpectralParameter1Tag 
Tag signature: ‘bsp1’ (62737031h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for media‐relative intent rendering. Specifically, it 
describes a BRDF model that transforms viewing angle, lighting angle, and Device or Colour Encoding to 
the spectral‐based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the subtag transform depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the spectral 
PCS signature in the profile header.

9.2.12 brdfSpectralParameter2Tag 
Tag signature: ‘bsp2’ (62737032h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for saturation intent rendering. Specifically, it describes 
a BRDF model that transforms viewing angle, lighting angle, and Device or Colour Encoding to the 
spectral‐based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the subtag transform depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the spectral 
PCS signature in the profile header. 
9.2.13 brdfSpectralParameter3Tag 
Tag signature: ‘bsp3’ (62737033h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the colorSpace signature in the profile header. 
The number of output channels of the subtag transform depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the spectral 
PCS signature in the profile header. 
9.2.14 brdfAToB0Tag 
Tag signature: ‘bAB0’ (62414230 h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve perceptual intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and Device or 
Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the profile header. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26. 
Table 26 — BRDF device channel encoding 
Input 
channel 
index 
Channel identification 
Encoding type 

Viewing azimuth angle Φr 
azimuthNumber 

Viewing zenith angle θr 
zenithNumber 

Lighting azimuth angle Φi 
azimuthNumber 

Lighting zenith angle θi 
zenithNumber

Table 26 (continued) 

Device channel 0 
  
… 
… 
  
4+N 
Device channel N‐1 
  
The output channels are defined by the encoding implied by the PCS field in the profile header. 
9.2.15 brdfAToB1Tag 
Tag signature: ‘bAB1’ (62414231h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve media‐relative colorimetric intent rendering in relation to 
viewing and lighting angles. Specifically, it describes the colour transform from viewing angle, lighting 
angle, and Device or Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the 
profile header. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26. 
The output channels are defined by the encoding implied by the PCS field in the profile header. 
If this tag is not present then relative BRDF‐based colorimetric processing shall be performed by using 
the absolute colorimetric brdfAToB3Tag and then adjusting the colorimetric PCS values by the media 
white point. 
9.2.16 brdfAToB2Tag 
Tag signature: ‘bAB2’ (62414232h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and Device or 
Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the profile header. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26. 
The output channels are defined by the encoding implied by the PCS field in the profile header. 
9.2.17 brdfAToB3Tag 
Tag signature: ‘bAB3’ (62414233h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve absolute intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and Device or 
Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the profile header. 
The number of input channels to this multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26.

The output channels are defined by the encoding implied by the PCS field in the profile header. 
If this tag is not present then relative BRDF‐based colorimetric processing shall be performed by using 
the relative colorimetric brdfAToB1Tag and then adjusting the colorimetric PCS values by the media 
white point. 
9.2.18 brdfBToA0Tag 
Tag signature: ‘bBA0’ (62424130 h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve perceptual intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and colorimetric‐
based PCS specified by the PCS field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the BRDF and device channels provided to the multiProcessElementsType are shown in Table 27. 
Table 27 — BRDF colorimetric encoding 
Input 
channel 
index 
Channel identification 
Encoding type 

Viewing azimuth angle Φr 
azimuthNumber 

Viewing zenith angle θr 
zenithNumber 

Lighting azimuth angle Φi 
azimuthNumber 

Lighting zenith angle θi 
zenithNumber 

PCS channel 0 
  
… 
… 
  
4+N 
PCS channel N‐1 
  
The number of output channels shall be the number of device channels defined by the colorSpace 
signature in the profile header. 
9.2.19 brdfBToA1Tag 
Tag signature: ‘bBA1’ (62424131h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve media‐relative colorimetric intent rendering in relation to 
viewing and lighting angles. Specifically, it describes the colour transform from viewing angle, lighting 
angle, and colorimetric‐based PCS specified by the PCS field in the profile header to Device or Colour 
Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the BRDF and device channels provided to the multiProcessElementsType are shown in Table 27. 
The output channels shall be the number of device channels defined by the colorSpace signature in the 
profile header.

If this tag is not present then relative BRDF‐based colorimetric processing shall be performed by first 
adjusting the colorimetric PCS values by the media white point and then using the absolute colorimetric 
brdfBToA3Tag. 
9.2.20 brdfBToA2Tag 
Tag signature: ‘bBA2’ (62424132h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and colorimetric‐
based PCS specified by the PCS field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the BRDF and device channels provided to the multiProcessElementsType are shown in Table 27. 
The output channels shall be the number of device channels defined by the colorSpace signature in the 
profile header. 
9.2.21 brdfBToA3Tag 
Tag signature: ‘bBA3’ (62424133h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve absolute intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and colorimetric‐
based PCS specified by the PCS field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the BRDF and device channels provided to the multiProcessElementsType are shown in Table 27. 
The output channels shall be the number of device channels defined by the colorSpace signature in the 
profile header. 
If this tag is not present then relative BRDF‐based colorimetric processing shall be performed by first 
adjusting the colorimetric PCS values by the media white point and then using the relative colorimetric 
brdfAToB1Tag. 
9.2.22 brdfBToD0Tag 
Tag signature: ‘bBD0’ (62424430 h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve perceptual intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and the spectral‐
based PCS specified by the spectralPCS field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero.

The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header. The order and 
encoding of the BRDF and device channels provided to the multiProcessElementsType are shown in 
Table 28. 
Table 28 — BRDF spectral encoding 
Input 
channel 
index 
Channel identification 
Encoding type 

Viewing azimuth angle Φr 
azimuthNumber 

Viewing zenith angle θr 
zenithNumber 

Lighting azimuth angle Φi 
azimuthNumber 

Lighting zenith angle θi 
zenithNumber 

Spectral PCS channel 0 
  
… 
… 
  
4+N 
Spectral PCS channel N‐1 
  
The output channels shall be the number of channels implied by the colorSpace signature in the profile 
header. 
9.2.23 brdfBToD1Tag 
Tag signature: ‘bBD1’ (62424431h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve relative intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and the spectral‐
based PCS specified by the spectralPCS field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header. The order and 
encoding of the BRDF and device channels provided to the multiProcessElementsType are shown in 
Table 28. 
The output channels shall be the number of channels implied by the colorSpace signature in the profile 
header. 
If this tag is not present then relative BRDF‐based spectral processing shall be performed by first 
adjusting the spectral PCS values by the spectral media white point and then using the absolute 
brdfDToB3Tag. 
9.2.24 brdfBToD2Tag 
Tag signature: ‘bBD2’ (62424432h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and the spectral‐
based PCS specified by the spectralPCS field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header.  The order and

encoding of the BRDF and device channels provided to the multiProcessElementsType are shown in 
Table 28. 
The output channels shall be the number of channels implied by the colorSpace signature in the profile 
header. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
9.2.25 brdfBToD3Tag 
Tag signature: ‘bBD3’ (62424433h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and the spectral‐
based PCS specified by the spectralPCS field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header. The order and 
encoding of the BRDF and device channels provided to the multiProcessElementsType are shown in 
Table 28. 
The output channels shall be the number of channels implied by the colorSpace signature in the profile 
header. 
If this tag is not present then relative BRDF‐based spectral processing shall be performed by using the 
relative brdfDToB1Tag and then adjusting the spectral PCS values by the spectral media white point. 
9.2.26 brdfDToB0Tag 
Tag signature: ‘bDB0’ (62444230 h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve perceptual intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and Device or 
Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
9.2.27 brdfDToB1Tag 
Tag signature: ‘bDB1’ (62444231h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve relative intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and Device or 
Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile. 
This use of this tag is not defined when the spectralPCS tag is set to zero.

The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
If this tag is not present then relative BRDF‐based spectral processing shall be performed by using the 
absolute brdfDToB3Tag and then adjusting the spectral PCS values by the spectral media white point. 
9.2.28 brdfDToB2Tag 
Tag signature: ‘bDB2’ (62444232h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and Device or 
Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
9.2.29 brdfDToB3Tag 
Tag signature: ‘bDB3’ (62444233h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing and lighting 
angles. Specifically, it describes the colour transform from viewing angle, lighting angle, and Device or 
Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the BRDF 
and device channels provided to the multiProcessElementsType are shown in Table 26. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
If this tag is not present then relative BRDF‐based spectral processing shall be performed by using the 
relative brdfDToB1Tag and then adjusting the spectral PCS values by the spectral media white point. 
9.2.30 brdfMToB0Tag 
Tag signature: ‘bMB0’ (624d4230h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for perceptual intent rendering using multiplex 
channels as input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, 
and Device or Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the profile 
header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header.

The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.31 brdfMToB1Tag 
Tag signature: ‘bMB1’ (624d4231h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for media‐relative rendering using multiplex channels 
as input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, and Device 
or Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the profile header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.32 brdfMToB2Tag 
Tag signature: ‘bMB2’ (624d4232h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for saturation intent rendering using multiplex 
channels as input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, 
and Device or Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the profile 
header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.33 brdfMToB3Tag 
Tag signature: ‘bMB3’ (624d4233h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for absolute‐colorimetric rendering using multiplex 
channels as input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, 
and Device or Colour Encoding to the colorimetric‐based PCS specified by the PCS field in the profile 
header. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of

parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.34 brdfMToS0Tag 
Tag signature: ‘bMS0’ (624d5330h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for perceptual intent rendering using multiplex 
channels as input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, 
and Device or Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile 
header. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.35 brdfMToS1Tag 
Tag signature: ‘bMS1’ (624d5331h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for media‐relative rendering using multiplex channels 
as input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, and Device 
or Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile header. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.36 brdfMToS2Tag 
Tag signature: ‘bMS2’ (624d5332h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for saturation intent rendering using multiplex 
channels as input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, 
and Device or Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile 
header. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header.

The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header. 
9.2.37 brdfMToS3Tag 
Tag signature: ‘bMS3’ (624d5333h). 
Permitted tag types: tagStructType of type brdfTransformStructure. 
This tag defines a BRDF model and its parameters for perceptual rendering using multiplex channels as 
input. Specifically, it describes a BRDF model that transforms viewing angle, lighting angle, and Device or 
Colour Encoding to the spectral‐based PCS specified by the spectralPCS field in the profile header. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
For the transform subtag of this structure, the number of input channels shall be the same as the number 
of channels implied by the MCS signature in the profile header. 
The number of output channels of the transform subtag depends on the type of BRDF model. For 
monochrome type models the output of the transform subtag shall be the number of parameters defined 
by the BRDF model type. For chromatic type models the number of output values shall be the number of 
parameters defined by the BRDF model type multiplied by the number of channels implied by the PCS 
signature in the profile header.