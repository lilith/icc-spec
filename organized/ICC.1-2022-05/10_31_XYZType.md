# 10.31 XYZType

The XYZType contains an array of three encoded values for PCSXYZ, CIEXYZ, or nCIEXYZ values. The 
number of sets of values is determined from the size of the tag. The byte assignment and encoding shall be as 
given in Table 85. The signed encoding allows for implementation optimizations by minimizing the number of 
fixed formats. 
Table 85 — XYZType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘XYZ ’ (58595A20h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to end 
Variable 
An array of PCSXYZ, CIEXYZ, or nCIEXYZ values 
XYZNumber

Annex A 
(informative) 
 
Data colour encodings and rendering intents 
A.1 General 
The colour profile format defined in this ICC specification supports a wide variety of colour encodings divided 
into three basic families which are nCIEXYZ based, RGB based and CMYK based. An achromatic (grey) colour 
space is also specified. The basic spaces, together with spaces which are derived from them, are given in 
Table A.1. 
Table A.1 — Colour encoding types supported 
Base space 
Description 
Derivative spaces 
nCIEXYZ 
Base CIE device-independent colour space 
CIELAB, PCSXYZ, PCSLAB, 
CIELUV, CIEYxy 
GRAY 
Monochrome device-dependent colour space 
 
RGB 
Base device-dependent colour space 
HLS, HSV, YCbCr 
CMY 
Base device-dependent colour space 
 
CMYK 
Base device-dependent colour space 
 
 
The CIE colour spaces are defined in CIE 15. Derivatives of the nCIEXYZ space are defined as connection 
spaces (PCSXYZ and PCSLAB) in order to provide the unambiguous colour specification required (see Annex D 
for further information). The device dependent spaces above are only representative and other device 
dependent colour spaces can be used without needing to update the profile format specification or the software 
that uses it. Such spaces are specified in this ICC specification as xCLR (where x is 2 to 15, see Table 19). 
A.2 Colour measurement parameters 
The default measurement parameters for the PCS, and all other colour spaces defined in this ICC specification, 
are based on ISO 13655. 
NOTE 
ISO 13655 requires that reflectance measurements be made using a 0°:45° or 45°:0° measurement geometry 
and that tristimulus values be calculated for a standard illuminant of D50 using the 1931 CIE standard colorimetric observer. 
The only deviation from that specification is that all tristimulus values are divided by 100 so that Y  1 for the 
perfect diffuser (and for the media white point following calculation of media-relative values). ISO 13655 
currently makes provision for either a black or white backing for making measurements for reflecting media. 
Many users of colour management systems prefer to use a white backing for this purpose. 
One of the first steps in profile building involves determining the colorimetry of a set of colours from some 
imaging test object or reproduction medium. The colorimetric values need to be corrected for flare, if the 
measurement conditions are such that they produce a level of flare different from that normally associated with 
high quality reflection measurements. Furthermore, if the illumination on the test object or reproduction medium 
differs from the reference illuminant (D50), it is necessary to apply a chromatic adaptation transform to the 
measured values. For the media-relative colorimetric intent, scaling to the media white point is then performed 
to produce values appropriate for the PCS. For the perceptual intent, other factors such as the viewing 
conditions, differences in gamut between the actual and reference media, and user preferences also need to 
be considered by the profile builder.

A PCS illuminant field is provided in the profile header, as defined in 7.2.16. The values contained in this field 
are the nCIEXYZ values of the PCS adopted white, which are equal to the nCIEXYZ values of CIE Illuminant 
D50 [X0,964 2, Y1,000 0, Z0,824 9]. (The PCS illuminant field is not to be confused with the viewing 
conditions tag defined in viewingCondDescTag and viewingConditionsTag, see 9.2.48 and 9.2.49.) 
As described in 6.3, the PCS is based on media-relative colorimetry. This is in comparison to ICC-absolute 
colorimetry. In ICC-absolute colorimetry colours are represented in nCIEXYZ with respect to the PCS adopted 
white. In media-relative colorimetry, colours are represented in PCSXYZ with respect to the media white, e.g. 
unprinted paper for a printer profile. 
The actual media and viewing conditions used in practice will typically differ from the reference conditions. The 
profile specification defines tags which provide information about the actual white point of a given media or 
display and the viewing environment. These tags can be used by a CMM to provide functionality beyond that of 
the default. For example, an advanced CMM could use the tags to provide the option of no or partial chromatic 
adaptation, or to calculate colour appearance correlates for improved dynamic gamut mapping. Tag information 
can also be useful in choosing a profile appropriate for a specific use. 
A.3 PCS encodings 
There are many ways of encoding CIE colorimetry. The nCIEXYZ space represents a linear transformation of 
the average colour matching data, obtained by mixing red, green and blue lights to match all spectral colours, 
derived experimentally in the 1920s. The CIELAB space represents a transformation of the nCIEXYZ space into 
one that is more perceptually uniform. This uniformity allows colour errors to be approximately equally weighted 
throughout its domain. 
This ICC specification provides two methods in order to satisfy conflicting requirements for accuracy and storage 
space. These encodings, a PCSLAB encoding and a 16-bit per component PCSXYZ encoding, are described 
in 6.3.4. While supporting multiple encodings increases the complexity of colour management, it provides 
immense flexibility in addressing different user requirements such as colour accuracy and memory footprint.  
The relationship between PCSXYZ and PCSLAB is given by the set of equations defined in ISO 13655, but 
where the media white point (rather than the illuminant) is used as the relevant white point. Thus 
n
X
X
 is replaced by  
r
i
X
X  (or 
a
mw
X
X
) 
(A.1) 
n
Y
Y  is replaced by  
r
i
Y
Y  (or 
a
mw
Y
Y
) 
(A.2) 
n
Z
Z
 is replaced by  
r
i
Z
Z  (or 
a
mw
Z
Z
) 
(A.3) 
where XaYaZa, XiYiZi, XmwYmwZmw and XrYrZr are as defined in 6.3.2. 
The equations are as follows: 
n
*

Y
L
f
Y
















 
(A.4) 
n
n
*

X
Y
a
f
f
X
Y






















 
(A.5) 
n
n
*

Y
Z
b
f
f
Y
Z






















 
(A.6)

n
n
n

for
,

X
X
X
f
X
X
X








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
 
(A.7) 

n
n
n

for
,

Y
Y
Y
f
Y
Y
Y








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
 
(A.8) 

n
n
n

for
,

Z
Z
Z
f
Z
Z
Z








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
 
(A.9) 

n
n
n

for
,

X
X
X
f
X
X
X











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


 u 
 
(A.10) 

n
n
n

for
,

Y
Y
Y
f
Y
Y
Y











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


 u 
 
(A.11) 

n
n
n

for
,

Z
Z
Z
f
Z
Z
Z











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


 u 
 
(A.12) 
where X, Xn, Y, Yn, Z, Zn are as defined in ISO 13655. 
The PCS encodings do not represent a quantization of the connection space. The purpose of the encodings is 
to allow points within the space to be specified. Since the processing models benefit from interpolation between 
table entries, it is recommended that the interpolated AToB results are used as the inputs to the BToA transforms. 
It is also recommended that the AToB results are not rounded to the nearest encoding value. 
A.4 External and internal conversions 
CMMs or other applications that use ICC tags to perform colour transformations typically need to perform two 
types of data processing in addition to table interpolation. First, because the colour values being processed 
(such as image pixels) will not always match the native precision of an ICC tag (such as a lut16Type or lut8Type), 
it might be necessary to alter the precision of the input to (or results from) these transforms. Second, because 
there is more than one PCS encoding, it might be necessary to convert the output from a first transform before 
applying it to the input of a second transform. These two types of additional processing can be thought of as 
primarily affecting the external and internal interfaces of ICC processing, respectively. 
In the first (external) case, the appropriate conversion method is to multiply each colour value by (2M1)/(2N1), 
where N is the starting number of bits and M is the required number of bits. This converts a number with values 
from 0 to (2N1) to a number with values from 0 to (2M1). For example, to prepare an 8-bit image value for 
input to a lut16Type tag the scale factor is (2161)/(281)  (65 535,0)/(255,0)  257,0. Note that the colours 
represented by the scaled numbers (be they device coordinates or values in some other colour space) are not 
intentionally altered by the change in precision. For example, if a particular image value represents a PCSLAB 
L* of 31,0, then the scaled value is also intended to represent a PCSLAB L* of 31,0. However, a reduction in 
precision might force a small error. Additionally, if an integer value is required from the scaling operation, it can 
be obtained via rounding rather than truncation. 
In the second (internal) case, the appropriate conversion uses the equations specified in A.3 to convert between 
PCSXYZ and PCSLAB.

Annex B 
(informative) 
 
Embedding profiles 
B.1 General 
Guidelines on embedding ICC profiles in media objects is given in ICC Technical Note 10-21 Embedding Profiles 
[20]

Annex C 
(informative) 
 
Relationship between ICC profiles and PostScript CSAs and CRDs 
C.1 General 
When ICC profiles are used to generate PostScript “color space arrays” (CSAs) or “color rendering dictionaries” 
(CRDs) it is useful to be able to identify the profile used to define the CSA or CRD. This can be achieved by 
adding the following keys to the CSA or CRD. This mechanism does not rely on comments, and enables a 
parser to obtain the original profile from outside the PostScript file. 
C.2 Profile identification keys for a PostScript CSA 
The following keys are recommended by Adobe Systems for inclusion in PostScript (and EPS) colorspace 
arrays: 
a) 
/CreationDate (string): Identifies the date and time at which the colorspace array was created or most 
recently modified. It is recommended that the value of this entry is coordinated with the 
calibrationDateTimeTag attribute of any associated ICC profile, and that its syntax conforms to this ICC 
specification and ASN.1 as defined in ISO/IEC 8824[1]. 
b) 
/RenderingIntent (name or string): Identifies the rendering intent that this colorspace array is designed 
to achieve. The options are: AbsoluteColorimetric, RelativeColorimetric, Saturation or Perceptual. 
c) 
/Description (string): 7-bit ASCII description string from the ICC profile ‘desc’ tag. 
d) 
/Copyright (string): 7-bit ASCII copyright string from the ICC profile ‘cprt’ tag. 
NOTE 
In profiles conforming to this ICC specification (ICC v4.0), the copyright and description strings are 
multi-lingual. Only the U.S. English string from the ICC Profile is present in the CSA/CRD. If the ICC Profile does not 
contain a U.S. English string, one can be computed from the first multilingual string. 
e) 
/ColorSpace (string): Data colour space field of the profile data from the ICC profile header. It is 
recommended that this field corresponds to the 4-character ASCII string representing the colour space 
signature (see 7.2.6). 
f) 
/ProfileID (hexadecimal string): This is the Profile ID of the ICC Profile. It is recommended that this is 
encoded as hexadecimal data, enclosed in < and >. For profiles conforming to ICC.1:2004-10, Profile ID is 
generally present in the profile header. For those ICC profiles not containing a Profile ID, it is preferred that 
a Profile ID is computed using the method described in 7.2.18. 
EXAMPLE 
Colorspace Array (CSA) from Photoshop: 
 
