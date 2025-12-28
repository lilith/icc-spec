# 13.2 Tag array identifier type listing

13.2.1 namedColorArray 
Array Type Identifier: 'ncol' (6e636f6ch). 
A namedColorArray shall contain an array of tintZeroStructure and namedColorStructure elements. 
Information related to a named colour can include PCS and as optional device representation for a list of 
named colours. The first element in the array shall be a tintZeroStructure which corresponds to colour 
values when a zero tint of any named colour is used. See 12.2.7 for a complete description of contents and 
usage of a tintZeroStructure. Succeeding elements shall be defined as a namedColorStructure. See 12.2.5 
for a complete description of contents and usage of a namedColorStructure. The namedColorArray is 
utilized by the namedColorTag (see 9.2.99). 
13.2.2 profileInfoArray 
Array Type Identifier: 'pinf' (70696e66h). 
A profileInfoArray shall contain an array of profileInfoStructure structures that each contain information 
about a single profile. The successive elements of the array provide a description of the successive profiles 
in 
a 
sequence 
from 
source 
to 
destination. 
A 
profileInfoArray 
is 
utilized 
by 
the 
profileSequenceInformationTag (see 9.2.102) which is typically used with the DeviceLink profile. See 
12.2.6 for a complete description of contents and usage of a profileInfoStructure. 
13.2.3 tagStructArray 
Array Type Identifier: 'tags ' (74606773h). 
A tagStructArray shall contain an array of structures of type tagStructType that each contain multiple tag 
elements. The public tagStructTypes defined by ICC are listed in Clause 12. All tag structures in the array 
shall be of the same tagStructType and have the same structure type signature.

Annex A 
(informative) 
 
Elemental calculations and inter‐PCS operations 
A.1 Elemental calculations 
A.1.1 General overview 
The inter‐PCS operations are described in A.2. These operations use the elemental calculations defined 
in A.1 to convert between the various supported PCS encodings. Nearly all of the operations can be 
represented as a linear matrix operation resulting in the ability to concatenate the calculations used in 
performing inter‐PCS operations. 
The process of converting spectral reflectance/transmission to tristimulus (colorimetric) values can be 
subdivided into transform steps from incident light to reflected/transmitted light to observer/sensor 
capture of reflected/transmitted light. This subdivision allows for both resampling of spectral data to 
match illuminant and observer spectralRange requirements and providing building blocks for 
constructing conversions between the various types of spectral PCS data. 
A.1.2 Spectral resampling 
A spectralRange defines the start wavelength, end wavelength, and total number of equally‐spaced steps. 
Spectral reflectance, transmission, emission, radiance, as well as illuminant, and observer are specified 
using a spectral Range. The spectral Range for a fluorescent PCS defines both a spectralInputRange as 
well as a spectralOutputRange. 
Spectral operations on spectral vector data require that the spectralRanges of the data being operated on 
are the same. When they are not the same, resampling is performed. Spectral resampling is performed 
using linear interpolation of input wavelengths for each resulting wavelength. When a wavelength is 
extended on either end of the range, the value for the extension is defined by the value for the wavelength 
closest to the extended wavelength. 
This approach of spectral resampling results allows resampling to be performed as a matrix operation. 
The example in Formula (A.1) (greatly reduced for example purposes only) shows resampling of 400 nm 
to 700 nm with 4 intervals to 350 nm to 750 nm with 9 intervals: 










































































0,5
0,5

0,5
0,5

0,5
0,5

R
R
R
R
R
R
R
R
R
R
R
R
R
 
(A.1) 
where Rλ is the spectral value (reflectance) at wavelength λ. 
This method of spectral resampling can be applied to reflectance, transmission, emission, radiance, or 
irradiance vectors.

A.1.3 Reflectance/transmission to radiance/emission 
The conversion of reflectance/transmission to radiance/emission represents incident light from an 
illuminant being reflected or transmitted by the object represented by the reflectance/transmission data. 
The conversion of a reflectance/transmission vector to a radiance/emission vector can be represented 
as the scalar product of a reflectance/transmission vector and a vector for the illuminant. 
This requires that the vectors for the illuminant and reflectance/transmission share the same 
scalarRange. 
This conversion is represented in Formula (A.2): 




E
S
R  
(A.2) 
where 
  
Eλ is radiance/emission at wavelength λ; 
  
Sλ 
is illuminant emission at wavelength λ; 
  
Rλ is reflectance/transmission at wavelength λ. 
Alternatively, this can be represented with the matrix/vector Formula (A.3): 

e Sr  
(A.3) 
where 
  
e 
is the resulting radiance/emission vector; 
  
S 
is a diagonal matrix containing illuminant emissions; 
  
r 
is the starting reflectance/transmission vector. 
A.1.4 Fluorescence to radiance/emission 
The conversion of fluorescence to emitted radiance represents incident light from an illuminant being 
reflected (or transmitted) with fluorescence by the object represented by the fluorescence data. 
Fluorescence data are represented by a Donaldson matrix, and the application of a Donaldson matrix to 
a vector representing the illuminant emission results in a vector of light radiated from the object. 
The number of columns corresponds to the spectralRange of the source illuminant, and the number of 
rows corresponds to the spectralRange of the resulting radiance/emission. 
 
 
 
 
 
 
 
 
 
 
This is represented by the matrix Formula (A.4):








































































1,1
1,

,1
,
...
.
...
.
:
...
:
.
.
...
:
:
...
m
n
n m
n
m
E
S
D
D
E
S
D
D
E
S
 
(A.4) 
where 
  
Sj 
is the starting illuminant emission value for the jth wavelength; 
  
Di,j is the i,jth element of the Donaldson matrix with dimension n × m; 
  
Ej 
is the resulting radiance/emission vector for the ith wavelength. 
A.1.5 Radiance/emission to reflection/transmission 
The conversion of radiance/emission to reflectance/transmission represents the factoring out of the 
incident light from the light being reflected or transmitted by the object. The conversion of a 
radiance/emission vector to a reflectance/transmission vector can be represented as scalar product of a 
reflectance/transmission vector and a vector containing reciprocals of the illuminant emission values for 
each wavelength. Because a reciprocal of the source illuminant values for each wavelength is used this 
requires that the source illuminant values are non‐zero. If any of the source illuminant values are zero 
then Reflectance/Transmission cannot be determined. 
This requires that the vectors for the illuminant and reflectance/transmission share the same 
scalarRange. 
The conversion is represented in Formula (A.5): 










R
E
S
 
(A.5) 
where 
  
Rλ is reflectance (or transmittance) at wavelength λ; 
  
Sλ is illuminant power at wavelength λ; 
  
Eλ is emitted radiance at wavelength λ. 
Alternatively this can be represented with Formula (A.6): 



r
S
e  
(A.6) 
where 
  
e 
is the emitted radiance vector; 
  
S−1 
is a diagonal matrix containing reciprocals of illuminant power; 
  
r 
is the starting reflectance (or transmittance) vector. 
 
 
A.1.6 Intensity radiance/emission to XYZ colorimetry

The conversion of radiance/emission intensities to XYZ colorimetry represents the application of CMFs 
to the radiance/emission data. This can be represented by applying a matrix containing the CMF to a 
vector containing the radiance/emission data. The resulting tristimulus values are expressed as absolute 
intensities since no relative white point is taken into consideration. 
This requires that the spectralRange of the radiance/emission data matches the spectral range of the 
CMF. 
This conversion is represented by Formula (A.7): 







































...

...
.
...
:
n
n
n
n
E
X
x
x
x
E
Y
y
y
y
Z
z
z
z
E
 
(A.7) 
where 
  
i
x  
i
y  
i
z  are the CMF values for wavelength i; 
  
Ei 
is the radiance at wavelength i, in cd/m2. 
A.1.7 Relative radiance/emission to XYZ colorimetry 
The conversion of radiance/emission to XYZ colorimetry relative to a given illuminant represents the 
application of an observer’s CMFs to the radiance/emission data and factoring this by the Y tristimulus 
value of the illuminant. This can be represented by applying a normalization factor to the application of 
a matrix containing the CMF to a vector containing the radiance/emission data. The resulting tristimulus 
values are expressed as absolute intensities since no relative white point is taken into consideration. 
This requires that the spectralRange of both the radiance/emission data and the relative illuminant 
match the spectral range of the CMF. 
This conversion is represented by Formula (A.8): 







































...
...
.
...
:
n
n
n
n
E
X
x
x
x
E
Y
k y
y
y
Z
z
z
z
E
 
(A.8) 
with 
  
Ei 
is the emission spectrum at wavelength i; 
 
i
x , 
i
y , 
i
z  
are the CMF values for wavelength i; 
  
X, Y, Z 
are the resulting tristimulus values; 
  
k 
is a normalizing constant for the relative illuminant (with values Ii for each  
wavelength i) and CMF, where 




n
i i
i
k
y I
. 
A.1.8 Absolute/relative intent adjustments

ICC colour management supports two modes of operation defined by rendering intents. With the absolute 
intent PCS values directly correspond to measurement data. With the relative intent PCS values 
correspond to measurement values that have been adjusted relative to the media white point. ICC profiles 
can have tags that provide transforms for either relative or absolute or both. 
Relative to absolute adjustment is performed by applying a diagonal matrix containing relative white 
divided by absolute white values. Absolute to relative adjustment is performed by applying a diagonal 
matrix containing absolute white divided by relative white values. 
For a colorimetric PCS, the relative white values are defined as the CIEXYZ values found in the 
mediaWhitePoint tag, and the absolute white values are defined by the CIEXYZ values for the illuminant 
relative to the observer used for the colorimetric PCS. The illuminant and observer are defined by the 
PCC that describe the PCS if a custom colorimetric PCS is used. If a standard PCS is used, then the absolute 
white point is the colorimetry of the D50 illuminant for the CIE 1931 Standard 2‐degree observer. 
For a spectral PCS, the relative white values are defined as vector of PCS encoded values found in the 
contents of the spectralWhitePoint tag. Absolute white values for a spectral PCS are dependent on the 
PCS type: 
— For either a reflective or transmissive PCS are defined as vectors containing 100 % 
reflectance/transmission for all wavelengths. 
— Absolute white values are defined by the PCC illuminant in the case of emissive PCS. 
— Absolute white values are not defined for spectrofluorescent based PCS. (Thus relative/absolute 
conversions are not possible in the case of a spectrofluorescent PCS.) 
Conversions between absolute and relative data are performed using Formula (A.9): 



























































Rel,1
Abs,1

Rel,2

Abs,2
Rel,N
Abs,N

N
N
W
W
R
A
W
R
A
W
R
A
W
W
 
(A.9) 
where 
  
Ai 
is the ith entry of an absolute PCS coordinate vector (CIEX, CIEY, or CIEZ for colorimetric 
PCS; or value for the ith wavelength for a spectrally‐based PCS); 
  
WRel,i 
is the ith entry of the relative white vector (CIEX, CIEY, or CIEZ for colorimetric PCS; or 
value for the ith wavelength for a spectrally‐based PCS); 
  
WAbs,i 
is the ith entry of the absolute white vector (CIEX, CIEY, or CIEZ for colorimetric PCS; or 
value for the ith wavelength for a spectrally‐based PCS); 
  
Ri 
is the ith entry of a relative PCS coordinate vector (CIEX, CIEY, or CIEZ for colorimetric PCS; 
or value for the ith wavelength for a spectrally‐based PCS). 
 
 
 
Conversion between relative and absolute date is performed using Formula (A.10):




























































Abs,1
Rel,1

Abs,2

Rel,2
Abs,N
Rel,N

N
N
W
W
A
R
W
A
R
W
A
R
W
W
 
(A.10) 
where 
  
Ri 
is the ith entry of a relative PCS coordinate vector (CIEX, CIEY, or CIEZ for colorimetric PCS; 
or value for the ith wavelength for a spectrally‐based PCS); 
  
WAbs,i 
is the ith entry of the absolute white vector (CIEX, CIEY, or CIEZ for colorimetric PCS; or 
value for the ith wavelength for a spectrally‐based PCS); 
  
WRel,i 
is the ith entry of the relative white vector (CIEX, CIEY, or CIEZ for colorimetric PCS; or 
value for the ith wavelength for a spectrally‐based PCS); 
  
