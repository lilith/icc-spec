# 7.2.22 Spectral PCS range field (bytes 104 to 109)

This field shall specify the spectral range used for a spectrally‐based PCS when the spectralPCS signature 
field in the profile header is non‐zero. If the spectralPCS field is zero then this field shall be zero. 
Spectra are normally represented according to their canonical basis, i.e. the spectrum is sampled at equal 
intervals along the wavelength axis. The wavelength range is represented by a start wavelength (S), end 
wavelength (E) and number of steps (n). The wavelength interval between steps is given by Formula (4). 
I = (E − S)/(n − 1) 
(4)

Unless otherwise specified, spectral data in all tags shall be uniformly sampled, with a given start, end 
wavelength and number of steps as defined by this field. The dimensions and range of the spectra in the 
different tags shall be defined consistently. For normal spectra, this means that the spectral dimension of 
object characterization spectra shall be the same.