[ /CIEBasedABC 
 
<< 
 
/CreationDate (19990603000000) 
 
/RenderingIntent (Perceptual) 
 
/Description (not Adobe RGB (1998)) 
 
/ColorSpace (RGB ) 
 
/Copyright (Copyright 1999 Adobe Systems Incorporated) 
 
/ProfileID <33BC7F1C156FA0D72F8F717AE5886BD4> 
 
/DecodeLMN [{2.1992 exp}bind {2.1992 exp}bind {2.1992 exp}bind] 
 
 
/MatrixLMN [0.3805 0.7083 0.9959 
 
0.1282 0.0593 0.7144 
 
0.4554 0.2324 0.0145] 
 
/WhitePoint [0.9642 1.0000 0.8249] 
 
>>  
]

C.3 Profile identification keys for a PostScript CRD 
C.3.1 
The following keys are recommended for inclusion in PostScript CRDs by Adobe Systems Inc. in the 
PostScript Language Reference Manual. 
a) 
/CreationDate (string): Identifies the date and time at which the CRD was created or most recently 
modified. It is recommended that the value of this entry be coordinated with the calibrationDateTimeTag 
attribute of any associated ICC profile, and that its syntax conforms to ASN.1, defined in ISO/IEC 8824-1[1]. 
b) 
/RenderingIntent (name or string): Identifies the rendering intent that this CRD is designed to achieve. 
The options are: AbsoluteColorimetric, RelativeColorimetric, Saturation or Perceptual. 
C.3.2 
The use of the following additional keys is also recommended in cases where it is important to establish 
a clear relationship between the CRD and the ICC profile from which it was derived. 
a) 
/Description (string): 7-bit ASCII description string from the ICC profile ‘desc’ tag. 
b) 
/Copyright (string): 7-bit ASCII copyright string from the ICC profile ‘cprt’ tag.  
NOTE 
In profiles conforming to this ICC specification (ICC v4.4), the copyright and description strings are 
multi-lingual. Only the U.S. English string from the ICC Profile is present in the CSA/CRD. If the ICC Profile does not 
contain a U.S. English string, one can be computed from the first multi-lingual string. 
c) 
/ColorSpace (string): Data colour space field of the profile data from the ICC profile header. It is 
recommended that this corresponds to the 4-character ASCII string representing the colour space signature 
(see 7.2.6). 
d) 
/ProfileID (hexadecimal string): ASCII string representation of the hex-encoded Profile ID of the ICC 
Profile. For profiles conforming to this ICC specification (ICC v4.0), Profile ID is generally present in the 
profile header. For those ICC profiles not containing a Profile ID, it is preferred that a Profile ID is computed 
using the method described in 7.2.18.

Annex D 
(informative) 
 
Profile connection space 
D.1 General considerations 
The information necessary to adequately define the PCS is contained in Clause 6 of this ICC specification. 
While complete, this information can be difficult to interpret without the additional explanation and background 
material, along with examples and suggestions, contained in this annex. 
The concept of a PCS is a vital element in the ICC architecture. It allows the profile transforms for input, display, 
and output devices to be decoupled from each other so that they can be combined as needed. A well-defined 
PCS provides the common interface for the individual device profiles as illustrated in Figure D.1. It is the virtual 
destination for source transforms and the virtual source for destination transforms. If the source and destination 
transforms are based on the same PCS definition, even though they are created independently, they can be 
paired arbitrarily at run time by the colour-management engine and will yield consistent and predictable results 
when applied to colour values. 
 
Figure D.1 — PCS illustration 
The key to effective use of the profile specification is an unambiguous definition of the PCS including the 
reference medium. However, there is no reference medium definition that will yield optimal results for all possible 
colour-management scenarios involving all possible input media, all possible output media, and all possible 
market preferences. Where trade-offs are necessary, the preference has been to serve the needs of applications 
in graphic arts and desktop publishing. For this reason the perceptual intent reference medium definition is 
biased toward scenarios that result in output to reflection-print media such as offset lithography, off-press 
proofing systems, computer-driven printers of various kinds, and photographic paper. However, even with this 
bias, the perceptual intent reference medium can be used to provide good results in other applications such as 
video production, slide production, and presentation graphics. Furthermore, the colorimetric rendering intents 
are constructed without bias, to be equally applicable to all applications of colour management. 
An important point to be made is that the PCS is not necessarily intended for the storage of images. Interchange 
colour encodings have been, and will continue to be standardized elsewhere for this purpose, such as the 
ISO 22028 and IEC 61966. The design choices made for these encodings (colorimetric or not, image state, 
reference media, viewing conditions, etc.) might be different than those made for the PCS.

D.2 Encoding of PCS measurements 
D.2.1 General 
The PCSs defined in this ICC specification are based on the CIE 1931 standard colorimetric observer. This 
experimentally derived standard observer has been proven over time to provide a good model for human visual 
system colour matching. If two colours have the same CIE colorimetry they will match if viewed together under 
the conditions for which the CIE colorimetry was defined. However, since imagery is typically produced for a 
wide variety of viewing environments and on media with a wide variety of colour gamuts, it is necessary to go 
beyond simple application of the CIE colour matching system. 
For all rendering intents, the PCS values are specified to be based on CIE colorimetry as defined in ISO 13655 
for reflecting and transmitting media, and colorimetric measurement data chromatically adapted to D50 for 
scene capture and colour displays. ISO 13655 allows different backings for spectral measurement and 
colorimetric computation. Many users prefer to use a white backing for ICC applications. PCS values for the 
media-relative colorimetric rendering intent are scaled in XYZ relative to the media white point. These factors 
are accommodated by the encoding part of the PCS definition. 
It is recommended that all PCS to data encoding transforms in profiles are able to predictably process all values 
in the PCS, regardless of whether the values are outside of the data encoding gamut. 
D.2.2 PCS for perceptual rendering 
The PCS for the perceptual rendering intent is defined as the CIE colorimetry which will produce the desired 
colour appearance if rendered on a reference imaging media and viewed in a reference viewing environment, 
as described in 6.3.3. The reference medium is defined as a hypothetical print on a substrate with a white having 
a neutral reflectance of 89 %, and a density range of 2,459 3. The viewing reference is a standard viewing booth 
conforming to ISO 3664 viewing condition P2, using the recommended 20 % surround reflectance. This is a 
graphics arts and photography print appraisal environment using D50 illumination at a level of 500 lx. 
For the perceptual intent, part of the PCS encoding normalizes the reference medium's white point to the PCS 
white point. This procedure corresponds to using media-relative colorimetry where the reference medium's white 
point is the media white point (media-relative colorimetric intent). Furthermore, the PCSXYZ values of the 
reference medium black point are used as the colour rendering target black point values. This provides a specific 
reference in the PCS for the black point and dynamic range of the target virtual reflection print. 
The choice of a reference medium with a realistic black point for the perceptual intent provides a well-defined 
aim when colour rendering and re-rendering are required. Inputs with a dynamic range greater than a reflection 
print (for example, slide film images, or the colorimetry of high-range scenes) can have their highlights and 
shadows smoothly compressed to the range of the print in such a way that these regions can be expanded 
again without undue loss of detail on output to wide-range media. Note that while this does not impose a limit 
on the precision of the PCS values, it does require that appropriate precision be maintained in both the image 
data and the calculations using that data. 
NOTE 
The PCS encoding defined here is different to that in version 2 of the ICC specification which defined the PCS 
as being the encoded colorimetry of an ideal reflection print on a spectrally non-selective substrate with 100 % reflectance. 
This ideal print had an infinite dynamic range, since black could have 0 % reflectance. 
D.2.3 PCS for colorimetric renderings 
In transforms for the colorimetric intents, the range of valid (but not necessarily physically realizable) PCSXYZ 
values is unrelated to the reference medium white and black points. Instead they reflect instrument readings 
without any colour rendering or re-rendering, apart from the fact that they are defined relative to the actual media 
white as specified in the mediaWhitePointTag. The dynamic range of the PCS for colorimetric transforms is 
therefore infinite. 
It is important to note, as specified above, that the PCS values for the colorimetric rendering intents are based 
on illuminant D50, as specified in ISO 13655. Where measurement data are obtained that do not conform to 
illuminant D50 but have been produced using a different illumination source or adopted white, they are required 
to be chromatically adapted (see D.3 and D.4 for more detail). The adaptation transform employed is defined in

