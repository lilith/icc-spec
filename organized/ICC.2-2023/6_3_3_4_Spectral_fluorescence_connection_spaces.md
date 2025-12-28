# 6.3.3.4 Spectral fluorescence connection spaces

The characterization of the interaction of light with a diffuse surface can be accomplished using a 
Donaldson matrix. The multiplication of such a matrix by a vector representing the illumination results 
in a vector representing the light reflected off the surface. Columns of a Donaldson matrix correspond to 
incident wavelengths of light and rows of a Donaldson matrix correspond to reflected wavelengths of 
light. Diagonal entries (where incident and reflected wavelengths are the same) correspond to spectral 
reflectance. Off diagonal entries (below the diagonal) represent the contribution of a change in the 
reflected light’s wavelength (typically due to fluorescence). Fluorescence occurs when light is absorbed 
and then re‐emitted at a longer wavelength. Using Donaldson matrices to represent colours in an ICC 
profile allows for a more complete description of colour to be encoded than using only spectral 
reflectance or simple colorimetry. Examples of various spectral calculations can be found in Annex A. 
However, directly encoding a Donaldson matrix in a profile can be inefficient. For example, if 
41 wavelengths are used to represent an illuminant (300 nm to 700 nm with a 10 nm interval) and 31 
wavelengths are used to represent the reflected light (400 nm to 700 nm with a 10 nm interval) then a 
corresponding Donaldson matrix encodes 31 × 41 = 1 271 entries.  However, most of the off‐diagonal 
entries are zero with the only entries with non‐zero data for fluorescent terms. By using a sparse matrix 
encoding (which only encodes non‐zero entries of a matrix), large profile files can be avoided while 
simultaneously reducing processing overhead because fewer computations need to be performed. This 
results in a compression of information and requires that interpolation and application of the matrices 
be carried out correctly. 
When using Donaldson matrices to represent colour values in a colour LUT, intermediate matrices shall 
be determined (using interpolation) to establish the intermediate “colour”. However, since a Donaldson 
matrix is associated with a single combination of device code values, interpolation between matrices 
associated with different device code values needs to be performed to estimate a Donaldson matrix for 
intermediate device code values.

The use of a single sparse matrix LUT encoding can be used in two contexts. The first is in a tag containing 
a single dimensional array of sparse matrices representing different tint values of a single colour (used 
by NamedColors). The second is a multi‐dimensional table of sparse matrices in the context of a multi‐
process element which is useful for characterizing a device using Donaldson matrices for each possible 
input combination. 
Normally colour lookup tables (CLUTs) define multiple output samples for each input coordinate in 
lookup table. A sparse matrix expands the meaning of the output colour samples being passed around in 
a CMM. When sparse matrices are implied by a colour space the array of colour samples should instead 
be interpreted as using a sparse matrix encoding. The number of samples defined in a sparse matrix 
colour space establishes the upper limit to the number of matrix entries that can be encoded. A 
compressed row order encoding of sparse matrices is utilized. This encoding format allows for efficient 
interpolation of matrices as well as efficient multiplication of vectors by sparse matrices.