Ai 
is the ith entry of an absolute PCS coordinate vector (CIEX, CIEY, or CIEZ for colorimetric 
PCS; or value for the ith wavelength for a spectrally‐based PCS). 
Absolute/Relative PCS conversions are not possible for spectrally‐based PCS operations when the either 
the absolute or relative white vector contains values of zero (which can happen in the case of using an 
emission based PCS). In this case it would be expected that a failure would occur when the adjustment 
transform operations are initialized. 
A.1.9 Black point compensation 
Black point compensation is defined as a colorimetric PCS operation. It is defined in ISO 18619. 
A.1.10 Luminance Matching 
The ISO 15076‐1 standard colorimetric PCS, as well as colorimetric PCS values in this document, are 
encoded in terms of normalized tristimulus values. This means that tristimulus values are normalized to 
a reference white, which is assumed to be the adapted white point. For a surface colour this is a perfect 
white diffuser viewed under a D50 illuminant, for a display it is the assumed white point (often the display 
white point), and in both cases the values are scaled so that the tristimulus Y of the reference white is 1,0. 
(These are relative tristimulus values, as described in CIE.15.) One consequence of this normalization is 
that differences in luminance between source and destination are not accounted for when connecting a 
pair of profiles using a colorimetric PCS. 
In some cases it may be desirable for the colour management goal to take the actual luminances of source 
and destination into account, and this can be accomplished by using luminance information from the 
profiles to provide a scaling of tristimulus values during PCS processing by the CMM. The absolute 
photometric luminance in cd/m2 can be provided in the CIE Y value of the illuminant field of the 
spectralViewingConditions tag (of a profile based on this document) or the CIE Y value of the 
luminanceTag (of a profile based on ISO 15076‐1). When such tags are not available then the default 
luminance of 160 cd/m2 (associated with the perceptual PCS defined by ISO 15076‐1, or the standard 
viewing condition P2 specified for graphic arts and photography in ISO 3664) can be used. Additionally, 
an override of a profile’s luminance can be provided by the CIE Y value of the illuminant field of the 
spectralViewingConditions defined by alternate PCC when they are provided to the CMM for a profile. 
When luminance matching is desired, the instructed CMM performs a Colorimetric PCS operation that 
scales the tristimulus values by the ratio of the luminance associated with the source profile divided by 
the luminance associated with the destination profile.

An important caution related to the use of luminance matching is that clipping may occur when 
tristimulus values are scaled outside the range that the destination profile is capable of adequately 
handling. 
A.2 Various PCS operations 
Figure A.1 provides a high‐level overview of various PCS operations and conversions. When two profiles 
are connected only one ICC in and one ICC out connection point is used for the profiles. The location of 
these connection points are determined by the type of PCS that is used for each profile. The closest 
connection distance is used, and profiles that have equivalent PCC will connect to the same PCS. 
 
Figure A.1 — Spectral and colorimetric PCS operations 
A.3 Pseudo‐code description of PCS to PCS transformations 
A.3.1 Overview 
The various PCS mapping possibilities are outlined in Table A.1.

Table A.1 — Various PCS mapping possibilities 
 
From Lab From XYZ 
From 
Reflectance
From 
Transmittance/ 
Transmissive 
From 
Radiant/ 
Emission 
From Fluorescence 
To Lab 
Yes 
(A.3.2) 
Yes 
(A.3.4) 
Using PCC 
(A.3.6) 
Using PCC 
(A.3.11) 
Using PCC 
(A.3.16) 
Using PCC 
(A.3.21) 
To XYZ 
Yes 
(A.3.3) 
Yes 
(A.3.5) 
Using PCC 
(A.3.7) 
Using PCC 
(A.3.12) 
Using PCC 
(A.3.17) 
Using PCC 
(A.3.22) 
To Reflectance 
No 
No 
Yes 
(A.3.8) 
Yes 
(A.3.13) 
Extract PCC 
illuminant 
(A.3.18) 
Apply then extract PCC 
illuminant 
(A.3.23) 
To 
Transmittance/ 
Transmissive 
No 
No 
Yes 
(A.3.9) 
Yes 
(A.3.14) 
Use PCC 
illuminant 
(A.3.19) 
Apply then extract PCC 
illuminant 
(A.3.24) 
To Radiant / 
Emission 
No 
No 
Apply PCC 
Illuminant 
(A.3.10) 
Apply PCC 
illuminant 
(A.3.15) 
Yes 
(A.3.20) 
Apply PCC illuminant 
(A.3.25) 
To Fluorescence 
No 
No 
No 
No 
No 
Exact match required 
(A.3.26) 
PCS processing uses PCC to determine the transforms that are needed to convert between the various 
connections outlined in Table A.1. Each profile has PCC that are made up of colorimetric and spectral PCS 
information from the profile header (see 7.2), information from spectralViewingConditionsTag (see 
9.2.105), 
and 
transformations 
in 
the 
customToStandardPCCTag 
(see 
9.2.56) 
and 
standardToCustomPCCTag (see 9.2.107). PCC information is obtained either from the profiles involved 
in the connection or from outside sources provided to the CMM. 
PCS connection transforms involving a colorimetric PCS (either Lab or XYZ) are generally performed 
relative to the ISO 15076‐1 standard colorimetric PCS, which uses the CIE 1931 Standard 2‐degree 
observer with a D50 illuminant. The conversion is done in two general steps, which are each made up of 
sub‐steps. The first general step converts to XYZ values for the standard colorimetric PCS. The second 
step converts from XYZ values for the standard colorimetric PCS. However, the standard colorimetric PCS 
is not needed or used when identical colorimetric PCS usage is indicated by the PCC information for both 
sides of the connection. In this case only the custom colorimetric PCS is used. 
For each of these general steps the sub‐steps used to define them will involve zero or more of the 
following steps: conversion to/from XYZ, potential application of absolute/relative white point 
adjustment, potential application of black point adjustment, conversion using the PCC 
customToStandardPCCTag, or conversion using the standardToCustomPCCTag. 
PCS connection transforms involving spectrally‐based PCS can involve resampling with expansion or 
compression of spectral information by wavelength to match observer, illuminant definitions defined by 
the relevant PCC or connection spectral sampling requirements between the two profiles. Additionally, 
illuminant information is applied or factored out. 
When connecting a spectrally‐based PCS to a colorimetric PCS a conversion to colorimetry is needed. First 
the conversion to colorimetry is performed by applying the source PCC observer and illuminant. Then 
colorimetric PCS connection is performed (as if the source PCS was colorimetric). 
Fluorescent PCS connection is different from other spectral PCS connection in that spectralRange 
conversion is performed on the illuminant (if it doesn’t match the input spectral input range of the 
Fluorescent PCS). This is due to the difficulty of resampling Donaldson matrices that correspond to the 
spectral PCS. Linear resampling of the illuminant is performed. However, this is generally not advisable

so it is recommended that workflows be set up to use an illuminant that matches the spectral input range 
of the fluorescent PCS. 
NOTE 
Most of the PCS operations described in this annex can be implemented as matrix operations that can be 
concatenated for performance purposes. 
A.3.2 From Lab to Lab 
The following pseudo‐code describes this PCS conversion: 
               XYZ = Convert_from_PCSLAB(); 
               If source relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               If sourcePCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSLAB(XYZ); 
A.3.3 From Lab to XYZ 
The following pseudo‐code describes this PCS conversion: 
               XYZ = Convert_from_PCSLAB(); 
               If source relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               If sourcePCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag);

Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSXYZ(XYZ); 
A.3.4 From XYZ to Lab 
The following pseudo‐code describes this PCS conversion: 
               XYZ = Convert_from_PCSXYZ(); 
               If source relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               If sourcePCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSLAB(XYZ);

A.3.5 From XYZ to XYZ 
The following pseudo‐code describes this PCS conversion: 
               XYZ = Convert_from_PCSXYZ(); 
               If source relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               If sourcePCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSXYZ(XYZ); 
A.3.6 From Reflectance to Lab 
The following pseudo‐code describes this PCS conversion: 
               reflectance = Convert_from_PCS_Reflectance(); 
               If source relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               If spectralRange(reflectance) != spectralRange(source_PCC_illuminant) 
                              reflectance = Adjust_range(reflectance, spectralRange(source_PCC_illuminant)); 
               Endif 
               radiance = Apply_illuminant(reflectance, source_PCC_illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer));

Endif 
               XYZ = Apply_relative_observer(radiance, source_PCC_Observer, src_PCC_illuminant); 
               If black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
                              If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSLAB(XYZ); 
A.3.7 From Reflectance to XYZ 
The following pseudo‐code describes this PCS conversion: 
               reflectance = Convert_from_PCS_Reflectance(); 
               If source relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               If spectralRange(reflectance) != spectralRange(source_PCC_illuminant) 
                              reflectance = Adjust_range(reflectance, spectralRange(source_PCC_illuminant)); 
               Endif 
               radiance = Apply_illuminant(reflectance, source_PCC_illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer)); 
               Endif 
               XYZ = Apply_relative_observer(radiance, source_PCC_Observer, src_PCC_illuminant);

If black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
               If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSXYZ(XYZ); 
A.3.8 From Reflectance to Reflectance 
The following pseudo‐code describes this PCS conversion: 
               reflectance = Convert_from_PCS_Reflectance(); 
               If source relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               If spectralRange(reflectance) != spectralRange(destination_PCS) 
                              reflectance = Adjust_range(reflectance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               Convert_to_PCS_Reflectance(reflectance); 
A.3.9 From Reflectance to Transmittance 
The following pseudo‐code describes this PCS conversion: 
               reflectance = Convert_from_PCS_Reflectance();

If source relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               If spectralRange(reflectance) != spectralRange(destination_PCS) 
                              reflectance = Adjust_range(reflectance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               Convert_to_PCS_Transmittance(reflectance); 
A.3.10 From Reflectance to Radiance 
The following pseudo‐code describes this PCS conversion: 
               reflectance = Convert_from_PCS_Reflectance(); 
               If source relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               If spectralRange(reflectance) != spectralRange(source_PCC_illuminant) 
                              reflectance = Adjust_range(reflectance, spectralRange(source_PCC_illuminant)); 
               Endif 
               radiance = ApplyIlluminant(reflectance, source_PCC_illuminant); 
               If spectralRange(radiance) != spectralRange(destination_PCS) 
                              radiance = Adjust_range(radiance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               Convert_to_PCS_Radiance(radiance); 
A.3.11 From Transmittance to Lab 
The following pseudo‐code describes this PCS conversion: 
               transmittance = Convert_from_PCS_Transmittance(); 
               If source relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif

If spectralRange(transmittance) != spectralRange(source_PCC_illuminant) 
                              transmittance = Adjust_range(transmittance, spectralRange(source_PCC_illuminant)); 
               Endif 
               radiance = Apply_illuminant(transmittance, source_PCC_illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer)); 
               Endif 
               XYZ = Apply_relative_observer(radiance, source_PCC_Observer, src_PCC_illuminant); 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
               If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSLab(XYZ); 
A.3.12 From Transmittance to XYZ 
The following pseudo‐code describes this PCS conversion: 
               transmittance = Convert_from_PCS_Transmittance(); 
               If source relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
               If spectralRange(transmittance) != spectralRange(source_PCC_illuminant)

transmittance = Adjust_range(transmittance, spectralRange(source_PCC_illuminant)); 
               Endif 
               radiance = Apply_illuminant(transmittance, source_PCC_illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer)); 
               Endif 
               XYZ = Apply_relative_observer(radiance, source_PCC_Observer, src_PCC_illuminant); 
               If black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
               If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSLab(XYZ); 
A.3.13 From Transmittance to Reflectance 
The following pseudo‐code describes this PCS conversion: 
               transmittance = Convert_from_PCS_Transmittance(); 
               If source relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
               If spectralRange(transmittance) != spectralRange(destination_PCS) 
                              transmittance = Adjust_range(transmittance, spectralRange(destination_PCS));

Endif 
               If destination relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
Convert_to_PCS_Reflectance(transmittance); 
A.3.14 From Transmittance to Transmittance 
The following pseudo‐code describes this PCS conversion: 
               transmittance = Convert_from_PCS_Transmittance(); 
               If source relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
               If spectralRange(transmittance) != spectralRange(destination_PCS) 
                              transmittance = Adjust_range(transmittance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
               Convert_to_PCS_Transmittance(transmittance); 
A.3.15 From Transmittance to Radiance 
The following pseudo‐code describes this PCS conversion: 
               transmittance = Convert_from_PCS_Reflectance(); 
               If source relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
               If spectralRange(transmittance) != spectralRange(source_PCC_illuminant) 
                              transmittance = Adjust_range(transmittance, spectralRange(source_PCC_illuminant)); 
               Endif 
               radiance = ApplyIlluminant(transmittance, source_PCC_illuminant); 
               If spectralRange(radiance) != spectralRange(destination_PCS) 
                              radiance = Adjust_range(radiance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …);

Endif 
               Convert_to_PCS_Radiance(radiance); 
A.3.16 From Radiance to Lab 
The following pseudo‐code describes this PCS conversion: 
               radiance = Convert_from_PCS_Radiance(); 
               If source relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer)); 
               Endif 
               XYZ = Apply_intensity_observer(radiance, source_PCC_Observer); 
               If black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
               If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSLAB(XYZ); 