the chromaticAdaptationTag. Furthermore, measurement data for colour displays is required to be chromatically 
adapted to D50 from the white of the display, to which it is assumed for this purpose that the viewer is adapted. 
D.3 Colour measurements 
In order to establish the relationship between the colorimetry encoded in the PCS and the measured colorimetry 
of an actual medium, intended for an actual viewing environment, it is useful to describe the measurement 
conditions more precisely. 
In general, the actual viewing illumination source can have a spectral power distribution different from D50. In 
such cases, it is recommended that the actual illumination source is used in making the colour measurements, 
or, if there is no fluorescence, the actual illumination spectrum can be used to calculate tristimulus values from 
the measured spectral reflectances or transmittances. Also, if the chromaticity of the adopted white is different 
from that of D50, corrections for chromatic adaptation will be incorporated into the colorimetric transforms (see 
D.4 and D.6.1) by the profile builder. For example, an Alexandrite stone appears to be a purple colour when 
viewed under tungsten illumination. The same stone appears to be sea-green when viewed under daylight (i.e. 
D50). If an image of such a stone is captured under tungsten illumination, it is recommended that its PCS 
colorimetry (as produced by the Input profile) corresponds to a purple colour relative to the PCS adopted white. 
For media intended for the graphic arts, it is best that the colour measurements conform to ISO 13655. Here, 
the spectral power distribution of the measurement illumination source is specified to be that of D50. No 
corrections for chromatic adaptation are required in this case, since the chromaticity of the illumination source 
is also that of D50. Other corrections, as discussed below, might still be applicable. Note that the fluorescent 
D50 simulators found in typical professional viewing booths have a chromaticity close to that of D50, but still 
have rather different spectral distributions (different from each other and different from the CIE definition) so 
that the measured, or calculated, tristimulus values can vary noticeably. Often, a better description of the 
observed colour can be obtained by basing the colorimetry on the actual, rather than the theoretical, illumination 
source (see Reference [16]). The CIE colour rendering and metamerism index criteria specified in ISO 3664 
can be used to determine if an actual source is sufficiently close to D50 to minimize spectrally caused visual 
effects. In critical applications, filtered tungsten D50 simulators might be the best choice to minimize these 
effects. 
As specified in 6.3.2, the measurements are assumed not to be contaminated with flare due to the use of low 
quality instruments or poor measurement technique. This does not imply that it is necessary to remove any 
surface reflections that are a typical component of 0°:45° measurements of reflection materials. It is important 
to note that the difference in flare between the specifications for measurement and viewing is neither a 
contradiction nor does it add complexity. It is simply a statement of current practice. The measurement 
conditions have been chosen so as to not require any corrections to high quality measurements of the type 
typically collected for colour management purposes. Similarly, the 0,75 % flare of the reference viewing 
environment was chosen since this is representative of the amount of additional veiling glare contributed by 
high quality, but realistic environments in actual use. 
Because the PCS is more a specification of how to reproduce a desired appearance than it is a specification of 
the appearance itself, it is not necessary and it is not desirable to add the 0,75 % flare to the measurements 
before encoding a colour in the PCS. Instead, the 0,75 % viewing flare is specified to allow compensation for 
any potential difference between the actual viewing environment and the reference environment. 
D.4 Chromatic adaptation 
When a person is looking at a real-world scene, the colour stimulus presented to the retina by any visible surface 
in the scene depends on the spectral composition of the light with which the surface is illuminated. This stimulus 
is what colorimetry attempts to measure, by stipulating how a mixture of three specified stimuli would match it, 
for a standard observer. If the illumination is changed the stimulus will also change. Colorimetry measures the 
change in stimulus and predicts a different colour. However, because of adaptation the appearance of the colour 
does not usually change significantly, except for samples such as the Alexandrite stone mentioned above, 
despite the change in stimulus incident on the eye. This seems to indicate a serious limitation in colorimetry 
which was not created to measure appearance, but only whether two colours match. But this is not the case, 
because a change also occurs in the white point stimulus, so it can be used in defining metrics of appearance 
of varying complexity, which can predict the change in appearance. To understand this, it is necessary to 
understand the way the visual system adapts so flexibly to the colour and intensity of the incident light.

The mechanism can be modelled as follows. Through some means, the system infers the colour and strength 
of the presumed illumination source. (In a normal scene, this inference might be based on specular highlights, 
or the apparent colours of known objects, or some kind of scene average, etc.; for reproductions, the inference 
might be made from the image itself or, as when viewing reflection prints, objects in the real world surrounding 
the image.) The system then uses this information to adjust the “gain” applied to the “cone responses” to the 
colour stimuli (the actual process is not well understood, and is most likely more complicated). The result of this 
adaptation is that the signals received by the brain are much less dependent on the brightness and chromaticity 
of the illumination source, so that objects can be more easily recognized, regardless of whether the light source 
is bright or dim, yellowish or bluish, etc. The adaptive mechanism does not compensate perfectly for the change 
of illumination, however, so objects do appear somewhat different under different illumination. Note that this 
mechanism is operative in moderate to bright environments; adaptation to the dark is a separate phenomenon. 
There are several models which can be used to represent this process. The most common approach uses linear 
scaling of “cone fundamentals” (essentially an approximation of the response of the long, medium and short 
wavelength retinal cones) that are arrived at by a transform from nCIEXYZ. Examples include the von Kries 
transformation, the linear Bradford transformation, CMCCAT97 and CAT02. The corresponding colour data 
used to determine chromatic adaptation transforms do not converge to a single answer, indicating the limitation 
of this simple approach. To minimise the risk of conflict the linear Bradford model is recommended in this ICC 
specification where no reason exists to choose any other. 
This aspect of the PCS definition provides some flexibility to the colour management system as a whole. For 
example, it is possible to transform data from a medium intended for tungsten illumination to a medium intended 
for cool-white-fluorescent. The Input profile handles the adaptation from tungsten to D50, and the Output profile 
handles the adaptation from D50 to cool-white. 
D.5 Aesthetic considerations and the media white point 
Aside from the adaptive effects mentioned above, there is frequently a strong aesthetic preference for 
maintaining highlight detail in all renderings of an image. One way to guarantee this result for typical reflection 
media is to modify the colorimetry of the reproduction so as to factor out the colorimetry of the substrate. This 
approach is called “media-relative colorimetry”, i.e. colorimetry relative to the substrate. In contrast,  
“ICC-absolute colorimetry” is called “relative colorimetry” in the CIE terminology, since the data are normalized 
relative to the perfect diffuser viewed under the same illumination source as the sample. (See Reference [8].) 
According to the media-relative method the PCSLAB media white [100, 0, 0] is associated with the media white 
point, regardless of its actual colorimetry, and all other colours are modified accordingly. 
However, there are applications in which the goal is to reproduce the actual colours of an image (within the 
limitations of colour gamut and dynamic range), even if highlight detail needs to be sacrificed. For instance, the 
goal might be to simulate one medium on another, for proofing purposes. In these cases, the “ICC-absolute” 
colorimetry is required. The ICC specification provides a mechanism for converting “media-relative” into “ICC-
absolute” colorimetry. The profile’s mediaWhitePointTag defines the colorimetry of the actual substrate, 
corrected for differences in the adopted white chromaticity, in CIE 1931 XYZ coordinates (normalized so that 
CIEXYZ Y  1 for the perfect diffusing reflector or transmitter). The mechanism for using these coordinates in 
the required “ICC-absolute” conversion is described in 6.3 and Annex A. 
If the white point mapping discussed above is present in both the input and the output transforms, the white 
point of the input medium will be mapped, by way of the PCS white point, to the white point of the output medium 
(media-relative colorimetric intent). The ICC-absolute colorimetric rendering intent is also enabled through the 
use of the mediaWhitePointTags. 
For the perceptual intent, just as it is necessary to correct for viewing environment differences, it is necessary 
to convert the colorimetry of the actual medium to that desired for the reference medium. This can include 
mapping the white point of the actual medium to the white point of the reference medium. The white point of the 
reference medium is then mapped to the PCS white point [see D.2.2 and D.6.2 e)]. 
In other cases, the goal might be to introduce colour shifts which provide a unique aesthetic effect. (See 
Reference [14], p.425.) In these cases, the white point of the actual medium could be mapped to a colour other 
than the white point of the reference medium. This is another means by which unique value can be added to 
profiles while maintaining interoperability.

D.6 Discussion of colorimetric intents 
D.6.1 Relative and absolute intents 
For ICC-absolute colorimetric transformations in the context of ICC profiles the media values are reproduced 
relative to the PCS adopted white tristimulus values. The reproduction provided by the ICC-absolute colorimetric 
intent is said to be relative to the PCS adopted white, and CIELAB L*  100 for the perfect diffuser. The profile 
format does not define an explicit transform for ICC-absolute colorimetric intent. For a given profile, the nCIEXYZ 
values for the ICC-absolute colorimetric intent are obtained from the media-relative colorimetric transform. 
For media-relative colorimetric transforms in the context of ICC profiles the media values are reproduced relative 
to the media white point. The reproduction provided by the media-relative colorimetric intent is said to be 
media-relative, and PCSLAB L*  100 for media white. The PCSXYZ values for a media-relative colorimetric 
transform are also media-relative, i.e. PCSXYZ Y  1,0 for media white. 
The PCS-side XYZ values of a colorimetric transform (XYZr for media-relative colorimetric transforms, XYZa for 
ICC-absolute colorimetric transforms) are calculated from the CIEXYZ values of the actual medium under the 
actual illumination source (XYZ), scaled by the CIE Y value (the luminance) of the actual adopted white (YAW), 
followed by chromatic adaptation to the PCS adopted white, and, for media-relative colorimetric transforms, 
scaling relative to the media white point.  
The first scaling is shown in Equation (D.1), in which XYZAWR are nCIEXYZ values of colours on the actual 
medium relative to the actual adopted white. For all calculations in this clause, values are not quantized in a 
specific encoding. 
XAWR  X / YAW 
YAWR  Y / YAW 
(D.1) 
ZAWR  Z / YAW 
When the actual adopted white (XYZAW) chromaticity is equal to the PCS adopted white (XYZW) chromaticity 
(see 3.1.1), no chromatic adaptation is required for transforming nCIEXYZ XYZAWR values (relative to the actual 
adopted white) to nCIEXYZ XYZa values (relative to the PCS adopted white). 
Therefore 
XYZa  XYZAWR 
(D.2) 
and 
C

M










 
(D.3) 
When the actual adopted white (XYZAW) chromaticity differs from the PCS adopted white (XYZW) chromaticity 
(see 3.1.16), then chromatic adaptation as described in D.4 is required for transforming nCIEXYZ XYZAWR 
values (relative to the actual adopted white) to nCIEXYZ XYZa values (relative to the PCS adopted white). Prior 
to the chromatic adaptation, the actual adopted white (XYZAW) is required to be normalized as is the PCS 
adopted white (XYZW). 
XNAW  XAW / YAW 
YNAW  YAW / YAW 
(D.4) 
ZNAW  ZAW / YAW 
XYZa  MC(XYZNAW, XYZW) XYZAWR 
(D.5) 
where:

