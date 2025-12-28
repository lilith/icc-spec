# 7.2.23 Bi‐Spectral PCS range field (bytes 110 to 115)

This field shall specify the spectral range of the incident light used for a spectrally‐based PCS when the 
spectralPCS signature field in the profile header indicates the use of Bi‐spectral reflectance. Otherwise 
this field shall be zero. 
Bi‐spectral reflectance characterizes of the interaction of light with a diffuse surface using a Donaldson 
matrix. The multiplication of such a matrix by a vector representing the illumination results in a vector 
representing the light reflected off the surface. Columns of a Donaldson matrix correspond to incident 
wavelengths of light and rows of a Donaldson matrix correspond to reflected wavelengths of light. 
Diagonal entries (where incident and reflected wavelengths are the same) correspond to spectral 
reflectance. Off diagonal entries (below the diagonal) represent the contribution of a change in the 
reflected light’s wavelength (typically due to fluorescence). Fluorescence occurs when light is absorbed 
and then re‐emitted at a longer wavelength.  Using Donaldson matrices to represent colours in an ICC 
profile allows for a more complete description of colour to be encoded than using only spectral 
reflectance or simple colorimetry.