A.3.17 From Radiance to XYZ 
The following pseudo‐code describes this PCS conversion: 
               radiance = Convert_from_PCS_Radiance();

If source relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer)); 
               Endif 
               XYZ = Apply_intensity_observer(radiance, source_PCC_Observer); 
               If black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
               If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                              XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                              XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSXYZ(XYZ); 
A.3.18 From Radiance to Reflectance 
The following pseudo‐code describes this PCS conversion: 
               radiance = Convert_from_PCS_Radiance(); 
               If source relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               If spectralRange(radiance) != spectralRange(source_PCC_illuminant) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_illuminant));

Endif 
               reflectance = FactorOutIlluminant(radiance, source_PCC_illuminant); 
               If spectralRange(reflectance) != spectralRange(destination_PCS) 
                              reflectance = Adjust_range(reflectance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               Convert_to_PCS_Reflectance(reflectance); 
A.3.19 From Radiance to Transmittance 
The following pseudo‐code describes this PCS conversion: 
               radiance = Convert_from_PCS_Radiance(); 
               If source relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               If spectralRange(radiance) != spectralRange(source_PCC_illuminant) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_illuminant)); 
               Endif 
               transmittance = FactorOutIlluminant(radiance, source_PCC_illuminant); 
               If spectralRange(transmittance) != spectralRange(destination_PCS) 
                              transmittance = Adjust_range(transmittance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
               Convert_to_PCS_Transmittance(transmittance); 
A.3.20 From Radiance to Radiance 
The following pseudo‐code describes this PCS conversion: 
               radiance = Convert_from_PCS_Radiance(); 
               If source relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               If spectralRange(radiance) != spectralRange(destination_PCS)

radiance = Adjust_range(radiance, spectralRange(destination_PCS)); 
               Endif 
               If destination relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               Convert_to_PCS_Radiance(radiance); 
A.3.21 From Fluorescence to Lab 
The following pseudo‐code describes this PCS conversion: 
               fluorescence = Convert_from_PCS_Fluorescence(); 
               illuminant = source_PCC_illuminant 
               If spectralInputRange(fluorescence) != spectralRange(source_PCC_illuminant) 
                              illuminant = Adjust_range(source_PCC_illuminant, spectralInputRange(fluorescence)); 
               Endif 
               radiance = Apply_Donaldson_matrix(fluorescence, illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer)); 
               Endif 
               illuminant2 = Adjust_range(illuminant, spectralOutputRange(fluorescence)); 
               If (spectralRange(illuminant2) != spectralRange(source_PCC_observer) 
                              illuminant2 = Adjust_range(illuminant2, spectralRange(source_PCC_observer); 
               Endif 
               XYZ = Apply_relative_observer(radiance, source_PCC_Observer, illuminant2); 
               If source relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
               If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif 
               Endif

If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSLab(XYZ); 
A.3.22 From Fluorescence to XYZ 
The following pseudo‐code describes this PCS conversion: 
               fluorescence = Convert_from_PCS_Fluorescence(); 
               illuminant = source_PCC_illuminant 
               If spectralInputRange(fluorescence) != spectralRange(source_PCC_illuminant) 
                              illuminant = Adjust_range(source_PCC_illuminant, spectralInputRange(fluorescence)); 
               Endif 
               radiance = Apply_Donaldson_matrix(fluorescence, illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_observer) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_observer)); 
               Endif 
               illuminant2 = Adjust_range(illuminant, spectralOutputRange(fluorescence)); 
               If (spectralRange(illuminant2) != spectralRange(source_PCC_observer) 
                              illuminant2 = Adjust_range(illuminant2, spectralRange(source_PCC_observer); 
               Endif 
               XYZ = Apply_relative_observer(radiance, source_PCC_Observer, illuminant2); 
               If source relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ=Scale_and_shift(XYZ, ...); 
               Endif 
               If sourcePCC_PCS != destinationPCS 
                              If sourcePCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, source_PCC_customToStandardPCSTag); 
                              Endif 
                              If destinationPCS != standardPCS 
                                             XYZ = Apply_Tag(XYZ, destination_PCC_standardToCustomPCSTag); 
                              Endif

Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute intent and/or black point compensation adjustment is needed 
                              XYZ = Scale_and_shift(XYZ, …); 
               Endif 
               Convert_to_PCSXYZ(XYZ); 
A.3.23 From Fluorescence to Reflectance 
The following pseudo‐code describes this PCS conversion: 
               fluorescence = Convert_from_PCS_Fluorescence(); 
               illuminant = source_PCC_illuminant 
               If spectralInputRange(fluorescence) != spectralRange(source_PCC_illuminant) 
                              illuminant = Adjust_range(source_PCC_illuminant, spectralInputRange(fluorescence)); 
               Endif 
               radiance = Apply_Donaldson_matrix(fluorescence, illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_illuminant) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_illuminant)); 
               Endif 
               reflectance = FactorOutIlluminant(radiance, source_PCC_illuminant); 
               If spectralRange(reflectance) != spectralRange(destination_PCS) 
                              reflectance = Adjust_range(reflectance, spectralRange(destination_PCS)); 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute adjustment is needed 
                              reflectance = Scale(reflectance, …); 
               Endif 
               Convert_to_PCS_Reflectance(reflectance); 
A.3.24 From Fluorescence tor Transmitance 
The following pseudo‐code describes this PCS conversion: 
               fluorescence = Convert_from_PCS_Fluorescence();

illuminant = source_PCC_illuminant 
               If spectralInputRange(fluorescence) != spectralRange(source_PCC_illuminant) 
                              illuminant = Adjust_range(source_PCC_illuminant, spectralInputRange(fluorescence)); 
               Endif 
               radiance = Apply_Donaldson_matrix(fluorescence, illuminant); 
               If spectralRange(radiance) != spectralRange(source_PCC_illuminant) 
                              radiance = Adjust_range(radiance, spectralRange(source_PCC_illuminant)); 
               Endif 
               transmittance = FactorOutIlluminant(radiance, source_PCC_illuminant); 
               If spectralRange(transmittance) != spectralRange(destination_PCS) 
                              transmittance = Adjust_range(transmittance, spectralRange(destination_PCS)); 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif 
               If destination relative/absolute adjustment is needed 
                              transmittance = Scale(transmittance, …); 
               Endif 
               Convert_to_PCS_Transmittance(transmittance); 
A.3.25 From Fluorescence to Radiance 
The following pseudo‐code describes this PCS conversion: 
               fluorescence = Convert_from_PCS_Fluorescence(); 
               illuminant = source_PCC_illuminant 
               If spectralInputRange(fluorescence) != spectralRange(source_PCC_illuminant) 
                              illuminant = Adjust_range(source_PCC_illuminant, spectralInputRange(fluorescence)); 
               Endif 
               radiance = Apply_Donaldson_matrix(fluorescence, illuminant); 
               If spectralRange(radiance) != spectralRange(destination_PCS) 
                              radiance = Adjust_range(radiance, spectralRange(destination_PCS)); 
               Endif 
               If luminance matching is needed 
                              XYZ = Scale(XYZ, source_luminance / destination_luminance) 
               Endif

If destination relative/absolute adjustment is needed 
                              radiance = Scale(radiance, …); 
               Endif 
               Convert_to_PCS_Radiance(radiance); 
A.3.26 From Fluorescence to Fluorescence 
No conversion is made. The connection is only valid if spectralFluorescentRange(source_PCS) is the same 
as the spectralFluorescentRange(destination_PCS).

Annex B 
(informative) 
 
Gamut Boundary Description 
B.1 Introduction 
The Gamut Boundary Description tag introduces a precise method of describing a gamut boundary. The 
Gamut Boundary description describes the gamut boundary as a collection of 3D vertices and faces. 
The Gamut Boundary Description tag can be used to individually describe the gamut boundaries for the 
different rendering intents. For the perceptual intent, the actual reference medium gamut that is used can 
be encoded. Separate gamut boundaries for relative and absolute intents are permitted because the 
floating‐point tags permit separate transforms. 
The gamut boundary description is composed of a set of vertices and faces. The vertices contain PCS 
values and optional device values. The faces are described by a set of vertex IDs. Useful gamut boundary 
attributes such as edges and surface normals can be computed from the vertices and faces. 
If the gamut boundary description includes device values, then the gamut boundary description can be 
used to transform values from PCS to device values. 
B.2 Computing the entries in a gamutBoundaryDescriptionType tag: 
 
Figure B.1 — Gamut boundary face selection from device coordinates image 
To compute the faces and vertices for the gbd tag for a given rendering intent the following procedure 
can be used: 
1) Generate a set of device coordinates on the gamut boundary of the encoding. These coordinates 
are arranged so that the ratio of the relative colorant amounts varies in the horizontal direction, 
and the total colorant amount varies in the vertical direction. (An example image is given by 
Green in [10]). The white point and black point shall be repeated across the first and last rows in 
the coordinate array.

2) Using the AToBx LUT for the rendering intent, convert the device coordinates in step 1 to the PCS. 
3) If the AToBx LUT contains more than three input channels, convert the PCS coordinates back to 
device coordinates using the BToAx LUT and then back to PCS coordinates, in both cases using the 
selected rendering intent. 
4) The data from step 2 (or step 3) is read row‐wise and arranged as a n*m x3 array to form the vertex 
array. 
5) To construct the face array for this data, start with the upper left device coordinate and move 
clockwise to the two coordinates in the next row, as shown in Figure B.1. The first row of the faces 
list is therefore [1, m+2, m+1] where m is the number of coordinates in the mxn set of device 
coordinates. The next row in the faces list is [1, 2, m+1]. Continue to move through the device 
coordinates until the face list is fully populated with one row per face. 
The following Matlab code can be used to generate a face array for an nxm array of device coordinates: 
% facemat array offsets 
q=zeros(m,3); 
t=(0:n‐1)*m; 
H=zeros(m*(n‐1),3); 
for i=1:n‐1 
H((i‐1)*m+1 :m*i,:)=q+t(i); 
end 
% left triangles facemat array 
L=(1:m)';M=[(m+2):(m+m),m+1]';N=((m+1):m+m)'; 
LMN=[L,M,N]; 
R=repmat(LMN,n‐1,1); 
facematL=R+H; 
% right triangles facemat array 
O=(1:m)';Q=[2:m,1]';S=[(m+2):(m+m),m+1]'; 
OQS=[O,Q,S]; 
T=repmat(OQS,n‐1,1); 
facematR=T+H; 
faces=[facematL;facematR]; 
B.3 Gamut mapping 
B.3.1 General 
Gamut mapping can be performed using the data defined in a gamut boundary description tag. For 
Colorimetric rendering intents, the mapping is essentially a clipping of all out‐of‐gamut coordinates to 
the boundary of the destination gamut. For Perceptual and Saturation intents, the mapping can involve a 
compression from source to destination gamut so that clipping artefacts are avoided. A number of 
algorithms have been defined for both clipping and compression. Below some operations using a gamut 
boundary descriptor based on a list of vertices and faces is described.