MC 
is the chromatic adaptation matrix, a 3  3 matrix that adapts the nCIEXYZ tristimulus values 
(XYZAWR) from the normalized actual adopted white (XYZNAW) to the PCS adopted white (XYZW), 
see D.4 and Annex E. 
The XYZa values corresponding to the media white point (XYZmw) are placed in the mediaWhitePointTag. 
The media-relative PCSXYZ values (XYZr) are then obtained as follows: 
Xr  (Xi / Xmw)Xa 
Yr  (Yi / Ymw)Ya 
(D.6) 
Zr  (Zi / Zmw)Za 
MC is required to be stored in the chromaticAdaptationTag, 'chad' (63686164h), when the chromaticity of the 
actual adopted white is not equal to the chromaticity of the PCS adopted white. 
NOTE 1 
The scaling between media-relative and ICC-absolute colorimetric values is performed under the assumption 
that the observer is adapted to the adopted white, not to the media white.  
The ICC profile format does not include a separate transform for the ICC-absolute colorimetric intent, and only 
the XYZr values are stored. When using a profile, after obtaining the media-relative colorimetric transform of the 
profile, the XYZa tristimulus values for the ICC-absolute colorimetric intent are calculated, if needed, from the 
media-relative colorimetric values through a simple scaling operation: 
Xa  (Xmw / Xi)Xr 
Ya  (Ymw / Yi )Yr 
(D.7) 
Za  (Zmw / Zi )Zr 
NOTE 2 
Equations (D.4) are equivalent to Equations (1), (2) and (3) in 6.3.2.2. 
Definitions of the symbols used above are summarized in Table D.1. XYZ together identifies tristimulus values 
in the form of a 3 rows by 1 column vector. 
 
 
Table D.1 — Media-relative and ICC-absolute colorimetric rendering intent equation symbols 
Symbol(s) used 
Definition 
MC 
3 × 3 matrix for chromatic adaptation from actual adopted white relative XYZ 
values to PCS adopted white relative XYZ values 
X, Y, Z, XYZAW 
CIEXYZ values for the actual adopted white, in cd/m2 
X, Y, Z, XYZAWR 
nCIEXYZ values for a colour patch on the media under the actual illumination 
source [see Equation (D.1)] 
X, Y, Z, XYZMW 
nCIEXYZ values for the media white point under the actual illumination source 
X, Y, Z, XYZNAW 
nCIEXYZ values for the actual adopted white. Y  1,0 
X, Y, Z, XYZW 
nCIEXYZ values for the PCS adopted white. X  0,964 2, Y  1,0, Z  0,824 9 
X, Y, Z, XYZa 
nCIEXYZ values for ICC-absolute colorimetry 
X, Y, Z, XYZi 
PCSXYZ values for the PCS white point. X  0,964 2, Y  1,0, Z  0,824 9 
X, Y, Z, XYZmw 
nCIEXYZ values for the media white point after adaptation to the PCS adopted 
white [see Equation (D.2)] 
X, Y, Z, XYZr 
PCSXYZ values of a media-relative colorimetric transform

D.6.2 Procedural summary 
The various colorimetric adjustments discussed above can be organized into a computational procedure for 
calculating PCS coordinates for profile transforms. The following procedure is given in the data-to-PCS direction 
for the media-relative colorimetric rendering intent (AToB1Tag) transform. 
a) 
Obtain CIE 1931 XYZ tristimulus values for a set of colour patches on the medium to be profiled. More 
information about measurement procedures is provided in D.3. It is recommended that there is at least one 
measurement of the “media white” and that the tristimulus values of the adopted white are be specified for 
the actual illumination with which the medium is viewed. 
b) 
Remove any measuring instrument flare or excess veiling glare flare from the measured XYZ values as 
needed to match the PCS measurement conditions. It is recommended that veiling glare consistent with 
the measurement conditions is be removed. 
c) 
If necessary, scale the measurement values so they are relative to the actual adopted white by dividing all 
values by the YAW value. After scaling YAWR  1 for the adopted white [see Equation (D.1)]. 
d) 
If the chromaticity of the adopted white is different from that of D50, convert the XYZAWR values from the 
actual adopted white chromaticity to the PCS adopted white chromaticity using an appropriate chromatic 
adaptation transform and Equation (D.2). This can be done by applying a transformation matrix determined 
as described in D.4 and Annex E. The matrix used is required to be specified in the chromaticAdaptationTag. 
e) 
Record the converted media white point tristimulus values (XYZmw) in the mediaWhitePointTag. 
f) 
Convert colorimetry from D50-relative to media-white-relative tristimulus values, by scaling each value by 
the ratio of the PCS adopted white to the media white point [see Equation (D.6)]. After scaling, the XYZ 
values for the media white point will be equal to the XYZ values of the PCS adopted white. 
g) 
Optionally, convert the PCSXYZ coordinates to PCSLAB as described in Annex A. 
h) 
Encode the PCSXYZ coordinates or the PCSLAB coordinates digitally in 8-bit or 16-bit representations, as 
defined in 6.3.4. 
These values can now be used to populate the AToB1Tag. 
D.6.3 Example 
This example shows how the standard data for SWOP, as published in CGATS TR001, could be used when 
building a data to PCS transform for the media-relative colorimetric intent. The TR001 data can be used as the 
measurement data needed for step a in D.6.2. The example shows how white and black would be converted 
into PCS values for a transform implementing the media-relative colorimetric rendering intent of a profile. 
a) 
The white (no colorant, Patch 26 of IT8.7/3) and black (100 % of all colorants, Patch 24 of IT8.7/3) patches 
have the nCIEXYZ values given in Table D.2. 
Table D.2 — nCIEXYZ values 
Colorimetric 
component 
White 
Black 
X 
0,706 7 
0,009 7 
Y 
0,734 6 
0,010 1 
Z 
0,570 3 
0,008 0 
 
b) 
These measurements do not need to be corrected for flare. The white and black values are unchanged. 
c) 
These values are already relative to the actual adopted white, so they do not need to be scaled. The white 
and black values are unchanged.

d) 
This illumination source is D50, so no chromatic adaptation is needed. The white and black values are 
unchanged. 
e) 
Record the white value in the media white point tag. 
f) 
The nCIEXYZ values are mapped to PCSXYZ values by multiplying them by the ratio of the tristimulus 
values of the PCS adopted white to the actual media white point under the D50 illumination source using 
Equation (D.3). The results are given in Table D.3. 
Table D.3 — nCIEXYZ to PCS multipliers 
Colorimetric 
component 
Ratio 
White 
Black 
X 
0,964 2 / 0,706 7 
0,964 2 
0,013 4 
Y 
1 / 0,734 6 
1,000 0 
0,013 8 
Z 
0,824 9 / 0,570 3 
0,824 9 
0,011 6 
 
g) 
Convert PCSXYZ values to PCSLAB values, which results in the white and black point values given in 
Table D.4. 
Table D.4 — PCSXYZ to PCSLAB conversion 
Colorimetric 
component 
White 
Black 
L* 
100,0 
11,8 
a* 
0,0 
0,28 
b* 
0,0 
0,3 
 
h) 
Convert PCSXYZ and PCSLAB values to PCS encodings where the encoded values for white and black 
are given in Table D.5. 
Table D.5 — PCSXYZ and PCSLAB to PCS conversion 
16-bit 
White 
Black 
16-bit 
White 
Black 
8-bit 
White 
Black 
X 
31 595 

L* 
65 535 
7 733 
L* 

Y 
32 768 

a* 
32 896 
32 968 
a* 

Z 
27 030 

b* 
32 896 
32 819 
b* 

NOTE 
The 8-bit L*a*b* encoding of black is imprecise because of the limited precision afforded by 8-bit data. 
D.7 Discussion of the perceptual rendering intent 
D.7.1 Colorimetry and appearance 
One possible definition for the PCS is that it specifies the colorimetry of an image reproduction. Colorimetry, as 
established by the CIE, is a system of measurement and quantification of visual colour stimuli. As such, it is 
independent of any particular device, medium, or process. This makes it a suitable candidate for a common 
interface. With this choice, the output reproduction of an image would present the same colour (if not spectral) 
stimuli to an observer as the input, even if it employs a different process of colour reproduction. This seems to

