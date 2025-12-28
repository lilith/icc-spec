# 4.2 Extended basic type listing

4.2.1 azimuthNumber 
An azimuthNumber corresponds to an azimuth angle for BRDF and directional transformations. It shall 
be encoded as a floating point number that is provided as input to a multiProcessElementsType in any of 
the BRDF function tags (brdfAToB0Tag, brdfAToB1Tag, brdfAToB2Tag, brdfAToB3Tag, brdfBToA0Tag, 
brdfBToA1Tag, 
brdfBToA2Tag, 
brdfBToA3Tag, 
brdfBToD0Tag, 
brdfBToD1Tag, 
brdfBToD2Tag, 
brdfBToD3Tag, brdfDToB0Tag, brdfDToB1Tag, brdfDToB2Tag, brdfDToB3Tag, directionalAToB0Tag, 
directionalAToB1Tag, 
directionalAToB2Tag, 
directionalAToB3Tag, 
directionalBToA0Tag, 
directionalBToA1Tag, 
directionalBToA2Tag, 
directionalBToA3Tag, 
directionalBToD0Tag, 
directionalBToD1Tag, 
directionalBToD2Tag, 
directionalBToD3Tag, 
directionalDToB0Tag, 
directionalDToB1Tag, directionalDToB2Tag, directionalDToB3Tag). 
The azimuthNumber encoding range shall be from 0,0 to 1,0, with 0,0 representing −180,0 degrees and 
1,0 representing +180,0 degrees. Figure 1 shows the azimuth angle in relation to the normal and zenith 
angles.

Key 
a 
surface normal 
b 
lighting/viewer 
c 
zenith angle 
d 
azimuth angle 
Figure 1 — Normal, zenith and azimuth angles 
4.2.2 float16Number 
A float16Number shall be a half‐precision 16‐bit floating‐point number as specified in IEEE 754, 
excluding infinities and “not a number” (NaN) values. 
NOTE 1 
A 16‐bit IEEE 754 floating‐point number has a 5‐bit exponent and a 10‐bit mantissa. 
NOTE 2 
Although infinities and NaN values are not stored in the ICC profile, such values can occur as a result of 
CMM computations. 
4.2.3 float64Number 
A float64Number shall be a double‐precision 64‐bit floating‐point number as specified in IEEE 754, 
excluding infinities, and “not a number” (NaN) values. 
NOTE 1 
A 64‐bit IEEE 754 floating‐point number has an 11‐bit exponent and a 52‐bit mantissa. 
NOTE 2 
Although infinities and NaN values are not stored in the ICC profile, such values can occur as a result of 
CMM computations. 
4.2.4 horizontalNumber 
A horizontalNumber corresponds to the horizontal relative position of a viewing field for directional 
transformations. It shall be encoded as a floating point number that is provided as input to a 
multiProcessElementsType 
in 
any 
of 
the 
directional 
function 
tags 
(directionalAToB0Tag, 
directionalAToB1Tag, 
directionalAToB2Tag, 
directionalAToB3Tag, 
directionalBToA0Tag, 
directionalBToA1Tag, 
directionalBToA2Tag, 
directionalBToA3Tag, 
directionalBToD0Tag, 
directionalBToD1Tag, 
directionalBToD2Tag, 
directionalBToD3Tag, 
directionalDToB0Tag, 
directionalDToB1Tag, directionalDToB2Tag, directionalDToB3Tag). 
The horizontalNumber encoding range shall be from −1,0 to 1,0 with −1,0 representing the leftmost 
position, 0,0 representing the center and 1,0 representing the rightmost position. 
4.2.5 interpolationHintType 
An interpolationHintType provides additional guidance for interpolating multi‐dimensional colour 
lookup tables (CLUTs).  The possible values for an interpolationHintType are found in Table 1. 
Table 1 — intepolationHintType values 
value 
Desired interpolation 

No recommended interpolation 

Trilinear interpolation 

3D tetrahedral interpolation 
 
In Table 1, trilinear interpolation refers to any method whereby the grid points forming a hypercube in 
the input colour space are extracted according to the input value and used to calculate an output value, 
using the distance from the input value to the grid points as weights.

Tetrahedral interpolation refers to any method whereby 4 grid points forming a tetrahedron in the input 
colour space are extracted according to the input value and used to calculate an output value, using the 
distance from the input value to the grid points as weights. 
To ensure that the neutral axis is uniformly interpolated, tetrahedral partitioning schemes should be 
based on the bounding cube and should include an edge which subtends from the grid point with the 
lowest LUT index values within the bounding cube to the grid point with the highest LUT index values 
within the bounding cube.