To compress a coordinate to the surface of a gamut, it is moved towards a point on the achromatic axis 
by an amount determined by the distance between the coordinate, the gamut surface and the achromatic 
axis, and the selected compression function. 
In order to find the point on the gamut surface that a given coordinate maps to, it is necessary to find the 
point of intersection between the plane on which a face lies and a vector representing the line of clipping 
or compression from the point being mapped. It is then necessary to determine whether the intersection 
lies inside the face. This process is iterated for all the faces in the face list, and the face intersection closest 
to the point being mapped is selected. Finally, the compression function is applied. 
B.3.2 Intersection between vector and plane 
Given the three vertices of a face, the plane formula, Formula (B.1), is:  


[ , , ] [
,
,
]
x
y
z
x y z
n n n
k  
(B.1) 
where N is the normal to the plane [Formulae (B.2) and (B.3)]: 








N
P
P
P
P
 
(B.2) 
and 
k = NP1 
(B.3) 
The mapping vector L intersects the plane P at point S in 3D space, as shown in Formulae (B.4) and (B.5). 










N
P
L
t
N
L
L
 
(B.4) 






S L
t L
L
 
(B.5) 
B.3.3 Determine if an intersection between line and face lies inside a face. 
The intersection point between a mapping line and the plane in which a given face lies can be defined by 
Barycentric coefficients with respect to the coordinates of the face. If the three coefficients lie in the range 
[0,1] and sum to unity (within a small tolerance) the point lies inside the face.

Annex C 
(informative) 
 
ICC colour appearance model transformations 
C.1 Introduction 
The ICC colour appearance model (iccCAM) is based on the CIECAT02 transform as published by the 
CIE[4]. It is a simple modification of CIECAM02 to obtain a stable transform from measured XYZ to 
perceived opponent‐colour Jab and back. All parameters specifying the viewing conditions and visual 
measures as specified by the original model are also supported by the iccCAM. 
The top‐level structure of CIECAM02 from XYZ to Jab is as follows: 
a) The XYZ values are linearly transformed to a chromatic‐adaptation basis and independently scaled 
to the input white to produce Von‐Kries‐adapted values. The chromatic‐adaptation basis that is used 
in CIECAM02 is called CIECAT02. 
b) The adapted XYZ values are added to non‐adapted values in a pre‐selected proportion D called the 
degree of adaptation. 
c) The resulting RGB values are converted to the Hunt‐Pointer‐Estevez (HPE) R’G’B’ space, and then 
subjected to a power‐function nonlinearity (hyperbolic function) to become R’aG’aB’a. 
d) The opponent‐colour values a, b are computed as linear combinations of R’aG’aB’a. 
e) The lightness J is computed starting from another linear combination A of R’aG’aB’a. This involves 
dividing A by the value Aw for white, and evaluating a non‐integer power of the quotient. 
The basic problem with CIECAM02 is due to the choice of “sharpened” CIECAT02 primaries. That means 
the chromaticity triangle of the CIECAT02 primaries intersects the spectrum locus several times. In turn, 
this implies there are illuminants and colours that are physically producible but lie outside the triangle. 
Three kinds of problem can thereby arise in CIECAT02, quite apart from its context in CIECAM02: 
1) An illuminant whose chromaticity lies on an edge of the triangle causes a zero Von‐Kries 
denominator, and hence a division by zero in creating the Von‐Kries ratios. 
2) Because the CIECAT02 triangle falls slightly outside the HPE triangle, adaptation to a bluish 
illuminant moves a colour from inside the HPE triangle to outside the HPE triangle, resulting in 
negative R’G’B’ values and hence a negative A value. The value Aw on the other hand is always positive 
as shown in by Luo[5]. This issue, also referred to as the yellow‐blue problem, is solved in the CIE 
reportership R8‐07[6]. 
3) A colour that lies outside the CIECAT02 triangle has at least one negative coordinate, so when 
chromatic adaptation happens, that colour moves in the wrong direction in the chromaticity space. 
For example, for CIECAT02 there is a band of purple colours within the spectrum locus that lies 
outside the primary triangle for CIECAT02 RGB. If the starting point a white light and adaptation to 
a more purple light occurs, all the purple colours within the CIECAT02 triangle shift toward green 
(away from purple), but colours that are outside the CIECAT02 triangle becomes more purple, 
contrary to actual experience. 
Apart from the above mentioned problems, there are additional hazards because CIECAM02 applies a 
power function (power < 1) to the R'G'B' values. This results in an infinite slope of the power function at 
zero, destabilizing colour management algorithms for colours going to black [XYZ = (0,0,0)].

C.2 The ICC colour appearance model 
A simple way to resolve the previously mentioned problems is as follows:  
First, negative R'G'B' values need to be avoided. As a consequence, the HPE triangle will lie outside or be 
coincident with any candidate CIECAT02 triangle. On the other hand, to assure internal consistency, the 
candidate Von‐Kries primaries make a triangle that circumscribes the spectrum locus. As mentioned by 
Süsstrunk and Brill[4,5], "Three chromaticity sets are nested: The HPE triangle encompasses the modified 
CIECAT02 triangle, which in turn encompasses the spectrum locus". 
A simple and stable solution is obtained by replacing CIECAT02 with the HPE triangle. Even though HPE 
is not the best set of fundamental primaries, it is a significant improvement over a Von‐Kries adaptation 
in XYZ as implemented in the CIELAB model, which is commonly used in colour management. 
As a consequence, the range of colours and illuminants for which the model is invertible is given by the 
range of positive RGB values defined by HPE triangle for the colours, and strict positive RGB values as 
defined by the HPE triangle for the illuminants. If colours outside this region are used, they have to be 
mapped onto the boundary of the RGB space defined by the HPE triangle. Illuminants are assumed to be 
always real hence no mapping strategy is needed. In the iccCAM, colours are mapped in the HPE RGB 
space by clipping component by component the values to the nearest value. 
The instability near the black point is due to the hyperbolic function in Formula (C.1). 







0,42
0,42

27,13
L
L
F x
f x
F x
 
(C.1) 
where x ranges from 0 to 1 (in CIECAM02 x represents R’/100, G’/100 and B’/100). 
For x going to zero, the derivative of the function f(x) goes to infinity, resulting in unstable behaviour. 
This can be solved by replacing f(x) with the function g(x) defined in Formulae (C.2) and (C.3): 

















1,2307
0,230 7

g
x
h x
f
h
 
(C.2) 
4
for

x
  









g
g
x
x  
(C.3) 
4
for

x
 
where 






0,316 9
0,316 9

27,13
L
L
F x
h x
F x
.

Annex D 
(informative) 
 
Named colour profiles 
D.1 Introduction 
In addition to the information specified in ISO 15076‐1, the namedColor profile can also specify, for 
example, tint values, spectral PCS and spectral over black in the namedColorTag. An example of the 
namedColorTag is given in Figure D.1. 
 
Figure D.1 — namedColorTag example 
Where the deviceData and the tintValues are optional, the pcsData is required if the PCS is non‐zero in 
profile header and the spectralData is required if the spectralPCS is non‐zero in profile header. 
D.2 Rendering intent of a named colour 
The tintZeroStructure is used to specify the information on a substrate as well as over a black substrate. 
The PCS or spectral PCS of the substrate enables the value of a named colour represented with either the 
ICC‐absolute colorimetric or the relative colorimetric rendering intent. The rendering intent field in the 
header is used to indicate which one is to be used. 
D.3 Spectral calculation for a tint value 
For a named colour with a tint value in between two tint values, a linear interpolation is assumed. 
Example 1: 
A colour with name of ‘Color1’ and tint value of 20 %.

The tint value of 20% is in between the zero tint value and the tint value of 33 %. The estimated CIELAB 
value is shown in Formulae (D.1) to (D.3): 
L*1_0,2=20/33*(L*1_0,33‐L0)+L0 
(D.1) 
a*1_0,2=20/33*(a*1_0,33‐L0)+L0 
(D.2) 
b*1_0,2=20/33*(L*1_0,33‐L0)+L0 
(D.3) 
Example 2: 
A colour with name of ‘ColorN’ and tint value of 40 %. 
The tint value of 40 % is in between the tint value of 25 % and the tint value of 50 %. 
The estimated spectral values of this colour are shown in Formulae (D.4) and (D.5): 
s400_0,5=0,6*( s400_0,50‐s400_0,25)+ s400_0,25 
(D.4) 
… 
s700_0,5=0,6*( s700_0,5‐s700_0,25)+ s700_0,25 
(D.5) 
Similarly, the PCS values and the spectral values over black can also be obtained. 
D.4 Overprint calculation 
One way to calculate a spot colour overprint in between two tint values is to apply an overprint model on 
the tristimulus values obtained from the corresponding spectral values on the substrate and over the 
substrate. One bibliography reference outlines a few possible methods[9]. 
D.5 Example of a namedColor profile in a colour management workflow 
The PCS or spectral PCS representations enable CMM to process a named colour in conjunction with a 
namedColor profile, a device destination profile, or/and a source profile. For example, a spot colour 
viewed on a sRGB display with the perceptual rendering intent is simulated on a glossy paper under a 
custom viewing condition with the relative colorimetric rendering intent, where the viewing conditions 
are specified in the PCC. The iccCAM transformation can be used to convert this colour from the D50 to 
the custom viewing condition. The colour is then interpolated with the associated device output profile 
to obtain its device value.

Annex E 
(informative) 
 
Sparse matrix operations 
The following discussion provides pseudo code to describe the addition of two sparse matrices as well as 
the multiplication of a vector by a sparse matrix. In each case a sparse matrix is represented using the 
following general structure: 
Structure SparseMatrix { 
   rows 
   columns 
   entries 
   offset[rows+1] 
   index[entries] 
   data[entries] 
} 
NOTE 1 
The first element in each array in the following pseudo code is assumed to be zero (0). 
NOTE 2 
In the above structure offset[rows] have the same value as entries 
NOTE 3 
The max_entries value used below is determined using the formula to determine the max number of 
entries given the number of bytes available to encode the sparse matrix (S), the number of rows in the sparse matrix 
(R), and the number of bytes used to encode each matrix entry (see Sparse Matrix Encoding). 
Addition of sparse matrices 
The following pseudo code performs the addition of the matrix operation in Formula (E.1). 
C = a A + b B 
(E.1) 
where 
  
A, B, C are sparse matrices; 
  
a, b 
are scalar values. 
if (not ( (A.rows equals B.rows) and (A.columns equals B.columns))) 
  Return Failure; 
endif 
  
C.rows = A.rows 
C.columns = A.columns

pos=0; 
row = 0; 
while (row < A.rows) 
  nA = A.offset[row+1] – A.offset[row] 
  nB = B.offset[row+1] – B.offset[row] 
  
  C.index[row] = pos; 
  if (nA!=0 and nB != 0) 
    i=0; 
    j=0; 
    while (i<nA or j<nB) 
      if (pos >= max_entry) 
        return failure; 
      endif 
  
      if (i<nA and j<nB) 
        if (A.index[A.offset[row]+i] < B.index[B.offset[row]+j]) 
          C.index[pos] = A.index[A.offset[row]+i]; 
          C.data[pos] = a * A.data[A.offset[row]+i]; 
          pos = pos +1; 
          i = i+1; 
        elseif (B.index[B.offset[row]+ j] < A.index[A.offset[row] + i]) 
          C.index[pos] = B.index[B.offset[row] + j]; 
          C.data[pos] = b * B.data[B.offset[row] + j]; 
          pos = pos +1; 
          j = j+1; 
        else 
          C.index[pos] = A.index[A.offset[row]+i]; 
          C.data[pos] = a * A.data[A.offset[row] + i] +  
                        b * B.data[B.offset[row] + j]; 
          pos = pos + 1; 
          i = i + 1; 
          j = j + 1;

endif 
      elseif (i<nA) 
         C.index[pos] = A.index[A.offset[row] + i]; 
         C.data[pos] = a * A.data[A.offset[row] + i]; 
         pos = pos + 1; 
         i = i + 1; 
      else 
         C.index[pos] = B.index[B.offset[row] + j]; 
         C.data[pos] = b * B.data[B.offset[row] + j]; 
         oos = pos + 1; 
         j = j + 1; 
      endif 
    endwhile    
  elseif (nB equals 0) 
    if (pos+nA >= max_entry) 
      return failure; 
    endif 
  
    for i=0 to nA‐1 
      C.index[pos] = A.index[A.offset[row]+i]; 
      C.data[pos] = a * A.index[A.offset[row]+i]; 
      pos = pos + 1 
    endfor 
  elseif (nA equals 0) 
    if (pos+nB >= max_entry) 
      return failure; 
    endif 
  
    for i=0 to nB‐1 
      C.index[pos] = B.index[B.offset[row]+i]; 
      C.data[pos] = b * B.index[B.offset[row]+i]; 
    endfor 
  endif