guarantee the same colours on all media, which would make it the right definition for the PCS for the purposes 
of colour management. 
Unfortunately, this simple definition is inadequate for appearance matching. The appearance of a colour 
depends not only on the colour stimulus presented to the retina, but also on the state of visual adaptation of the 
observer. In certain cases, different media require different visual colour stimuli because they will be viewed in 
different environments. For example, differences in surround condition or illumination source chromaticity will 
cause the observer to experience different visual adaptation effects. In order to preserve the same colour 
appearance in these environments, the colorimetry is required to be corrected to compensate for the adaptation 
of the human visual system and for physical differences in the viewing environments. By extension, these effects 
occur in images where the immediate surround of any colour in an image consists of other colours in the image. 
If the relationship between any of the colours in the image is changed, for example because of gamut limitations, 
the colour stimuli required to reproduce the image might change, even though the viewing environment for the 
whole image does not change. Colour appearance is still an active research topic. Although colour appearance 
models for single stimuli work fairly well for limited applications like chromatic adaptation, the science in support 
of generalized image appearance modelling is less well developed as we do not fully understand how human 
visual system adaptation works. 
There are also aesthetic reasons why it might be necessary or desirable to alter the colorimetry for specific 
media. For instance, hard-copy media, even those intended for the same viewing environment, differ 
considerably in their dynamic range and colour gamut. A well-crafted rendering of an image on a specific 
medium will take advantage of the capabilities of that medium without creating objectionable artefacts imposed 
by its limitations. For instance, it is usually preferred that the tone reproduction of the image attempts to provide 
sufficient contrast in the midtones without producing blocked-up shadows or washed-out highlights. The detailed 
shape of the tone curve will depend on the brightest and darkest tones (the maximum and minimum 
reflectances) attainable in the medium. Clearly, there is considerable art involved in shaping the tone 
reproduction and colour reproduction characteristics for different media and much of this art is based on 
subjective, aesthetic judgments. As a result, the substrate and the colorants used in a medium will be exploited 
to impart a particular personality to the reproduction that is characteristic of the medium. In reproducing an 
image on various types of media, it might be desirable to adjust the colorimetry to accommodate the differing 
characteristics of those media. In any case, it is necessary to accommodate the gamut differences. Such 
considerations go beyond the simplistic matching of colour stimuli or even of colour appearance. 
These adjustments need to be incorporated in the colour transforms of ICC profiles. Since the PCS is the 
common interface of these profiles, it has to be defined in a way that facilitates these adjustments. Thus, 
although the definition of the PCS might be based on the principles of colorimetry, it is also required to take into 
account various issues that lie outside the realm of colorimetry and that involve adaptive corrections, pragmatic 
considerations, and aesthetic judgments. 
D.7.2 Purpose and intent of the PCS 
These considerations led to the fundamental statement that the PCS colorimetry produced using the perceptual 
rendering intent represents the desired appearance on the perceptual intent reference medium. The term 
“desired” implies that the PCS is oriented towards colours to be produced on an output medium. Obviously, 
“desired” is open to various interpretations, but in order to enable the decoupling of input and output transforms, 
it is interpreted in a way that, to the extent possible, transcends the capabilities and limitations of the specific 
colour-reproduction processes, devices, and media for which profiles are provided. 
For instance, it is recommended that the perceptual intent transform in an Input profile for a slide scanner yields 
“desired” colours on the perceptual intent reference medium, as represented in the PCS. The use of a standard 
reference medium decouples the PCS colours from the actual device colours, allowing the Input profile to be 
used in conjunction with any Output profile. These desired colours will be based on the colours of the input slide 
but are not necessarily identical to those colours or limited to the gamut of the slide medium. They are the 
colours that would be desired on output if the characteristics of the potential output medium match those of the 
perceptual intent reference medium. 
Similarly, the perceptual intent transform in an Output profile for a colour printer needs to reproduce “desired” 
colours considering the capabilities and limitations of the output medium and device. This reproduction might 
involve some adjustment of the reference medium colours to re-render them for the actual output medium. This 
permits the use of the Output profile in conjunction with a variety of different Input profiles.

With this perceptual intent reference medium definition, it is the responsibility of the profile perceptual intent 
transforms to handle any required modifications to the colorimetry of an actual reproduction. Input profiles are 
responsible for modifying the colorimetry of the input media to account for adaptation, flare, and differences 
between the actual input and reference medium characteristics. They also need to provide the artistic intent 
implicit in the word “desired”, which allows latitude for various preferences. Different colour rendering and re-
rendering styles can produce somewhat different results, although it  is recommended that the fundamental 
artistic intent conveyed by the source profile, as interpreted on the perceptual reference medium, is considered 
when producing the actual reproductions. 
In the same manner, Output profile perceptual intent transforms are responsible for modifying the colorimetry 
to account for the differences in the observer's state of adaptation as well as any substantial differences in 
viewing flare from the perceptual reference medium. This is needed in order to preserve colour appearance. 
Output profile perceptual transforms also need to incorporate adjustments to the dynamic range and colour 
gamut of the image in order to re-optimize the reference medium colorimetry for the actual medium. 
D.7.3 Reference medium and reference viewing environment 
The perceptual intent reference medium is a hypothetical medium on which the colours are being rendered (see 
D.2.2). It has a large gamut and dynamic range which approximate the limits of current reflection-print 
technology. It is described using “real world” specifications so that even though the medium is not real, it can 
be treated as if it were real and “proofed” to verify that the perceptual transforms are producing the desired 
appearance on that medium. 
It is also necessary to define a “reference viewing environment” which is the environment in which the reference 
medium is being viewed (see D.2.2). This environment is used to determine the observer's adaptation state and 
establishes the connection between colour stimulus and colour appearance. 
For the perceptual intent, the colorimetry represented in the PCS is that of the image as optimally colour 
rendered to the perceptual intent reference medium and viewing conditions. The concept of a reference medium 
viewed in the reference viewing environment helps the profile designer to understand how to produce “desired 
appearance” in the PCS. At the same time, it preserves the goal of decoupling the characteristics of actual 
media through a virtual intermediate reproduction description. Where the real viewing environment differs from 
that of the reference environment, such that the illumination source used to view the actual image has a 
chromaticity different from that of D50, chromatic adaptation can be an important component in the set of 
adaptation transforms that are applied to obtain conformance with the reference viewing environment. However, 
the colour rendering used to produce the reference medium image colorimetry will also consider other factors, 
such as dynamic range and gamut mapping, adaptation for other differences between the reference and actual 
viewing conditions, and preferential colour adjustments. For this reason, it might not make sense to invert the 
chromatic adaptation as specified in the chromaticAdaptationTag for the perceptual intent, because the result 
will be the reference medium colorimetry transformed to be relative to the actual illumination source, which might 
not produce the colorimetry of the actual image. There is no guarantee that the colorimetry produced by the 
inverse of the chromaticAdaptationTag will be optimal for the reference medium under the actual illumination 
source, since the colour rendering to the reference medium could include optimizations based on the D50 
reference adopted white. 
D.7.4 Aesthetic considerations and the media white point 
As discussed in D.5, for the perceptual intent the white point of the actual medium can be mapped to the white 
point of the reference medium. On the other hand, based on aesthetic considerations, the white point of the 
actual medium can be mapped to a colour other than the white point of the reference medium. 
In either case, the white point of the reference medium will correspond, after scaling, to the PCS white point 
[see D.2.2 and D.6.2 f)]. This is another means by which unique value can be added to profiles while maintaining 
data interoperability.

D.7.5 Brightness adaptation and tone-scale correction 
One of the most fundamental corrections that needs to be applied to the measured colorimetry has to do with 
issues of tone reproduction and overall brightness level. These issues involve adaptive effects, as well as 
aesthetic and pragmatic considerations. 
When viewing a reflection print under normal viewing conditions (i.e. where the print and the area surrounding 
the print are similarly illuminated), the observer becomes adapted to things perceived as white in the 
environment. A reflection print is perceived as an object in this environment. Now, the brightest areas in the 
image are those in which the paper (or other substrate) is blank (no colorant). Since the reflectance of any actual 
paper is limited (typically 85 % to 90 %), the medium viewed in this environment cannot realistically create the 
appearance of specular highlights or other very bright objects that might have existed in the original scene, 
which can be several times brighter than 100 % diffuse white, let alone the paper substrate. Thus, the highlights 
are required to be considerably compressed in the reproduction. 
On the other hand, slides or movies projected in a darkened room do not suffer from the same limitation. In the 
absence of dominant external references, the observer's state of adaptation is controlled by the bright image on 
the screen. Thus, these media are designed to reproduce diffuse white at a lower luminance than the maximum 
attainable, which leaves some headroom for the reproduction of specular highlights and other very bright tones. 
To the adapted observer, these tones actually have the appearance of being brighter than 100 % diffuse white; 
they sparkle and shine with a more realistic intensity than is possible for a print viewed under normal conditions. 
Thus, their representation in the PCS would require an apparent luminance greater than that of the white 
reference (Y  1, or L*  100). The same illusion is possible with back-lit transparencies and video, as long as 
the viewing environment is sufficiently dim that the observer is adapted primarily to the image, rather than the 
surround. 
Of course, there are limits to the apparent brightness that can be simulated by these media, but they are far 
higher than those of reflection prints in a normal surround; perhaps 200 %, as compared with 90 %, relative to 
diffuse white. The practical consequence of this difference is that the tonal compression of highlights is much 
less severe in the case of movies, slides, and video, than in the case of typical prints on paper. 
All real media have a limit at the dark end of the tone scale, so that tonal compression is required in the shadows 
as well. Furthermore, the level of flare in the intended viewing environment has a strong effect on the apparent 
tone scale, particularly in the darker tones and shadows; media designed for viewing conditions with different 
levels of flare tend to incorporate different amounts of flare compensation in their tone reproduction. 
PCS colorimetry also needs to be corrected to account for the change in colour appearance caused by 
differences in the absolute luminance level. For example, the 500 lx illuminance of the reference viewing 
environment is specified to be typical of actual home and office viewing environments. Corrections might be 
needed to correct for the darker, less colourful appearance of reproductions when they are viewed at lower 
levels of illumination, or the lighter, more colourful appearance when they are viewed at higher levels of 
illumination. 
In photographic systems, the tone-reproduction characteristics are implemented in the construction of the 
sensitized layers and the chemistry of the emulsions and developers, or in the case of digital photography, in 
the image processing. In video, they are implemented in the electronics of the camera and receiver. Thus, a 
colour management system usually deals with an image originating from a medium or device that has already 
imposed its own tone characteristic on the luminances captured from a scene, so that the highlights and 
shadows are already compressed. However, it is often necessary to reproduce the image on a different medium, 
for which the original compression might be less than ideal. In such cases, for best results, it is recommended 
that the tone scale of the image is adjusted for the output medium. 
D.7.6 The reference medium and tonal compression 
The PCS and the perceptual intent reference medium provide a convenient interface for the tone-scale 
adjustments just discussed. Input transforms apply adjustments to map the tone scale of the original medium 
onto that of the reference medium; output transforms incorporate adjustments to map the tone scale of the 
reference medium onto that of the reproduction medium. 
These adjustments can take on many different forms, depending on the aesthetic effect to be achieved. In some 
cases, the appearance of the original might be accurately preserved; in others, it can be preferable to make

