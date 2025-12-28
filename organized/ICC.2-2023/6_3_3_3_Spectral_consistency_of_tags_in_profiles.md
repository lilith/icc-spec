# 6.3.3.3 Spectral consistency of tags in profiles

Apart from measurement files embedded in profiles, spectral data in all other tags are assumed to be 
sampled at uniform intervals, with a given start, end wavelength and number of steps. The dimensions 
and range of the spectra in the different tags have to be defined consistently. For normal spectra, it means 
that the spectral dimension of object characterization spectra have to be the same. If the object 
characterization spectra are defined by the Donaldson matrix, the Donaldson matrix has to be an nXm 
matrix with m defined internally in the corresponding colour table. For multiple spectra, suppose k, the 
object characterization spectra are a column vector with length kXn in the colour tables, but after 
processing also n dimensional spectra are obtained. 
The spectral type of the object characterization spectra is defined in the profile header. 
Tags containing measurement files are seen as separate entities and hence the previous conditions do 
not have to be fulfilled.