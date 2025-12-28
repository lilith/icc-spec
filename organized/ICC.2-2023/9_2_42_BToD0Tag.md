# 9.2.42 BToD0Tag

Tag signature ‘B2D0’ (42324430h). 
Permitted tag types: multiProcessElementsType. 
This tag defines a colour transform from a spectrally‐based PCS (determined by the spectralPCS and PCS 
fields in the header) to Device. The spectralPCS header field shall be non‐zero when this tag is present. 
This tag defines a spectrally‐based PCS‐to‐device transform with the spectral PCS defined by the 
spectralPCS, spectralRange, and biSpectralRange fields in the profile header. It supports float32Number‐
encoded input range, output range and transform. As with the BToA0Tag, it defines a transform to achieve 
a 
perceptual 
rendering 
(see 
Table 30). 
The 
processing 
mechanism 
is 
described 
in 
multiProcessElementsType (see 10.2.16).

Table 30 — Profile classes and defined BToDx rendering intents 
Profile class 
BToD0Tag 
BToD1Tag 
BToD2Tag 
BToD3Tag 
Input 
Spectral PCS to 
device: perceptual 
Spectral PCS to 
device: media 
relative 
Spectral PCS to 
device: saturation 
Spectral PCS to 
device: absolute 
Display 
Spectral PCS to 
device: perceptual 
Spectral PCS to 
device: media 
relative 
Spectral PCS to 
device: saturation 
Spectral PCS to 
device: absolute 
Output 
Spectral PCS to 
device: perceptual 
Spectral PCS to 
device: media 
relative 
Spectral PCS to 
device: saturation 
Spectral PCS to 
device: absolute 
ColorSpace 
Spectral PCS to 
colour encoding: 
perceptual 
Spectral PCS to 
colour encoding: 
colorimetric 
Spectral PCS to 
colour encoding: 
saturation 
Spectral PCS to 
colour encoding: 
saturation 
Abstract 
Undefined 
Undefined 
Undefined 
Undefined 
DeviceLink 
Undefined 
Undefined 
Undefined 
Undefined 
NamedColor 
Undefined 
Undefined 
Undefined 
Undefined 
ColorEncodingSpace 
Undefined 
Undefined 
Undefined 
Undefined 
MultiplexIdentification 
Undefined 
Undefined 
Undefined 
Undefined 
MultiplexLink 
Undefined 
Undefined 
Undefined 
Undefined 
MultiplexVisualization 
Undefined 
Undefined 
Undefined 
Undefined