row = row + 1; 
endwhile   
  
C.entries = pos; 
C.index[C.rows] = pos; 
  
Return C; 
  
Multiplication of vector by sparse matrix 
  
The pseudo code performs a multiplication of a vector x by a sparse matrix M [Formula (E.2)]. 
y = M x 
(E.2) 
Where M is a sparse matrix, x and y are vectors and the length of the vectors is the same as the number of 
columns in M. 
j=0; 
while (j < M.rows) 
  pos = M.offset[j]; 
  nC = M.offset[j+1] – pos; 
  
  y[j] = 0 
  i = 0; 
  while (i<nC) 
    y[i] = y[i] + x[i] * M.data[M.index[pos + i]]; 
    i = i +1; 
  endwhile 
  
  j = j + 1; 
endwhile

Annex F 
(informative) 
 
calculatorElement text representation and examples 
F.1 Textual representation of calculator processing elements 
The actual binary encoding of contents of operations in a calculatorElement is specified in Clause 11. 
However, when discussing the contents of a calculatorElement’s main function, it is useful to use a text 
nomenclature for expressing the sequences of operations to perform. The following guidelines can be 
used for describing calculator element main function contents: 
A sequence of operations is delineated by curly parenthesis { }. 
EXAMPLE 
{ … } 
Numbers correspond to putting values on stack. 
EXAMPLE 
95 or pi 
Operations are simply the text‐based (without padded spaces) names of the operation. 
EXAMPLE 
pow 
Conditional operations with associated streams are represented using sequences of operations 
delineated by curly parenthesis { }. 
EXAMPLE 
if { …} else { … } 
CMM environment variables are identified by placing the 32‐bit four‐character environment variable 
signature (or 8‐digit hexadecimal value) in parentheses after the env operator. CMM environment 
variable signatures with less than four characters are space padded. 
EXAMPLE 
env(true) is the same as env(74727565) 
EXAMPLE 
env(xx) is the same as env(78782020) 
Stack operations, if not followed by a size specification (n) or by a size and repeat specification (n,r), 
assume only one stack element is involved. If a size specification is provided, at least two operations are 
needed. 
EXAMPLE 
copy or copy(5) or copy(3,2) 
Variable length operations if not followed by a size specification [n] assume only two operations. If 
specified, at least two operations are needed. 
EXAMPLE 
and or and[5] 
Requirements of channel vector operations are described in 11.2.1. 
EXAMPLE 
tget[0] or tget[0,3] 
F.2 Examples 
The following are examples of defining calculator elements within a multiProcessElementTag.

F.2.1 Polynomial device modelling 
The following discussion shows a basic example of device modelling, which can definitely be improved 
upon. The exact details of the model are not as important as understanding the processing element 
interaction in the approach. 
Suppose that the colorimetric measurement of CMYK device output can be modelled using Formula (F.1) 
(note that more complicated functions are likely to be needed). 






























1,1
2,1
3,1
4,1
5,1
6,1
7,1
8,1
9,1
10,1
11,1
1,2
2,2
3,2
4,2
5,2
6,2
7,2
8,2
9,2
10,2
11,2
1,3
2,3
3,3
4,3
5,3
6,3
7,3
8,3
*
*
*
L
a
a
C
a
M
a
Y
a
K
a
CM
a
CY
a
CK
a
MY
a
MK
a
YK
a
a
a
C
a
M
a
Y
a
K
a
CM
a
CY
a
CK
a
MY
a
MK
a
YK
b
a
a
C
a
M
a
Y
a
K
a
CM
a
CY
a



9,3
10,3
11,3
CK
a
MY
a
MK
a
YK
 
(F.1) 
This can be expressed as a matrix/vector equation as shown in Formula (F.2): 



























































1,1
1,11
2,1
2,11
3,1
3,11

*
...
*
*
C
M
Y
L
a
a
K
a
a
a
CM
b
a
a
CY
CK
MY
MK
YK
 
(F.2) 
Expressing this as a calculator element can be done using matrix and vector operations by first placing 
the coefficients of the matrix followed by calculations of the vector on the stack as follows: 
Assume C=in[0], M=in[1], Y=in[2], K=i[3], mat(0) = matrix as defined above 
{ 
1,0 in[0,4] 
in[0,2] mul 
in[0] in[2] mul 
in[0] in[3] mul 
in[1,2] mul 
in[1] in[3] mul 
in[2,2] mul 
mat(0) out[0,3] 
} 
Assume L=out[0], a=out[1], b=out[2] 
 
F.3 RGBW display projector inverse model

The following example shows how a single Calculator Element can be used to encode the entire 
transformation from XYZ to RGB input values of the inverse model for an RGBW projector. 
NOTE 
This is an implementation of the algorithm proposed by David Wyble and Mitchel Rosen in “Colorimetric 
Management of DLPTM Projectors”, IS&T/SID Eleventh Color Imaging Conference, 228‐232, (2004). 
Assume X=in[0], Y=in[1], Z=in[2], mtx(0) = matrix used to estimate theoretical RGB values, mtx(1) = 
matrix used to estimate pre‐LUT RGB values, curv(2)=white LUT with max red, curv(3)=white LUT with 
max green, curv(4)=white LUT with max blue, curv(5)=inverse RGB transfer curves. In the following 
example values in italics represent constants that would actually be used. 
{ 
  in[0,3] 
  XDisplayWhite YDisplayWhite ZDisplayWhite mul[3] 
  0.9642 1.000 0.8249 div[3] 
  
  XDisplayBlack YDisplayBlack ZDisplayBlack sub[3] 
  copy(3) tput[3,3]  %requested normalized XYZ 
  
  mtx(0) copy(3) tput[0,3]  %theoretical RGB values 
  
  max(3) 1.0 gt if { 
    tget[0,3] min(3) 
    copy tget[0] eq if { 
      curv(2) 
    } else { 
      copy tget[1] eq if { 
        curv(3) 
      } else { 
       curv(4) 
      } 
    } 
    neg copy(1,2)  
    (XDisplayWhite ‐ XDisplayBlack) 
    (YDisplayWhite ‐ YDisplayBlack) 
    (ZDisplayWhite ‐ ZDisplayBlack) 
    mul[3]  
 
 
 
 
    tget[3,3] add[3]

mtx(1) 
  } 
  curv(5) out[0,3] 
} 
F.4 CLUT interpolation using Lch addressing from an XYZ PCS example 
The following example shows how a single Calculator Element can be used to encode the entire 
transformation from XYZ to Lab, and then to Lch and then through a sub‐CLUT. 
Assume X=in[0], Y=in[1], Z=in[2], clut[0] = colour lookup table to convert to CMYK output 
{ in[0,3] 0.9642 1.000 0.8249 div[3] tLab ctop 100 182 360 div[3] clut[0] out[0,4] } 
Assume C=out[0], M=out[1], Y=out[2], K=out[3] 
NOTE 
This is only a textual representation of how the data are stored in the calculator element. The actual 
function operations are stored as an array of 8‐byte operation definitions.

Annex G 
(informative) 
 
BRDF overview and description 
G.1 Introduction 
The light that comes from a surface to a viewer of the surface is defined by a complex function that is 
controlled by many factors. As a surface is viewed from different angles, or the angle of the light shining 
on the surface changes, the appearance of the object changes. Specular highlights can appear, and colours 
can change. 
A bidirectional reflection distribution function (BRDF) describes the light that is reflected from an opaque 
surface. The inputs to the function are the direction of the incoming light relative to the surface normal 
and the direction of the viewer relative to the surface normal. 
The output of the function is the ratio of reflected radiance to the irradiance incident on the surface. The 
function has the form shown in Formula (G.1): 












r
r
r
i
r
i
i
i
i
,
cos
dL
f
L
d
 
(G.1) 
where 
  
Li 
is incoming radiance; 
  
Lr is reflected radiance; 
  
ωi is the unit vector that points to the position of the light;
  
ωr is the unit vector that points to the position of the observer;
  
θi 
is the angle between ωi and n. 
The function can be visualized with the diagram shown in Figure G.1.

Figure G.1 — BRDF function 
Both ωi and ωr are defined relative to the surface normal. Since both vectors are unit length, the BRDF 
function is four‐dimensional. 
Functions related to the BRDF function can also describe sub‐surface scattering, shadowing, masking, and 
inter‐reflections. These types of functions could be supported by the addition of new function types. 
G.2 Purpose 
The initial purpose for including BRDF support into ICC profiles is to allow a profile to provide the 
necessary information for defining the appearance of a surface for arbitrary lighting conditions and 
viewing positions. 
For the most part ICC colour management assumes 0:45 geometry, and conversion between geometries 
is not defined. However, if a three‐dimensional object within the context of a three‐dimensional rendering 
system uses a BRDF colour defined by an ICC profile, the ICC profile can provide all the BRDF information 
for the rendering system to generate an appearance simulation of the object. 
A baseline case allows a CMM to use 0:45 geometry with BRDF information to derive colour appearance 
information that is appropriate for connecting to an output profile. 
G.3 The BRDFStruct element and the BRDFFunction element 
Two types of BRDF tags are supported. The two types of tags supply data that neither alone can provide.

The BRDFStruct type tags (see brdfColorimetricParameter0Tag, brdfColorimetricParameter1Tag, 
brdfColorimetricParameter2Tag, 
brdfColorimetricParameter3Tag, 
brdfSpectralParameter0Tag, 
brdfSpectralParameter1Tag, brdfSpectralParameter2Tag, brdfSpectralParameter3Tag, brdfMToB0, 
brdfMToB1, brdfMToB2, brdfMToB3, brdfMToS0, brdfMToS1, brdfMToS2, and brdfMToS3) supply 
parameters for a BRDF model that can be used by 3D rendering software. 
The BRDF Function tags (see brdfAToB0Tag, brdfAToB1Tag, brdfAToB2Tag, brdfAToB3, brdfDToB0Tag, 
brdfDToB1Tag, brdfDToB2Tag, and brdfDToB3Tag) provide PCS or spectralPCS values when given 
lighting direction, viewing angle, and device values. They can be implemented as a function or lookup 
tables within the multiProcessElementsType. The BRDF Function tags can be more accurate than the 
results from using parameters with a BRDF model. 
The reverse BRDF Function tags (see brdfBToA0Tag, brdfBToA1Tag, brdfBToA2Tag, brdfBToA3, 
brdfBToD0Tag, brdfBToD1Tag, brdfBToD2Tag, and brdfBToD3Tag) provide device values when given 
lighting direction, viewing angle, and PCS or spectralPCS values. They can be implemented as a function 
or lookup tables within the multiProcessElementsType. 
NOTE 
Obtaining BRDF model parameters for the purpose of 3D rendering from the BRDF Function type would 
require fitting the data from the transform to a BRDF model. The cost of performing this fitting would most likely 
be impractical for many use cases. 
G.4 BRDF model support in ICC profiles with BRDFStruct 
BRDF information can be expressed as a single function (monochrome BRDF) that is applied uniformly 
to all channels of the resulting colour, or separate BRDF information can be defined for each individual 
channel (chromatic BRDF) of the resulting colour. The first case (monochrome BRDF) allows for a simple 
and compact representation of surface appearance that in many cases will be sufficient. With the second 
case (chromatic BRDF) the characteristics of special effects pigments can be expressed. 
G.5 Workflows 
The following workflows are envisioned: 
G.5.1 Normal non‐BRDF 
For a non‐BRDF workflow a profile with BRDF tags functions is used just like a profile without BRFD tags, 
as illustrated in Figure G.2. 
 
Figure G.2 — Non‐BRDF workflow 
G.5.2 Getting BRDF parameters from a profile with monochrome BRDF tags 
In this workflow, illustrated in Figures G.3 and G.4, rendering parameters are provided by a profile with 
monochrome BRDFStruct tags. The full set of parameters is calculated by combining the output of the 
AToBxTag/DToBxTag/MToBxTag with the output of a brdfColorimetricParameterX (hereafter BCPx), 
brdfSpectralParameterX (BSPx) tag, brdfMToBx, or brdfMToSx tag (hereafter referred to collectively as 
BRDx tags). The parameters are combined as described in 12.2.1.

