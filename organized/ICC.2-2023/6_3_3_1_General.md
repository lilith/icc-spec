# 6.3.3.1 General

This document allows for a spectrally‐based PCS to be defined for DToBx/BToDx tags using a spectralPCS 
signature field in the profile header. The use of DToBx/BToDx tags for colorimetric processing has been 
deprecated in this document. Additional header fields are also added to allow specification of spectral 
information used by the profile. 
A distinction is made between self‐emitting colours and non self‐emitting colours, here referred to as 
luminous colours and object colours. Luminous colours are characterized by their emission spectra, 
whereas for object colours reflectance or transmission spectra are used. These three types of spectra are 
referred to as object characterization spectra. 
Reflectance spectra are specified in relation to the perfect reflector whereas transmission spectra are 
related to a perfect transmitter. Therefore, both types of spectra can be seen as relative data. For emission 
spectra, Y tristimulus values correspond to luminance values, and hence these are regarded as absolute 
data. 
Different types of spectral data can be defined. In normal circumstances, only reflectance, transmission 
or emission spectra are used but in other circumstances additional data shall be provided according to 
the processing to be carried out. To represent bi‐spectral data, a Donaldson matrix is used and is specified 
by bi‐spectral data fields in the header.