deliberate alterations in the appearance, in order to optimize the rendering for the output medium. This range 
of possibilities is implicit in the phrase “desired colour appearance” in the definition of the perceptual intent. 
Reproductions on media with a dynamic range different from that of the reference medium are often handled by 
tone-shaping techniques which compress or expand the tone scale to the range of the actual output medium. 
Furthermore, different perceptual transforms can incorporate different adjustments. Some perceptual 
transforms, for example, can be designed to preserve the tone scale of the reference medium, clipping abruptly 
at the minimum reflectance if necessary, while other perceptual transforms might apply a more subtle reshaping 
of the highlight and shadow tones. 
Input from media with a dynamic range different from the reference medium also can have tone-shaping 
techniques applied, along with luminance scaling to maintain brightness balance. It is recommended that these 
adjustments are invertible (in the sense that they match the precision of the data and the computation) for high-
quality output to the same devices. For instance, images with an extended highlight range (such as those from 
scanned photographic transparencies) need to be remapped for the reference medium, so that the highlights 
will be compressed in a way that allows them to be re-expanded in the case of reproduction on another extended 
highlight range medium. 
The details of these techniques might vary with the intended market, and aesthetic choices made by the profile 
builder. If the intent is to preserve the appearance of the original, adjustments to the tone scale can be limited 
to those compensating for differences between the actual viewing conditions and those of the reference 
environment. These include the effects of brightness adaptation, surround adaptation, and viewing flare. In other 
cases, there is plenty of latitude for profile vendors to differentiate their products with respect to aesthetic choices, 
while still basing their profile transforms on the common definition of the PCS. Thus, proprietary art can be 
fostered and encouraged in a context of interoperability. 
D.7.7 Monitor display 
Some special considerations apply to monitor profiles. Since a monitor is a self-luminous display, the 
interpretation of tone is somewhat ambiguous: 
Is full-drive monitor white to be regarded as 100% diffuse white? 
In terms of colour appearance, the answer to that question depends on the state of the observer's adaptation, 
which is influenced by the viewing environment. For example, in a brightly-lit office environment, the observer 
might adapt to the ambient illumination. In a dim environment, the observer might adapt to the monitor screen 
itself. In general, it is very difficult to predict the observer's actual state of adaptation. 
Furthermore, the monitor profile transforms that are common on many systems are based on oversimplified 
mathematical models. Often they take the form of a linear transformation from XYZ to RGB (a 3  3 matrix) 
followed by a simple power law in each channel for gamma correction. Such transforms often fail to model the 
behaviour of the monitor accurately in the shadows, since they ignore veiling glare and the biases that commonly 
occur in the display and support electronics. These biases are variable from unit to unit and are also dependent 
on the user-selectable settings of contrast and brightness. 
However, for desktop applications, the document editor or graphic artist typically has an expectation that monitor 
white will be associated with the blank paper (or other substrate) of the output medium, regardless of his or her 
actual state of adaptation. Thus, for practical reasons, it is typically best for monitor profiles to be constructed 
with the adopted white at full-drive monitor white (R  G  B  255 on a typical 24-bit display). Simple monitor 
profiles generally satisfy typical user expectations if monitor white is mapped to the XYZ values of the PCS 
white point and the profile is constructed based on the actual monitor settings.

Annex E 
(informative) 
 
Chromatic adaptation tag 
E.1 General 
This annex describes the derivation and use of the Chromatic Adaptation Tag in more detail. The first part 
recommends a chromatic adaptation transform (CAT) for general use. The second part provides a mathematical 
description of this recommended CAT. The last part provides basic guidelines and instructions for possible use 
of the Chromatic Adaptation Tag.  
The chromatic adaptation tag is required in order to allow measurement values relative to adopted white 
chromaticities different from the PCS adopted white to be calculated from the profile data. Such values are not 
needed in the normal application of ICC colour management (see 6.3.1). Also, the chromatic adaptation tag 
might not apply to the perceptual intent (see D.7.3). 
Actual adopted white relative measurement values might be useful for comparison, and to allow users (or 
software) to deal with chromatic adaptation directly (for example, to ensure the same CAT method is used in 
going from source to output). There are several possibilities when using the chromatic adaptation tag for this 
purpose. 
It is important to note that chromatic adaptation transforms are derived from experimental data on corresponding 
colours, where observers have categorized the similarity of stimuli viewed under different adapting conditions. 
Although similar to the adjustment required to match the colorimetry that would have been produced if the 
measured spectral reflectances had been converted directly to the PCS using the D50 illuminant, the values will 
not be identical. The latter process is known as material equivalence or material adjustment [22], and can apply 
to differences in colorimetric observer or measurement geometry as well as differences in illuminant. 
The chromaticAdaptationTag might not apply to the perceptual intent (see D.7.3). 
E.2 Calculating the chromatic adaptation matrix 
The ICC profile format specification allows the use of different linear (matrix-based) CATs. This flexibility allows 
profile creators to select the most appropriate CAT for their applications. Criteria for selection include visual 
performance, the gamut of the image as transformed to the PCS, and other considerations. However, the use 
of different CATs will produce different results, which could be undesirable. Therefore, it is recommended that 
the linear Bradford CAT be used when there is no reason to use a different CAT. The linear Bradford CAT has 
been widely implemented in the digital imaging industry, with demonstrated excellent visual performance. If a 
profile creator decides to use a CAT other than linear Bradford, it is recommended that they do so only to 
address specific known issues, recognizing that the resulting profile will most likely produce different results 
than profiles from other sources.  
A chromatic adaptation matrix for a linear CAT is a combination of three separate conversions: 
a) 
conversion of source nCIEXYZ values to cone response values; 
b) 
adjustment of the cone response values for an observer’s chromatic adaptation; 
c) 
conversion of the adjusted cone response values back to nCIEXYZ values. 
Equations (E.1) and (E.2) show how these conversions are used to produce the matrix.

E.3 Linearized Bradford transformation 
When full adaptation is assumed and a negligible non-linearity in the blue channel is omitted, the Bradford 
transformation becomes a variant of a cone-space transform. The cone response values can be found through 
the matrix equation given in Equation (E.1). 
BFD
0,895 1
0,266 4
0,1614
0,750 2
1,713 5
0,036 7
0,038 9
0,068 5
1,029 6
X
X
Y
M
Y
Z
Z































 
(E.1) 
The calculation of corresponding (visually equivalent) nCIEXYZ values between two white points is achieved by 
applying a chromatic adaptation matrix which can be derived as follows: 
PCS
SRC

PCS
adapt
BFD
BFD
SRC
PCS
SRC

M
M
M














































 
(E.2) 
where 
SRC
NAW
SRC
BFD
NAW
NAW
SRC
X
M
Y
Z




















 
(E.3) 
PCS
W
PCS
BFD
W
W
PCS
X
M
Y
Z




















 
(E.4) 
XW, YW, ZW are the nCIEXYZ values of the PCS adopted white and XNAW, YNAW, ZNAW are the nCIEXYZ values 
of the actual adopted white. 
E.3.1 Performance of the linearized Bradford transform 
The linearized Bradford transform has been evaluated in several papers and it has been found that: 
 
It produces almost identical values to the original Bradford transform, with barely significant differences in 
the CIEXYZ_Z values [23] 
 
Its prediction of corresponding colour data sets is equivalent to other widely-used chromatic adaptation 
transforms [23] 
 
Its performance in predicting material adjustment colorimetry is similar to other widely-used chromatic 
adaptation transforms and only slightly worse than a material adjustment transform using Waypoint [24]. 
E.4 Uses of the chromatic adaptation matrix 
The chromatic adaptation matrix is not normally processed by the CMM when connecting a data encoding to 
the PCS. Its purpose is to provide information on how the data colour encoding was converted into the D50 
PCS; this can be used for example to determine the media white point under the original observing conditions, 
or to provide a mechanism to undo the transform in order to substitute a different adaptation transform that is 
preferred by the user.

E.4.1 Adjustments using the chromatic adaptation tag 
The user might look at the set of profiles to determine what adjustments can be made. There are several 
possibilities as follows. 
 No profile has the chromaticAdaptationTag. No action can be taken. 
 All profiles have the chromaticAdaptationTag. If the same method is used, no action needs to be taken. If 
different methods are used, the user might choose to undo them first before using a consistent method of 
their choice. 
 Only one profile has the chromaticAdaptationTag. Processing is implementation dependent. 
Here is a step by step example of how to do the adjustments if the colour transformation is created from two 
RGB Display profiles containing the chromaticAdaptationTag. 
a) 
Step 1: Determine if the two methods are the same. If the two matrices are identical, the chromatic 
adaptation methods are the same. If the matrices are different, the methods could still be the same while 
the actual viewing illuminants are different. One easy way to test this is: if M1 and M2 represent the 
chromatic adaptation matrices from profile 1 and 2 respectively, it can be proven that chromatic adaptation 
algorithms are the same if the following matrix equation holds true: 
M1  M2  M2  M1 
NOTE 
This conclusion is only correct so long as the diagonal coefficients of the matrices are all different, as is 
normally the case). Stop here if two algorithms are the same. 
b) 
Step 2: Determine the actual adopted white for profile 1. This can be achieved by applying the inverse 
chromatic adaptation matrix to the nCIEXYZ values of the PCS adopted white. 
c) 
Step 3: Invert the red, green, and blue values stored in the colorant tags to the actual values. This is 
accomplished by applying the inverse of the chromatic adaptation matrix for each colorant. 
d) 
Step 4: Calculate the new chromatic adaptation matrix. Although you can use your favourite cone response 
matrix it is recommended that you use the Bradford Transform defined in E.3. 
e) 
Step 5: Generate new PCS adopted white relative colorant values for red, green, and blue by applying the 
matrix calculated in step 4 to colorant values in the device illuminant derived in step 3. 
f) 
Step 6: Repeat steps 2 to 5 for profile 2. 
For profiles with LUT tags, the adjustments can be made after the values are converted into the PCS by adding 
an extra processing step of undoing and redoing the chromatic adaptation. 
E.4.2 D65 to D50 chromatic adaptation transform 
Conversion to the D50 PCS from D65 colorimetry is a common requirement, and to reduce ambiguity ICC has 
published recommended values for this instance of the chromaticAdaptationTag [25] 
E.4.3 Adjustments using a material adjustment transform 
In situations where it is important to preserve colorimetry that is based on a different illuminant from the ICC 
PCS, a material adjustment transform might give better results than the linearized Bradford transform. An 
example is described in ICC White Paper 55 [26], and this method has been found to give good results where 
the illuminant in the destination observing condition is different from that of the source observing condition [27].

Annex F 
(normative) 
 