Figure G.3 — BRDF parameters from profile with monochrome BRDF tags 
 
Figure G.4 — BRDF parameters from profile with monochrome BRDF tags 
The following is an example of how to get colour BRDF parameters from a profile with monochrome 
Blinn‐Phong BRDx tags: 
Get colour BRDF parameters for device value of (1,0, 0,2, 0,7) from a colorimetric profile with a Blinn‐
Phong BRDFx Tag. 
1) Pass device values through AToBx/DToBx to get PCS. 
a) the Tag returns an XYZ of (0,35,0,25,0,2); 
b) B = 0,35,0,25,0,2. 
2) Get the monochrome BRDF parameters passing the device or multiplex channel values through the 
BRDx tag. 
a) the BRDx tag returns (0,5,0,51,0,49, 0,01,0,02,0,03, 0,3,0,31,0,29, 5,0,5,0,5,0); 
b) these returned values translate to: 
i) 
ld = 0,5,0,51,0,49; 
ii) ls = 0,01,0,02,0,03; 
iii) lgs = 0,3,0,31,0,29;

iv) n = 5,0,5,0,5,0. 
3) Combine the PCS values and the monochrome BRDF parameters to get kd, ks, and n. 
a) kd = ldB; 
b) kd = 0,5*0,35,0,51*0,25,0,49*0,2; 
c) kd = 0,175,0,1275,0,098; 
d) ks = lsB+lgs; 
e) ks = 0,01*0,35+0,3,0,02*0,25+0,31,0,03*0,2+0,29; 
f) 
ks = 0,3035,0,315,0,302; 
g) n = 5,0,5,0,5,0. 
G.5.3 Getting BRDF parameters from a profile with chromatic BRDF tags 
In this workflow, illustrated in Figure G.5, rendering parameters are provided by a profile with chromatic 
BRDFStruct tags. The full set of parameters is provided by the brdfColorimetricParameter0Tag, 
brdfColorimetricParameter1Tag, brdfColorimetricParameter2Tag, or brdfColorimetricParameter3Tag, 
(hereafter 
BCPx 
tags); 
or 
brdfSpectralParameter0Tag, 
brdfSpectralParameter1Tag, 
brdfSpectralParameter2Tag, or brdfSpectralParameter3Tag (hereafter BSPx tags). 
 
Figure G.5 — BRDF parameters from profile with chromatic BRDF tags 
The following is an example of how to get colour BRDF parameters from a profile with chromatic Blinn‐
Phong BCPx/BSPx tags: 
Get colour BRDF parameters for device value of (1,0, 0,2, 0,7) from a colorimetric profile with a Blinn‐
Phong BRDF Tag. 
1) Pass device values through BCPx to get colour BDF parameters. 
a) the BCPx tag returns (0,175,0,1275,0,098, 0,3035,0,315,0,302, 5,0,5,0,5,0); 
b) kd = 0,175,0,1275,0,098; 
c) ks = 0,3035,0,315,0,302; 
d) n = 5,0,5,0,5,0. 
G.5.4 Getting PCS values for a lighting position, viewing position, and device values from a BRDF 
Function element 
The brdfAToBx/brdfDToBx BRDF Function tags allows PCS values to be obtained for a given illumination 
angle, viewing angle, and set of device values for the workflow illustrated in Figure G.6.

Figure G.6 — Obtaining PCS values from a BRDF function element 
G.5.5 Getting device values for a lighting position, viewing position, and PCS values from a BRDF 
Function element 
The brdfBToAx/brdfBToDx BRDF Function tags allow device values to be obtained for a given 
illumination angle, viewing angle, and set of device values for the workflow illustrated in Figure G.7. 
 
Figure G.7 — Obtaining PCS values from a BRDF function element 
G.5.6 Getting PCS values for a lighting position, viewing position, and device values from a BRDF 
Structure element 
The BRDF Structure element provides BRDF parameters for a specified BRDF model, as shown in 
Figure G.8. Acquiring PCS values from these parameters requires the implementation of the BRDF model 
using the brdfColorimetricParameterX (BCPx) or brdfSpectralParameterX (BSPx) tags. 
 
Figure G.8 — Obtaining PCS values from a BRDF Structure element 
An example of the implementation of a BRDF model is given in G.5.7. 
G.5.7 Obtain 45/0 PCS from profile that doesn’t use 0:45 geometry and has BRDFStructure tags 
For a profile that doesn’t use 0:45 geometry but has BRDF tags, it is possible to get 0:45 PCS values, as 
illustrated in Figure G.9. If the profile supplies BRDF parameters for a BRDF model with a BRDFStructure 
tag, the PCS values are calculated by using the BRDF model with the brdfColorimetricParameterX (BCPx) 
or brdfSpectralParameterX (BSPx) tags.

Figure G.9 — Obtaining 0:45 PCS values from a BRDF Structure tag 
The following example shows how 0:45 colorimetric PCS values can be calculated from a profile with 
brdfColorimetricParameterX tags: 
Get colour BRDF parameters for device value of (1,0, 0,2, 0,7) from a colorimetric profile with a Blinn‐
Phong BRDF Tag. 
1) Pass device values through brdfColorimetricParameterX to get colour BDF parameters. 
a) the 
brdfColorimetricParameterX 
tag 
returns 
(0,175,0,1275,0,098, 
0,3035,0,315,0,302, 
5,0,5,0,5,0); 
b) kd = 0,175,0,1275,0,098; 
c) ks = 0,3035,0,315,0,302; 
d) n = 5,0,5,0,5,0. 
2) Compute PCS values. 
a) light is at 45° and viewer is at 0°; 
b) Lm can be defined as (0,707,0,707,0); 
c) N (and the view direction) is (1,0,0); 
d) Hm is the half angle between Lm and the viewing direction. Hm is (0,9239,0,3827,0); 
e) the Blinn‐Phong equation is 
































^
^
^
^
,
,
lights
n
p
d
m
m d
s
m
m s
m
I
k
L
N i
k
N H
i
; 
f) 
the dot product Lm·N is 0,707; 
g) the dot product N·Hm is 0,9239; 
h) with im,d and im,s equal to 1,0, Ip = 0,3280,0,3022,0,2726. 
G.5.8 Obtain Spherical PCS from profile that uses 0:45 geometry and has BRDFStructure tags 
An instrument with spherical geometry uses a sphere with highly reflective white coating and a baffled 
light source located near the rear of the sphere. The measurement geometry of a typical 8° sphere 
instrument is illustrated in the simplified diagram shown in Figure G.10.

Key 
a 
viewing port 
b 
specular port 
c 
sample 
Figure G.10 — d:8 measurement using integrated sphere 
The sample is viewed 8° from perpendicular and the associated specular is also at 8°. The specular port 
is located where the specular component impinges on the sphere. Opening the port allows the specular 
component to exit without being detected. 
Acquiring 
spherical 
measurements 
by 
using 
the 
brdfColorimetricParameterX 
(BCPx) 
or 
brdfSpectralParameterX (BSPx) tags in a profile requires that an illumination map be applied to the BRDF 
model, as illustrated in Figure G.11. 
 
Figure G.11 — Obtaining PCS values using an illumination map 
The illumination map is a fully illuminated sphere with a hole at the specular if the specular is not being 
included.

G.6 Rendering intent usage with BRDF data 
The usage of rendering intents with BRDF data mirrors the usage of rendering intents without BRDF data. 
When the illumination and viewing angles match the profile’s default (typically 0:45), the colour from the 
BRDF closely matches the colour of the non‐BRDF transform for the corresponding rendering intent. For 
differing angles the colours are transformed in a similar manner, as illustrated in Figure G.12. 
 
Figure G.12 — Matching PCS values using BRDF and non‐BRDF intents 
G.7 Normal map and height map usage with BRDF data 
A BRDF doesn’t provide spatial information about a surface. Information about the texture of surface can 
be included in a profile through the inclusion of a height map or a normal map. Both types of maps can be 
used to specify the small variations in surface height that are typical with many types of substrates. 
 
Figure G.13 — Magnified images of common papers with different surface characteristics.

Two examples of the surface variations that could be characterized by these maps are illustrated in the 
images shown in Figure G.13, where the left image is matte paper and the right image is a high quality 
semi‐glossy paper. 
A normal map is suitable for use in the 3D graphics technique of normal mapping. This technique 
enhances the appearance of detail without increasing the number of polygons. This technique doesn’t 
alter the geometry, but provides a shader with a high‐res map of surface orientation. This surface 
orientation is then used when the BRDF is applied. Normal mapping can have unrealistic results when 
the variations in surface height are large. For typical substrates the variation in height is small enough 
for this technique to appear realistic. 
A height map can be used with the technique of displacement mapping. Displacement mapping alters the 
geometry in the scene and leads to correct outlines and shadows. 
When a texture is used for 3D rendering it is typically not of high enough resolution to be applied across 
the entire surface. The texture is typically repeated across the surface so that the entire surface can be 
covered and the correct resolution can be maintained. When the texture is repeated across the surface 
the boundaries between the edges of the texture need to be seamless so that the edges between the 
borders of the texture are not visible. 
It is possible to compute a height map from a normal map and a normal map from a height map using 
numerical techniques.

Annex H 
(informative) 
 
Directional emissive colour 
The light emission experienced by an observer often changes as an observer views an emissive surface 
(display) viewed from different angles as well as focusing upon different positions in the field of view. An 
example is found in Figure H.1. The directional tags are implemented as multiProcessElement tags that 
take viewing angle and relative position with either device or PCS values and return PCS or Device values 
associated with the expected observer experience. 
 
Key 
X 
horizontal position (‐0.7) 
Y 
vertical position (+0.6) 
Φ 
azimuth angle (‐70°) 
θ 
zenith angle (50 °) 
Figure H.1 — Viewing angles relative to display 
The forward directional tags (directionalAToB0Tag, directionalAToB1Tag, directionalAToB2Tag, 
directionalAToB3Tag, 
directionalBToA0Tag, 
directionaDToB0Tag, 
directionaDToB1Tag, 
directionaDToB2Tag, directionaDToB3Tag) provide a means of describing the observed colour or 
spectral emission based upon viewing angle and relative position on the display. 
The reverse directional tags (directionalBToA1Tag, directionalBToA2Tag, directionalBToA3Tag, 
directionalBToD0Tag, directionalBToD1Tag, directionalBToD2Tag, directionalBToD3Tag) provide a 
means of determining the device values needed to obtained an observed colour or spectral emission 
based upon viewing angle and relative position on the display.

Annex I 
(informative) 
 
Multiplex connection spaces 
I.1 Introduction 
A foundational principle of ICC‐based colour management has been the use of a PCS to connect profiles. 
A PCS provides the answer to the question “What does the colour look like?” when defined 
colorimetrically, or “What relationship does the colour have to light?” when defined spectrally. 
An alternative method of connecting profiles can be said to have always existed, but has seldom been 
concretely identified. When two profiles have the same signature in the device colour space field of their 
profile headers and their assumptions about device channel encoding are the same, then such profiles 
can be connected together by passing the device channel results from one profile as input data to the next 
profile. This can potentially be done by either the CMM directly or by an application making successive 
calls to a CMM that does not support device channel connection. When profiles are connected in this 
manner a kind of “Device Connection Space” is formed that answers the questions “What is the recipe for 
the colour?” or just simply “What is it?” with the implication that the meaning of the colour encoding is 
only defined by the device channel values provided and used by the profiles involved. 
One limitation of using such a “Device Connection Space” is that both the number of channels and order 
of the channels need to be the same for both profiles. This is because there is no implicit processing 
associated with “Device Connection Space” channel connection. For each and every channel in the 
connection space, data from the ith channel of one profile is passed directly to the ith channel of the next 
profile without any modification of the channel data value. 
The concept of a “Multiplex Connection Space” (MCS) as defined by this document essentially extends the 
concept of a “Device Connection Space” to allow for flexibility in both the number and order of the 
channels while maintaining the same “What is it?” concept of the channel data encoding. 
MCS channel connection flexibility enables various ICC based workflows that would be difficult if not 
impossible to otherwise implement. 
No processing of the actual data is performed when MCS channel data are passed from one profile to the 
next profile across the MCS connection. The only processing that is performed is routing and initialization 
of “connected” Multiplex channels. MCS channels have no processing relationship to PCS channels as far 
as a CMM is concerned (in the same manner that there is no processing relationship between device 
channels and PCS channels). Any processing that is done between MCS and PCS connections is provided 
by transformation tags within the ICC profiles being used. 
I.2 MCS connection basics 
MCS usage is identified by the MCS field of the profile header, which contains a signature indicating the 
number of channels participating in the MCS. 
The flags field in the profile header has also been extended to indicate that the MCS channels defined by 
the profile need to form a proper subset of the MCS channels defined in the profile that is being connected 
to. This logic is better understood relative to the example of connecting a MultiplexIdentification (MID) 
profile to a MultiplexVisualization (MVIS) profile using MCS connection. Four possible use cases of MCS 
subset flag combinations exist. 
i) 
If the neither the MID profile nor the MVIS profile have the MCS subset flag set then there are no 
subset requirements.

ii) If only the MID profile has the MCS subset flag set then all of the MCS channels in the MID profile need 
to be present in the MVIS profile (i.e. the MID MCS channels need to be a subset of the MVIS MCS 
channels). 
iii) If only the MVIS profile has the MCS subset flag set then all of the MCS channels in the MVIS profile 
need to be present in the MID profile (i.e. the MVIS MCS channels need to be a subset of the MID MCS 
channels). 
iv) If both the MID and MVIS profiles have the MCS subset flag then both profiles need to contain the 
same set of MCS channels (though order of the MCS channels can vary). 
MCS connection requires that these flags, along with the multiplexTypeArrayTags, be used to determine 
whether the MCS channels meet the subset requirements of both the profiles. 
The multiplexTypeArrayTag defines names for each of the channels in the MCS. MCS channel data routing 
is based upon matching channel names in the profiles being connected. 
The optional multiplexDefaultValuesTag provides default values for channels that are not present in a 
source profile. 
Four classes of profile are able to participate in MCS connection. Two can be used as input and two can 
be used as output. Input class profiles and MultiplexIdentification class profiles can provide AToM0 tags 
that transform device channel data to MCS channel data; MultiplexLink class profiles provide MToA0 tags 
that transform MCS channel data to device channel data; and MultiplexVisualization class profiles provide 
either MToS0 (spectral) or MToB0 (colorimetric) tags to provide transforms that go from MCS channel 
data to PCS channel data (spectral or colorimetric). 
When MCS connection routing is determined, channels with identical names are “connected”. Thus, for 
each MCS channel of the source profile data are passed directly to an MCS channel of the destination 
profile that has an identical name. Source MCS Channel data are not used when the destination profile 
does not have an MCS channel with an identical name. Destination MCS channels are passed default values 
(either zero or from the multiplexDefaultValuesTag) when the source MCS does not have an MCS channel 
with an identical name. 
I.3 MCS connection examples 
Examples of a few possible MCS workflow connections are depicted in Figures I.1 to I.5 (not to be 
considered an exhaustive set).

NOTE 
This connection would be expected to fail if the MCS subset requirement was enabled for either the MID 
or MVIS profile due to the fact that their multiplex channels are not subsets of one another. 
Figure I.1 — Workflow with NO multiplex channel subset requirements 
 
NOTE 
Value of zero is passed into MVIS channel index 3 because no multiplexDefaultValuesTag is defined in 
the MVIS profile. 
Figure I.2 — Workflow with requirement that multiplex channels of MID profile are a subset of 
the multiplex channels of the MVIS profile

NOTE 
Data from MID profile’s channels indexed 1 and 4 are ignored in the connection. 
Figure I.3 — Workflow with requirement that multiplex channels of the MVIS profile are a subset 
of the multiplex channels of the MID profile 
 
Figure I.4 — Workflow where MID and MVIS profiles have equivalent multiplex channels

Figure I.5 — Workflow with NO multiplex channel subset requirements using a MultiplexLink 
profile

Annex J 
(informative) 
 
ColorEncodingSpace profiles 
ColorEncodingSpace profiles allow for profile files that have minimum data structure which can be 
embedded in images with clear, concise, and non‐redundant (canonical) information relative to a 
“named” reference that is provided to the CMM for determining the actual transforms to apply. Because 
the actual transformation is not defined by the profile, the CMM is responsible for determining/defining 
the transform to use. 
Various methods can be employed by a CMM to provide the appropriate transform. 
One method of implementing support for ColorEncodingSpace profiles within a CMM is to utilize a 
repository of either fully specified ColorEncodingSpace profiles (described below) that provide the 
information to establish the needed transforms, or profiles of other classes (e.g. display, colorspace) that 
also contain a referenceNameTag that associates the profile with a named colour encoding space. 
When a ColorEncodingSpace profile is presented to the CMM, the CMM could look for a profile in its 
repository that has a matching colour encoding space name in the referenceNameTag of the matching 
profile (or colorSpaceNameTag if the referenceNameTag is set to “ISO 22028‐1”). If the matching profile 
is not a ColorEncodingSpace profile then the profile can directly be used in place of the presented profile, 
and any optional parameters in the presented profile will be ignored. 
If the matching repository profile is a fully specified ColorEncodingSpace profile then the 
colorSpaceNameTag of the matching repository profile will have the same text as the profile presented 
to the CMM, and the colorEncodingParamsTag of the matching repository profile will define all of the 
parameters for the colour encoding space (as defined by ISO 22028‐1)[2]. These parameters can then be 
used (along with any overrides provided by the presented profile’s colorEncodingParamsTag) to 
dynamically create a temporary profile to be used to perform colour transforms in place of the presented 
profile. 
The information in the colorEncodingParamsTag represents (to some degree) a logical replacement of 
the Matrix/TRC architecture defined in ISO 15061‐1 with the addition of viewing condition information 
that can be used along with a colour appearance model to correct for differences in viewing conditions. 
Therefore, a temporary profile can be created using a transform multiProcessElementsTag containing a 
curve set element and matrix element populated with information from the colorEncodingsParamsTag 
data with appropriate PCC tags that utilize a matrix element and/or colour appearance elements to adjust 
for differences in viewing conditions. 
The temporary profile might be deleted when it is no longer needed to perform colour transformations.

Annex K 
(informative) 
 
Workflow scenarios and CMM processing control options 
K.1 Introduction 
Multiple workflow scenarios are enabled when profiles are used that contain more than one tag with 
encoded transforms. Additionally, multiple workflow scenarios are possible when a colour management 
module (CMM) implements alternative processing operations with existing transforms in profiles. 
Unambiguous operation is accomplished through CMM processing controls selected using Application 
Programing Interfaces (APIs) that uniquely select and configure particular workflow scenarios. 
Specific workflow scenarios are not defined by this document. Rather, they are defined in ICS documents 
(separate from this document) which outline explicit profile encoding requirements as well as CMM 
processing controls related to each workflow scenario that are specified by the ICS. 
Some processing control options (and associated workflow scenarios) are implied when using a profile 
that contains a single transform or transform type. Other processing control options are implicitly 
selected when a CMM has limited implementation support for transform types or processing options. 
Otherwise explicit CMM processing control options are used to select and achieve unambiguous 
operation. For some workflow scenarios multiple processing control options are combined to uniquely 
select and control the operation of the workflow scenario. 
Several example CMM processing control options are described in K.2. 
K.2 Example CMM processing control options 
K.2.1 Rendering intent selection and processing 
Rendering intent selection is a basic CMM processing control option associated with both this document 
and ISO 15067. Rendering intent selection is associated with both tag selection (see 8.14) and PCS 
processing (see Annex A). Rendering intent selection is used in most cases in conjunction with transform 
PCS selection (see K.2.4) and transform type selection (see K.2.5). 
K.2.2 Application of Black Point Compensation (BPC) 
Black Point Compensation (BPC) involves an additional PCS processing step in conjunction with 
colorimetric PCS processing (see K.2.4). The operations involved with BPC processing are specified by 
ISO 18619. 
K.2.3 Forward/Reverse transform selection 
A forward transform converts from a device, MCS, or colour space encoding to a PCS. A reverse transform 
converts from a PCS to a device, MCS or colour space encoding. Forward/Reverse transform selection is 
often implicitly determined by the position of the profile in the sequence of profiles being applied by the 
CMM (possibly in conjunction with the colour spaces being used). In other cases there may not be a 
forward/reverse transform associated with the transform type in which case forward/reverse transform 
selection is implicitly determined.

K.2.4 Transform PCS selection 
Transform PCS selection involves determining the set of tags associated with a transform type that work 
with either a colorimetric‐based PCS or a spectrally based PCS. Transform PCS selection is generally also 
associated with rendering intent selection (see K.2.1) in addition to transform type selection (see K.2.4). 
Colorimetric PCS‐based transforms use the colorimetric PCS defined by the PCS field in the profile header 
along with other PCC metadata. Spectral PCS‐based transforms use the spectralPCS, spectralRange, and 
biSpectralRange fields in the profile header along with other PCC metadata. 
NOTE 
This CMM processing control selection will be implicitly determined when connecting with a profile 
where only one PCS type is present. 
Annex A provides information about PCS transformations that are performed when connecting forward 
transforms of one PCS type to reverse transforms of a different PCS type. 
K.2.5 Transform type selection 
K.2.5.1 General 
Transform type selection is used to select the set of transforms that have a common processing purpose. 
K.2.5.2 provides a list of transform processing types associated with tags in this document. 
In some cases transform type selection only provides a hint as the actual transform to use is directly 
implied by the fact that only one transform type is present in a profile. 
K.2.5.2 Specific transform processing types 
K.2.5.2.1 Colour transform processing 
The most common form of transform used in ICC profiles is the colour transform. Colour transform 
processing usually involves transforming between a device or colour space encoding and a colorimetric 
or spectrally based PCS (in either direction) with transform PCS selection (see K.2.4) providing the means 
of selecting which type of PCS is involved and forward/reverse transform selection (see K.2.3) used to 
select which direction. 
Two exceptions to this basic use of colour transform are used by Abstract and DeviceLink profiles. 
Abstract profiles use colour transforms that convert between a common PCS type – either colorimetric 
or spectral depending on the transform PCS selection (see K.2.4). DeviceLink profiles use a special form 
of colour transform that substitutes the use of the destination device colour space signature for the 
colorimetric PCS (with no PCS processing being performed). 
Relevant tags for forward colour transform processing using a colorimetric PCS include: AToB0Tag (see 
9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), and AToB3Tag (see 9.2.4). 
Relevant tags for reverse colour transform processing using a colorimetric PCS include: BToA0Tag (see 
9.2.38), BToA1Tag (see 9.2.39), BToA2Tag (see 9.2.40), and BToA3Tag (see 9.2.41). 
Relevant tags for forward colour transform processing using the spectral PCS include: DToB0Tag (see 
9.2.76), DToB1Tag (see 9.2.77), DToB2Tag (see 9.2.78), and DToB3Tag (see 9.2.79). 
Relevant tags for reverse colour transform processing using the spectral PCS include: BToD0Tag (see 
9.2.42), BToD1Tag (see 9.2.43), BToD2Tag (see 9.2.44), and BToD3Tag (see 9.2.45). 
K.2.5.2.2 Direct BRDF processing 
With direct BRDF processing the bidirectional reflectance distribution function (BRDF) is implemented 
directly in the profile transform and the CMM is used to determine results for rendering purposes. The 
application of a BRDF involves providing the viewing and lighting angles in addition to device/colour 
space/PCS encoding. Transform PCS selection (see K.2.4) provides the means of selecting which type of