Profile computational models 
F.1 Inversion of one dimensional curves 
A one-dimensional non-constant curve y  f(x), defined in its domain [x0,xn], is invertible if the curve is 
monotonically increasing or monotonically decreasing over the entire domain. The inverse is obtained by 
interchanging the coordinate values (x, y). However, two special cases have to be discussed explicitly: 
a) 
If in a subdomain the original curve is flat and the end point of the subdomain is different from 1, i.e. [x1, x2] 
is mapped to y1 and x2  xn, the corresponding inverse value for y1 is given by the highest x value with 
which y1 can be obtained. If, however, in a subdomain the original curve is flat and the end point of the 
subdomain is xn, i.e. [x1, xn] is mapped to y1, the corresponding inverse value for y1 is given by the lowest 
x value with which y1 can be obtained. 
b) 
If for the one-dimensional curve there is no x value that maps to a y value in the domain of the inverse 
function, the closest y value in the range of the original curve is looked for and the corresponding x value is 
considered to be the inverse for the given y value. 
F.2 grayTRCTag 
The mathematical model represented by the data in a grayTRCTag is: 
connection  grayTRC[device] 
(F.1) 
This represents a simple tone reproduction curve adequate for most monochrome input devices. The connection 
values in this equation represent the achromatic channel of the PCS in the range of 0 to 1,0 where 0 represents 
black and 1,0 represents white. Multiplying the normalized TRC value between 0 and 1,0 by the PCSXYZ or 
PCSLAB values of the PCS white point derives the PCSXYZ or PCSLAB value. If the inverse of this is desired, 
then Equation (F.2) is used: 
device  grayTRC1 [connection] 
(F.2) 
where grayTRC1 indicates the inverse function of the grayTRC function. 
If the grayTRC function is not invertible the behaviour of the grayTRC1 function is undefined. If the one-
dimensional curve is constant, the curve cannot be inverted. 
NOTE 1 
The grayTRCTag is usually derived from the luminance channel of the PCS (either PCSXYZ Y or PCSLAB L*). 
F.3 Three-component matrix-based profiles 
This model describes transformation from device colour space to PCS. The transformation is based on three 
non-interdependent per-channel tone reproduction curves to convert between non-linear and linear RGB values 
and a 3  3 matrix to convert between linear RGB values and relative XYZ values. The mathematical model 
represented by this data is: 
r
r
linear
redTRC device




 
(F.3)

g
g
linear
greenTRC device




 
(F.4) 
b
b
linear
blueTRC device




 
(F.5) 
൥
ܿ݋݊݊݁ܿݐ݅݋݊௑
ܿ݋݊݊݁ܿݐ݅݋݊௒
ܿ݋݊݊݁ܿݐ݅݋݊௓
൩ൌ቎
ݎ݁݀ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௑
݃ݎ݁݁݊ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௑
ܾ݈ݑ݁ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௑
ݎ݁݀ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௒
݃ݎ݁݁݊ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௒
ܾ݈ݑ݁ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௒
ݎ݁݀ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௓
݃ݎ݁݁݊ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௓
ܾ݈ݑ݁ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௓
቏቎
݈݅݊݁ܽݎ௥
݈݅݊݁ܽݎ௚
݈݅݊݁ܽݎ௕
቏    
 
   (F.6) 
This represents a simple linearization followed by a linear mixing model. The three tone reproduction curves 
linearize the raw values with respect to the luminance (Y) dimension of the PCSXYZ encoding of the PCS. The 
3  3 matrix converts these linearized values into XYZ values which can then be encoded into PCSXYZ PCS 
values as specified in 6.3.4. The inverse model is given by the following equations: 
 
 
቎
݈݅݊݁ܽݎ௥
݈݅݊݁ܽݎ௚
݈݅݊݁ܽݎ௕
቏ൌ቎
ݎ݁݀ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௑
݃ݎ݁݁݊ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௑
ܾ݈ݑ݁ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௑
ݎ݁݀ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௒
݃ݎ݁݁݊ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௒
ܾ݈ݑ݁ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௒
ݎ݁݀ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௓
݃ݎ݁݁݊ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௓
ܾ݈ݑ݁ܯܽݐݎ݅ݔܥ݋݈ݑ݉݊௓
቏
ିଵ
൥
ܿ݋݊݊݁ܿݐ݅݋݊௑
ܿ݋݊݊݁ܿݐ݅݋݊௒
ܿ݋݊݊݁ܿݐ݅݋݊௓

   (F.7) 
for linearr  < 0,  
devicer = redTRC-1[0] 
(F.8) 
for 0 ≤ linearr  ≤ 1, 
devicer = redTRC-1[linearr] 
(F.9) 
for linearr  > 1,  
devicer = redTRC-1[1]  
(F.10) 
for linearg  < 0,  
deviceg = greenTRC-1[0] 
(F.11) 
for 0 ≤ linearg  ≤ 1, 
deviceg = greenTRC-1[linearg] 
(F.12) 
for linearg  > 1,  
deviceg = greenTRC-1[1]  
(F.13) 
for linearb  < 0,  
deviceb = blueTRC-1[0] 
(F.14) 
for 0 ≤ linearb  ≤ 1, 
deviceb = blueTRC-1[linearb] 
(F.15) 
for linearb  > 1,  
deviceb = blueTRC-1[1]  
(F.16) 
where redTRC1, greenTRC1, and blueTRC1 indicate the inverse functions of the redTRC greenTRC and 
blueTRC functions respectively. 
If the redTRC, greenTRC, or blueTRC function is not invertible the behaviour of the corresponding redTRC1, 
greenTRC1, and blueTRC1 function is undefined. If a one-dimensional curve is constant, the curve cannot be 
inverted. 
Only the PCSXYZ encoding can be used with matrix/TRC models. This profile can be used for any device which 
has a three-component colour space suitably related to XYZ by this model. An AToB0Tag is required to be 
included if the PCSLAB encoding is to be used. 
NOTE 
A three-component Matrix-based model can alternatively be represented in a lutAToBType tag with M curves, 
a matrix with zero offsets, and identity B curves. While the M curves are set to the corresponding TRC curves, matrix values 
from the three-component Matrix-based model need to be scaled by (32 768/65 535) before being stored in the lutAToBType 
matrix in order to produce equivalent PCS values. (32 768/65 535) represents the encoding factor for the PCS PCSXYZ 
encoding.

Annex G 
(informative) 
 
Tables of required tags and tag list 
Tables G.1 to G.13 summarize the required tags for each profile type and provide a complete listing of all 
currently registered tags. 
Table G.1 — N-component LUT-based Input profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
AToB0Tag 
Device to PCS: 8-bit or 16-bit data 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
Table G.2 — Three-component matrix-based Input profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
redMatrixColumnTag 
The first column in the matrix used in matrix/TRC transforms. (This 
column is combined with the linear red channel during the matrix 
multiplication) 
greenMatrixColumnTag 
The second column in the matrix used in matrix/TRC transforms. 
(This column is combined with the linear green channel during the 
matrix multiplication.) 
blueMatrixColumnTag 
The third column in the matrix used in matrix/TRC transforms. (This 
column is combined with the linear blue channel during the matrix 
multiplication.) 
redTRCTag 
Red channel tone reproduction curve 
greenTRCTag 
Green channel tone reproduction curve 
blueTRCTag 
Blue channel tone reproduction curve 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
NOTE 
Only the PCSXYZ encoding can be used with matrix/TRC models.

Table G.3 — Monochrome Input profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
grayTRCTag 
Grey tone reproduction curve (TRC) 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
Table G.4 — N-component LUT-based Display profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
AToB0Tag 
Device to PCS: 8-bit or 16-bit data: intent of 0 
BToA0Tag 
PCS to Device space: 8-bit or 16-bit data: intent of 0 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
Table G.5 — Three-component matrix-based Display profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
redMatrixColumnTag 
The first column in the matrix used in matrix/TRC transforms. (This 
column is combined with the linear red channel during the matrix 
multiplication.) 
greenMatrixColumnTag 
The second column in the matrix used in matrix/TRC transforms. 
(This column is combined with the linear green channel during the 
matrix multiplication.) 
blueMatrixColumnTag 
The third column in the matrix used in matrix/TRC transforms. (This 
column is combined with the linear blue channel during the matrix 
multiplication.) 
redTRCTag 
Red channel tone reproduction curve 
greenTRCTag 
Green channel tone reproduction curve 
blueTRCTag 
Blue channel tone reproduction curve 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white.

Table G.6 — Monochrome Display profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
grayTRCTag 
Grey tone reproduction curve 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
Table G.7 — N-component LUT-based Output profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
AToB0Tag 
Device to PCS: 8-bit or 16-bit data: intent of 0 
BToA0Tag 
PCS to Device space: 8-bit or 16-bit data: intent of 0 
gamutTag 
Out of Gamut: 8-bit or 16-bit data 
AToB1Tag 
Device to PCS: 8-bit or 16-bit data: intent of 1 
BToA1Tag 
PCS to Device space: 8-bit or 16-bit data: intent of 1 
AToB2Tag 
Device to PCS: 8-bit or 16-bit data: intent of 2 
BToA2Tag 
PCS to Device space: 8-bit or 16-bit data: intent of 2 
mediaWhitePointTag 
nCIEXYZ of media white point 
colorantTableTag 
Colorants used in the profile, required only if the data colour space 
field is xCLR (e.g. 3CLR) 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
Table G.8 — Monochrome Output profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
grayTRCTag 
Grey tone reproduction curve 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white.

Table G.9 — DeviceLink profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
AToB0Tag 
Device1 to device2 transformation structure; 8-bit or 16-bit data 
profileSequenceDescTag 
An array of descriptions of the profile sequence 
colorantTableTag 
Input colorants used in the profile, required only if the data colour 
space field is xCLR (e.g. 3CLR) 
colorantTableOutTag 
Output colorants used in the profile, required only if the PCS Field is 
xCLR (e.g. 3CLR) 
copyrightTag 
Profile copyright information 
 
Table G.10 — ColorSpace profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
AToB0Tag 
Colour Encoding to PCS transformation structure; 8-bit or 16-bit data 
BToA0Tag 
PCS to Colour Encoding transformation structure; 8-bit or 16-bit data 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to the 
nCIEXYZ colour relative to the PCS adopted white. Required only if the 
chromaticity of the actual adopted white is different from that of the 
PCS adopted white. 
 
Table G.11 — Abstract profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
AToB0Tag 
PCS to PCS transformation structure; 8-bit or 16-bit data 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white.

Table G.12 — NamedColor profile required tags 
Tag name 
General description 
profileDescriptionTag 
Structure containing invariant and localizable versions of the profile 
name for display 
namedColor2Tag 
PCS and optional device representation for named colours 
mediaWhitePointTag 
nCIEXYZ of media white point 
copyrightTag 
Profile copyright information 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required 
only if the chromaticity of the actual adopted white is different from 
that of the PCS adopted white. 
 
Table G.13 — Public tags defined in this ICC specification 
Tag name 
General description 
AToB0Tag 
Multi-dimensional transformation structure 
AToB1Tag 
Multi-dimensional transformation structure 
AToB2Tag 
Multi-dimensional transformation structure 
blueMatrixColumnTag 
The third column in the matrix used in matrix/TRC transforms. 
(This column is combined with the linear blue channel during 
the matrix multiplication). 
blueTRCTag 
Blue channel tone reproduction curve 
BToA0Tag 
Multi-dimensional transformation structure 
BToA1Tag 
Multi-dimensional transformation structure 
BToA2Tag 
Multi-dimensional transformation structure 
BToD0Tag 
Multi-dimensional transformation structure 
BToD1Tag 
Multi-dimensional transformation structure 
BToD2Tag 
Multi-dimensional transformation structure 
BToD3Tag 
Multi-dimensional transformation structure 
calibrationDateTimeTag 
Profile calibration date and time 
charTargetTag 
Characterization target such as IT8/7.2 
chromaticAdaptationTag 
Converts an nCIEXYZ colour relative to the actual adopted 
white to the nCIEXYZ colour relative to the PCS adopted white.
Required only if the chromaticity of the actual adopted white is 
different from that of the PCS adopted white. 
chromaticityTag 
Set of phosphor/colorant chromaticity 
colorantOrderTag 
Identifies the laydown order of colorants 
colorantTableTag 
Identifies the colorants used in the profile. Required for 
N-component based Output profiles and DeviceLink profiles 
only if the data colour space field is xCLR (e.g. 3CLR) 
colorantTableOutTag 
Identifies the output colorants used in the profile, required only 
if the PCS Field is xCLR (e.g. 3CLR) 
colorimetricIntentImageStateTag 
Indicates the image state of PCS colorimetry produced using 
the colorimetric intent transforms 
copyrightTag 
Profile copyright information

Table G.13 (continued) 
Tag name 
General description 
deviceMfgDescTag 
Displayable description of device manufacturer 
deviceModelDescTag 
Displayable description of device model 
DToB0Tag 
Multi-dimensional transformation structure 
DToB1Tag 
Multi-dimensional transformation structure 
DToB2Tag 
Multi-dimensional transformation structure 
DToB3Tag 
Multi-dimensional transformation structure 
gamutTag 
Out of gamut: 8-bit or 16-bit data 
grayTRCTag 
Grey tone reproduction curve 
greenMatrixColumnTag 
The second column in the matrix used in matrix/TRC 
transforms (This column is combined with the linear green 
channel during the matrix multiplication). 
greenTRCTag 
Green channel tone reproduction curve 
luminanceTag 
Absolute luminance for emissive device 
measurementTag 
Alternative measurement specification information 
mediaWhitePointTag 
nCIEXYZ of media white point 
namedColor2Tag 
PCS and optional device representation for named colours 
outputResponseTag 
Description of the desired device response 
perceptualRenderingIntentGamutTag 
When present, the specified gamut is defined to be the 
reference medium gamut for the PCS side of both the A2B0 
and B2A0 tags 
preview0Tag 
Preview transformation: 8-bit or 16-bit data 
preview1Tag 
Preview transformation: 8-bit or 16-bit data 
preview2Tag 
Preview transformation: 8-bit or 16-bit data 
profileDescriptionTag 
Structure containing invariant and localizable versions of the 
profile name for displays 
profileSequenceDescTag 
An array of descriptions of the profile sequence 
redMatrixColumnTag 
The first column in the matrix used in matrix/TRC transforms. 
(This column is combined with the linear red channel during 
the matrix multiplication). 
redTRCTag 
Red channel tone reproduction curve 
saturationRenderingIntentGamutTag 
When present, the specified gamut is defined to be the 
reference medium gamut for the PCS side of both the A2B2 
and B2A2 tags 
technologyTag 
Device technology information such as LCD, CRT, Dye 
Sublimation, etc. 
viewingCondDescTag 
Viewing condition description 
viewingConditionsTag 
Viewing condition parameters

Annex H 
(informative) 
 
Relationship to ICC.2 
This document describes a profile structure and colour management architecture which uses a fixed PCS based 
on D50 colorimetry. For situations where such a PCS is not desirable, or where the profile format has insufficient 
flexibility, an extension to this document has been defined in ICC.2. 
ICC.2 enables profile creators to build profiles with a variety of different PCSs. These can be colorimetric (using 
colorimetry other than D50 or the CIE 1931 observer), spectral, bi-spectral (incorporating fluorescence 
information) or multiplex (encoding channels whose meaning is not restricted to colour). It also builds on the 
multiProcessElementsType defined in this document to provide for a wider range of transform options, including 
a programmable calculator element. 
ICC.2 is not intended as a replacement for ICC.1, but as an extension to ICC.1 for specific situations where its 
greater flexibility is needed. 
ICC.2 is backwards compatible with ICC.1, and therefore a CMM that supports ICC.2 would be expected to be 
able to parse and apply ICC.1 profiles. It is not generally expected that an ICC.1 CMM (i.e. a CMM supporting 
profiles created in conformance with this document) will be able to parse or apply ICC.2 profiles. However, in 
the event that an ICC.1 CMM has such a capability it is possible to embed an ICC.2 profile in an ICC.1 profile 
as described in ICC Technical Note 04-2018 [20].

Bibliography 
[1] 
ISO/IEC 8824 (all parts), Information technology — Abstract Syntax Notation One (ASN.1) 
[2] 
ISO/IEC 10918-1, Information technology — Digital compression and coding of continuous-tone still 
images: Requirements and guidelines 
[3] 
ISO 12640-3, Graphic technology — Prepress digital data exchange — Part 3: CIELAB Standard colour 
image data (CIELAB/SCID) 
[4] 
ISO/IEC 15444-2, Information technology — JPEG 2000 image coding system: Extensions — Part 2 
[5] 
ISO 22028-1:2004, Photography and graphic technology — Extended colour encodings for digital image 
storage, manipulation and interchange — Part 1: Architecture and requirements 
[6] 
IEC 61966-2-1, Multimedia systems and equipment — Colour measurement and management — 
Part 2-1: Colour management — Default RGB colour space — sRGB 
[7] 
IEC 61966-3, Multimedia systems and equipment — Colour measurement and management — Part 3: 
Equipment using cathode ray tubes 
[8] 
CIE 15-2004, Colorimetry, Third Edition 
[9] 
CIE 122-1996, The Relationship between Digital and Colorimetric Data for Computer-Controlled CRT 
Displays 
[10] 
ANSI CGATS TR 001:1995, Graphic Technology — Color Characterization Data for Type 1 Printing 
[11] 
PostScript Language Reference Manual, Third Edition, Adobe Systems Incorporated 
[12] 
TIFF 6.0 Specification, Adobe Systems Incorporated 
[13] 
FAIRCHILD, Mark D. Color Appearance Models, Addison-Wesley, Reading, Massachusetts, 1998 
[14] 
GIORGIANNI, E. J. and MADDEN, T. E. Digital Color Management, Addison-Wesley, Reading, 
Massachusetts, 1998 
[15] 
HUNT, R. W. G. The Reproduction of Colour, Fifth Edition, Fountain Press, 1995 
[16] 
Walker, D. The Effects of Illuminant Spectra on Desktop Color Reproduction, in Device Independent 
Color Imaging. R. Motta and H. Berberian, ed., Proc. SPIE, 1909, 1993, pp. 236-246Recommendation 
ITU-R BT.709-6, Parameter values for the HDTV standards for production and international programme 
exchange 
[17] 
Recommendation ITU-R BT.2020-2, Parameter values for ultra-high definition television systems for 
production and international programme exchange 
[18] 
Recommendation ITU-R BT.2100-2, Image parameter values for high dynamic range television for use 
in production and international programme exchange 
[19] 
Supplement 19 to ITU-T H-series Recommendations (10/2019) - Usage of video signal type code points 
[20] 
ICC Technical Note 04-2018 Embedding an ICC.2 (iccMAX) profile in an ICC.1 profile (2018). Available 
from https://www.color.org/technotes/Embedding_an_ICC.2_profile_in_an_ICC.1_profile.pdf 
[21] ICC 
Technical 
Note 
10-2021 
Embedding 
ICC 
profiles, 
2021. 
Available 
from 
https://www.color.org/technotes/ICC-Technote-ProfileEmbedding.pdf

[22] Derhak, M.W., L. Luo, and R.S. Berns, Wpt (waypoint) shift manifold difference metrics for evaluation of 
varying observing‐condition (observer+ illuminant) metamerism and color inconstancy. Color Research 
& Application, 2020. 45(6): p. 1005-1022. 
[23] Green, P. and T. Habib. Chromatic adaptation in colour management. Proceedings of International 
Workshop on Computational Color Imaging, 2019. Springer. 
[24] M. Derhak, P. Green and M. Conni, Color appearance processing using iccMAX, Proceedings of 
Electronic Imaging, Color Imaging XXIII: Displaying, Processing, Hardcopy, and Applications IS&T, 2018 
[25] ICC Technical Note 02-2003 Chadtag for conversion of D65 to D50 for use in profiles, 2003. Available 
from https://www.color.org/chadtag.xalter 
[26] ICC White Paper 55, Profiling using colorimetry for d65 and 10° observer, 2020. Available from 
https://www.color.org/whitepapers/ICC_White_Paper_55_Profiling_with_D65_+_10deg.pdf 
[27] Nussbaum, P., Green, P. and Kresović, M. Non-standard colorimetry in ICC colour management, 
Proceedings of Electronic Imaging, Color Imaging XXVII: Displaying, Processing, Hardcopy, and 
Applications, IS&T, 2022