PCS is involved, and forward/reverse transform selection (see K.2.3) is used to select which direction. 
Forward direct BRDF processing transforms convert the combination of viewing angles, lighting angles, 
and device/colour space encoding to PCS values. Reverse direct BRDF processing transforms convert 
from viewing angles, lighting angles and PCS values to device/colour space encoding. Further discussion 
of BRDF processing can be found in Annex G. 
Relevant tags for forward direct BRDF processing using a colorimetric PCS include: brdfAToB0Tag (see 
9.2.14), brdfAToB1Tag (see 9.2.15), brdfAToB2Tag (see 9.2.16), and brdfAToB3Tag (see 9.2.17). 
Relevant tags for forward direct BRDF processing using a spectral PCS include: brdfDToB0Tag (see 
9.2.26), brdfDToB1Tag (see 9.2.27), brdfDToB2Tag (see 9.2.28), and brdfDToB3Tag (see 9.2.29). 
Relevant tags for reverse direct BRDF processing using a colorimetric PCS include: brdfBToA0Tag (see 
9.2.18), brdfBToA1Tag (see 9.2.19), brdfBToA2Tag (see 9.2.20), and brdfBToA3Tag (see 9.2.21). 
Relevant tags for reverse direct BRDF processing using a spectral PCS include: brdfBToD0Tag (see 
9.2.22), brdfBToD1Tag (see 9.2.23), brdfBToD2Tag (see 9.2.24), and brdfBToD3Tag (see 9.2.24). 
K.2.5.2.3 Parametric‐based BRDF processing 
With parametric BRDF processing the BRDF the profile only provided parameters to a function that is 
typically applied by separate 3D rendering system. A single set of BRDF parameters can be used to 
describe appearance for any viewing/illuminating angle. Transform PCS selection (see K.2.4) provides 
the means of selecting which type of PCS is involved. Parameters can be applied to separate device/PCS 
values or parameters can be defined for each PCS channel. Parametric‐based BRDF processing transforms 
convert from device/colour space encoding to PCS values (a forward transform). Further discussion of 
BRDF processing can be found in Annex G. 
Relevant 
tags 
for 
parametric 
BRDF 
processing 
using 
a 
colorimetric 
PCS 
include: 
brdfColorimetricParameter0Tag 
(see 
9.2.6), 
brdfColorimetricParameter1Tag 
(see 
9.2.7), 
brdfColorimetricParameter2Tag (see 9.2.8) and brdfColorimetricParameter3Tag (see 9.2.9). 
Relevant tags for parametric BRDF processing using a spectral PCS include: brdfSpectralParameter0Tag 
(see 9.2.10), brdfSpectralParameter1Tag (see 9.2.11), brdfSpectralParameter2Tag (see 9.2.12), and 
brdfSpectralParameter3Tag (see 9.2.13). 
K.2.5.2.4 MCS to parametric BRDF processing 
The operation of MCS to parametric BRDF processing is identical to parametric‐based BRDF processing 
(see K.2.5.2.3) with the exception that MCS channel data with associated channel routing (see Annex I) is 
used as the input to the transform instead of device/colour space encoding. Transform PCS selection (see 
K.2.4) provides the means of selecting which type of PCS is involved. 
Further information about MCS handling can be found in Annex I. 
Relevant tags for MCS to parametric BRDF processing using a colorimetric PCS include: brdfMToB0Tag 
(see 9.2.30), brdfMToB1Tag (see 9.2.31), brdfMToB2Tag (see 9.2.32), and brdfMToB3Tag (see 9.2.33). 
Relevant tags for MCS to parametric BRDF processing using a spectral PCS include: brdfMToS0Tag (see 
9.2.34), brdfMToS1Tag (see 9.2.35), brdfMToS2Tag (see 9.2.36), and brdfMToS3Tag (see 9.2.37). 
K.2.5.2.5 Device to MCS processing 
Device to MCS processing is solely associated with the AToM0Tag (see 9.2.5). The device to MCS 
processing transform selection is implicitly used with MultiplexLink profiles (see 8.12). Explicit CMM 
processing control options to select MCS to device are used for specific workflow scenarios (defined by 
an ICS) when multiple transform types are present in a profile (for an example see 8.3). 
Further information about MCS handling can be found in Annex I.

K.2.5.2.6 MCS to device processing 
MCS to device processing is solely associated with the MToA0Tag (see 9.2.90). The MCS to device 
processing transform selection is implicitly used with MultiplexIdentification profiles (see 8.11). Explicit 
CMM processing control options to select device to MCS processing are used for specific workflow 
scenarios (defined by an ICS) when multiple transform types are present in a profile. 
Further information about MCS handling can be found in Annex I. 
K.2.5.2.7 MCS to PCS processing 
MCS to PCS processing involves transforming from MCS channels to a colorimetric or spectrally based 
PCS with transform PCS selection (see K.2.4) providing the means of selecting which type of PCS is 
involved. Further information about MCS handling can be found in Annex I. 
Relevant tags for MCS to PCS processing using a colorimetric PCS include: MToB0Tag (see 9.2.91), 
MToB1Tag (see 9.2.92), MToB2Tag (see 9.2.93), and MToB3Tag (see 9.2.94). 
Relevant tags for MCS to PCS processing using a spectral PCS include: MToS0Tag (see 9.2.95), MToS1Tag 
(see 9.2.96), MToS2Tag (see 9.2.97), and MToS3Tag (see 9.2.98). 
K.2.5.2.8 Named colour processing 
Named colour processing is solely associated with the namedColorTag (see 9.2.99). Named colour 
processing transform selection is implicitly used with NamedColor profiles (see 8.10). Explicit CMM 
processing control options to select named colour processing are used for specific workflow scenarios 
(defined by an ICS) when multiple transform types are present in a profile. 
CMM processing control options are used in conjunction with named colour processing transforms to 
select transform direction (see K.2.3) between tints of named colours and device values or PCS values, or 
transform PCS selection to determining whether to use colorimetric or spectral information (see K.2.4). 
Addition CMM processing control options might involve selection of tint‐based measurement over a 
background. 
Named colour processing may involve using alternate CMM APIs from that used by colour transforms 
because tints of named colours are involved and names are provided as part of the transformation. 
Further information about named colours can be found in Annex D. 
K.2.5.2.9 Directional emissive processing 
The application directional emissive processing involves providing the relative position on the display 
and viewing angles in addition to device/colour space encoding. Forward directional emissive processing 
transforms convert the combination of relative position, viewing angles, and device/colour space 
encoding to PCS values. Reverse directional emissive processing transforms convert from relative 
position, viewing angles, and PCS values to device/colour space encoding. Further directional emissive 
processing can be found in Annex H. 
Relevant tags for forward directional emissive processing using a colorimetric PCS include: 
directionalAToB0Tag (see 9.2.60), directionalAToB1Tag (see 9.2.61), directionalAToB2Tag (see 9.2.62), 
and directionalAToB3Tag (see 9.2.63). 
Relevant tags for forward directional emissive processing using a spectral PCS include: 
directionalDToB0Tag (see 9.2.72), directionalDToB1Tag (see 9.2.73), directionalDToB2Tag (see 9.2.74), 
and directionalDToB3Tag (see 9.2.75). 
Relevant tags for reverse directional emissive processing using a colorimetric PCS include: 
directionalBToA0Tag (see 9.2.64), directionalBToA1Tag (see 9.2.65), directionalBToA2Tag (see 9.2.66), 
and directionalBToA3Tag (see 9.2.67).

Relevant tags for reverse directional emissive processing using a spectral PCS include: 
directionalBToD0Tag (see 9.2.68), directionalBToD1Tag (see 9.2.69), directionalBToD2Tag (see 9.2.70), 
and directionalBToD3Tag (see 9.2.71). 
K.2.6 Alternate PCC 
Profile Connection Conditions (PCC) information (see 6.3.2) is present in a profile when either a non‐
standard PCS is used or a spectral PCS is used. PCC information is used as part of PCS processing (see 
Annex A) in cases where spectral viewing condition information is applied or conversions from/to 
custom colorimetry is performed. 
Alternate PCC information is used instead of the PCC information in the profile when alternate profile 
connection condition information is provided to a CMM as part of the processing control options used to 
configure the application of a profile. 
K.2.7 CMM environment variable usage 
CMM environment variables are accessed by the calculator element ‘env’ operator (see 11.2.1.4). The 
values for CMM environment variables are provided using CMM processing control options to define 
values for environment variables with given signatures. ICSs define the CMM environment variable 
signatures and value encoding for specific workflow scenarios. 
Calculator element scripts in profiles check the status of applying the ‘env’ operator to determine whether 
the environment value has been provided and perform appropriate operations when a variable is not 
available. 
CMM environment variables may not be available when processing a profile because either the CMM does 
not provide CMM environment variable passing support (implicitly defining no environment variables as 
part of CMM processing control options) or the calling application has not provided values for the 
variables using CMM processing control options for the CMM environment variables. 
K.2.8 Calculator element ‘solv’ operator support 
The support for implementing the calculator element ‘solv’ operator is optional (see 11.2.1.7) for some 
workflow scenarios based on ICS requirements. In such cases the profile calculator script either does not 
use the ‘solv’ calculator element operator or it checks the status of the operator and performs appropriate 
operations. A CMM processing control option is used to control whether the ‘solv’ operator processing 
should be enabled when a CMM provides support for the ‘solv’ operator. A CMM that does not provide 
‘solv’ operator support implicitly disables this CMM processing control option. 
K.2.9 Application of HDR to SDR transforms 
The use of HDR to SDR transform tags (see 9.2.X, 9.2.X+1, 9.2.X+2, 9.2.X+3) is indicated when bit 3 is set 
in the profile flags field (bytes 44 to 47) of the profile header (see 7.2.13) and the same bit is NOT set in 
the immediately succeeding profile.  A CMM processing control option may be used to disable the 
application of an HDR to SDR transform tag when it is otherwise indicated.

Bibliography 
[1] 
ISO 18619, Image technology colour management — Black point compensation 
[2] 
ISO 22028‐1, Photography and graphic technology — Extended colour encodings for digital image 
storage, manipulation and interchange — Part 1: Architecture and requirements 
[3] 
ANSI CGATS TR 001:1995, Graphic Technology — Color Characterization Data for Type 1 Printing 
[4] 
CIE 159:2004, A colour appearance model for colour management systems: CIECAM02, CIE Central 
Bureau, Vienna, Austria 
[5] 
Li CJ, Luo MR, Testing the robustness of CIECAM02, Color Res Appl (30) (2005) 99‐106. 
[6] 
Süsstrunk S, R8‐07, CAT in CIECAM02 
[7] 
Süsstrunk S, Brill MH, The nesting instinct: Repairing non‐nested gamuts in CIECAM02, late 
breaking‐news paper, 14th SID/IS&T Color Imaging Conference Scottsdale, AZ, (2006) 
[8] 
Brill, MH, Süsstrunk S, Repairing gamut problems in CIECAM02: A progress report, Color Res 
Appl 33 (2008), 424‐426; and Erratum, p. 493 
[9] 
DESHPANDE K. “N‐colour separation methods for accurate reproduction of spot colours,” Ph.D. 
dissertation, University of the Arts London, May 2015 
[10] 
Green PJ, A test target for defining media gamut boundaries, Proc. SPIE 4300, (2001) 105‐113 
[11] 
CIE 015:2018, Colorimetry 4th Edition, CIE Central Bureau, Vienna, Austria 
[12] 
Rivest RL, RFC1321: The MD5 Message‐Digest Algorithm, 1992, 
https://tools.ietf.org/html/rfc1321 
[13] 
Unicode, Inc., Unicode Core Specification, http://www.unicode.org/versions/latest/ 
[14] 
World Wide Web Consortium, Extensible Markup Language (XML) 1.0 (Fifth Edition), 2008, 
http://www.w3.org/TR/REC‐xml 
[15] 
ITU‐R Recommendation BT.709‐6, Parameter values for the HDTV standards for production and 
international programme exchange 
[16] 
ITU‐R Recommendation BT.2020‐2, Parameter values for ultra‐high definition television systems 
for production and international programme exchange 
[17] 
ITU‐R Recommendation BT.2100‐2, Image parameter values for high dynamic range television 
for use in production and international programme exchange 
[18] 
Supplement 19 to ITU‐T H‐series Recommendations (10/2019) ‐ Usage of video signal type code 
points 
[19] 
ISO 22028‐5:2023 Photography and graphic technology — Extended colour encodings for digital 
image storage, manipulation and interchange — Part 5: High dynamic range and wide colour 
gamut encoding for still images (HDR/WCG)

[20] 
ISO/IEC 29170‐2:2015/Amd 1:2020 Information technology — Advanced image coding and 
evaluation — Part 2: Evaluation procedure for nearly lossless coding — Amendment 1: 
Evaluation procedure parameters for nearly lossless coding of high dynamic range media and 
image sequences