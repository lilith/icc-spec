# 0.212 Annex D Profile connection space

Annex D 
(informative) 
 
Profile connection space 
D.1 General considerations 
The information necessary to adequately define the PCS is contained in Clause 6 of this 
. 
While complete, this information may be difficult to interpret without the additional explanation and background 
material, along with examples and suggestions, contained in this annex. 
ICC specification
The concept of a PCS is a vital element in the ICC architecture. It allows the profile transforms for input, 
display, and output devices to be decoupled from each other so that they can be combined as needed. A 
well-defined PCS provides the common interface for the individual device profiles as illustrated in Figure D.1. 
It is the virtual destination for source transforms and the virtual source for destination transforms. If the source 
and destination transforms are based on the same PCS definition, even though they are created 
independently, they can be paired arbitrarily at run time by the colour-management engine and will yield 
consistent and predictable results when applied to colour values. 
 
Figure D.1 — PCS illustration 
The key to effective use of the profile specification is an unambiguous definition of the PCS including the 
reference medium. However, there is no reference medium definition that will yield optimal results for all 
possible colour-management scenarios involving all possible input media, all possible output media, and all 
possible market preferences. Where trade-offs are necessary, the preference has been to serve the needs of 
applications in graphic arts and desktop publishing. For this reason the perceptual intent reference medium 
definition is biased toward scenarios that result in output to reflection-print media such as offset lithography, 
off-press proofing systems, computer-driven printers of various kinds, and photographic paper. However, even 
with this bias, the perceptual intent reference medium can be used to provide good results in other 
applications such as video production, slide production, and presentation graphics. Furthermore, the 
colorimetric rendering intents are constructed without bias, to be equally applicable to all applications of colour 
management.

An important point to be made is that the PCS is not necessarily intended for the storage of images. 
Interchange colour encodings have been, and will continue to be standardized elsewhere for this purpose, 
such as the ISO 22028 and IEC 61966. The design choices made for these encodings (colorimetric or not, 
image state, reference media, viewing conditions, etc.) might be different than those made for the PCS. 
D.2 Encoding of PCS measurements 
D.2.1 General 
The PCSs defined in this 
 are based on the CIE 1931 standard colorimetric observer. This 
experimentally derived standard observer has been proven over time to provide a good model for human 
visual system colour matching. If two colours have the same CIE colorimetry they will match if viewed together 
under the conditions for which the CIE colorimetry was defined. However, since imagery is typically produced 
for a wide variety of viewing environments and on media with a wide variety of colour gamuts, it is necessary 
to go beyond simple application of the CIE colour matching system. 
ICC specification
For all rendering intents, the PCS values are specified to be based on CIE colorimetry as defined in 
ISO 13655 for reflecting and transmitting media, and colorimetric measurement data chromatically adapted to 
D50 for scene capture and colour displays. It should be noted that ISO 13655 allows different backings for 
spectral measurement and colorimetric computation. Many users prefer to use a white backing for ICC 
applications. It should also be noted that the PCS values for the media-relative colorimetric rendering intent 
are scaled in XYZ relative to the media white point. These factors are accommodated by the encoding part of 
the PCS definition. 
All PCS to data encoding transforms in profiles should be able to predictably process all values in the PCS, 
regardless of whether the values are outside of the data encoding gamut. 
D.2.2 PCS for perceptual rendering 
The PCS for the perceptual rendering intent is defined as the CIE colorimetry which will produce the desired 
colour appearance if rendered on a reference imaging media and viewed in a reference viewing environment, 
as described in 7.3.3. The reference medium is defined as a hypothetical print on a substrate with a white 
having a neutral reflectance of 89 %, and a density range of 2,459 3. The viewing reference is a standard 
viewing booth conforming to ISO 3664 viewing condition P2, using the recommended 20 % surround 
reflectance. This is a graphics arts and photography print appraisal environment using D50 illumination at a 
level of 500 lx. 
For the perceptual intent, part of the PCS encoding normalizes the reference medium's white point to the PCS 
white point. This procedure corresponds to using media-relative colorimetry where the reference medium's 
white point is the media white point (media-relative colorimetric intent). Furthermore, the PCSXYZ values of 
the reference medium black point are used as the colour rendering target black point values. This provides a 
specific reference in the PCS for the black point and dynamic range of the target virtual reflection print. 
The choice of a reference medium with a realistic black point for the perceptual intent provides a well-defined 
aim when colour rendering and re-rendering are required. Inputs with a dynamic range greater than a 
reflection print (for example, slide film images, or the colorimetry of high-range scenes) can have their 
highlights and shadows smoothly compressed to the range of the print in such a way that these regions can 
be expanded again without undue loss of detail on output to wide-range media. Note that while this does not 
impose a limit on the precision of the PCS values, it does require that appropriate precision be maintained in 
both the image data and the calculations using that data. 
NOTE 
The PCS encoding defined here is different to that in version 2 of the ICC specification which defined the PCS 
as being the encoded colorimetry of an ideal reflection print on a spectrally non-selective substrate with 100 % reflectance. 
This ideal print had an infinite dynamic range, since black could have 0 % reflectance.

D.2.3 PCS for colorimetric renderings 
In transforms for the colorimetric intents, the range of valid (but not necessarily physically realizable) PCSXYZ 
values is unrelated to the reference medium white and black points. Instead they reflect instrument readings 
without any colour rendering or re-rendering, apart from the fact that they are defined relative to the actual 
media white as specified in the mediaWhitePointTag. The dynamic range of the PCS for colorimetric 
transforms is therefore infinite. 
It is important to note, as specified above, that the PCS values for the colorimetric rendering intents are based 
on illuminant D50, as specified in ISO 13655. Where measurement data are obtained that do not conform to 
illuminant D50 but have been produced using a different illumination source or adopted white, they are 
required to be chromatically adapted (see D.3 and D.4 for more detail). The adaptation transform employed is 
defined in the chromaticAdaptationTag. Furthermore, measurement data for colour displays is required to be 
chromatically adapted to D50 from the white of the display, to which it is assumed for this purpose that the 
viewer is adapted. 
D.3 Colour measurements 
In order to establish the relationship between the colorimetry encoded in the PCS and the measured 
colorimetry of an actual medium, intended for an actual viewing environment, it is useful to describe the 
measurement conditions more precisely. 
In general, the actual viewing illumination source may have a spectral power distribution different from D50. In 
such cases, the actual illumination source should be used in making the colour measurements, or, if there is 
no fluorescence, the actual illumination spectrum may be used to calculate tristimulus values from the 
measured spectral reflectances or transmittances. Also, if the chromaticity of the adopted white is different 
from that of D50, corrections for chromatic adaptation will be incorporated into the colorimetric transforms (see 
D.4 and D.6.1) by the profile builder. For example, an Alexandrite stone appears to be a purple colour when 
viewed under tungsten illumination. The same stone appears to be sea-green when viewed under daylight (i.e. 
D50). If an image of such a stone is captured under tungsten illumination, its PCS colorimetry (as produced by 
the Input profile) should correspond to a purple colour relative to the PCS adopted white. 
For media intended for the graphic arts, it is best that the colour measurements conform to ISO 13655. Here, 
the spectral power distribution of the measurement illumination source is specified to be that of D50. No 
corrections for chromatic adaptation are required in this case, since the chromaticity of the illumination source 
is also that of D50. Other corrections, as discussed below, may still be applicable. Note that the fluorescent 
D50 simulators found in typical professional viewing booths have a chromaticity close to that of D50, but still 
have rather different spectral distributions (different from each other and different from the CIE definition) so 
that the measured, or calculated, tristimulus values can vary noticeably. Often, a better description of the 
observed colour can be obtained by basing the colorimetry on the actual, rather than the theoretical, 
illumination source (see Reference [16]). The CIE colour rendering and metamerism index criteria specified in 
ISO 3664 can be used to determine if an actual source is sufficiently close to D50 to minimize spectrally 
caused visual effects. In critical applications, filtered tungsten D50 simulators might be the best choice to 
minimize these effects. 
As specified in 7.3.2, the measurements are assumed not to be contaminated with flare due to the use of low 
quality instruments or poor measurement technique. This does not imply that it is necessary to remove any 
surface reflections that are a typical component of 0°:45° measurements of reflection materials. It is important 
to note that the difference in flare between the specifications for measurement and viewing is neither a 
contradiction nor does it add complexity. It is simply a statement of current practice. The measurement 
conditions have been chosen so as to not require any corrections to high quality measurements of the type 
typically collected for colour management purposes. Similarly, the 0,75 % flare of the reference viewing 
environment was chosen since this is representative of the amount of additional veiling glare contributed by 
high quality, but realistic environments in actual use. 
Because the PCS is more a specification of how to reproduce a desired appearance than it is a specification 
of the appearance itself, it is not necessary and it is not desirable to add the 0,75 % flare to the measurements 
before encoding a colour in the PCS. Instead, the 0,75 % viewing flare is specified to allow compensation for 
any potential difference between the actual viewing environment and the reference environment.

D.4 Chromatic adaptation 
When a person is looking at a real-world scene, the colour stimulus presented to the retina by any visible 
surface in the scene depends on the spectral composition of the light with which the surface is illuminated. 
This stimulus is what colorimetry attempts to measure, by stipulating how a mixture of three specified stimuli 
would match it, for a standard observer. If the illumination is changed the stimulus will also change. 
Colorimetry measures the change in stimulus and predicts a different colour. However, because of adaptation 
the appearance of the colour does not usually change significantly, except for samples such as the 
Alexandrite stone mentioned above, despite the change in stimulus incident on the eye. This seems to 
indicate a serious limitation in colorimetry which was not created to measure appearance, but only whether 
two colours match. But this is not the case, because a change also occurs in the white point stimulus, so it can 
be used in defining metrics of appearance of varying complexity, which can predict the change in appearance. 
To understand this, it is necessary to understand the way the visual system adapts so flexibly to the colour 
and intensity of the incident light. 
The mechanism can be modelled as follows. Through some means, the system infers the colour and strength 
of the presumed illumination source. (In a normal scene, this inference may be based on specular highlights, 
or the apparent colours of known objects, or some kind of scene average, etc.; for reproductions, the 
inference may be made from the image itself or, as when viewing reflection prints, objects in the real world 
surrounding the image.) The system then uses this information to adjust the “gain” applied to the “cone 
responses” to the colour stimuli (the actual process is not well understood, and is most likely more 
complicated). The result of this adaptation is that the signals received by the brain are much less dependent 
on the brightness and chromaticity of the illumination source, so that objects can be more easily recognized, 
regardless of whether the light source is bright or dim, yellowish or bluish, etc. The adaptive mechanism does 
not compensate perfectly for the change of illumination, however, so objects do appear somewhat different 
under different illumination. Note that this mechanism is operative in moderate to bright environments; 
adaptation to the dark is a separate phenomenon. 
There are several models which may be used to represent this process. The most common approach uses 
linear scaling of “cone fundamentals” (essentially an approximation of the response of the long, medium and 
short wavelength retinal cones) that are arrived at by a transform from nCIEXYZ. Examples include the von 
Kries transformation, the linear Bradford transformation, CMCCAT97 and CAT02. The corresponding colour 
data used to determine chromatic adaptation transforms do not converge to a single answer, indicating the 
limitation of this simple approach. To minimise the risk of conflict the linear Bradford model is recommended in 
this 
 where no reason exists to choose any other. 
ICC specification
This aspect of the PCS definition provides some flexibility to the colour management system as a whole. For 
example, it is possible to transform data from a medium intended for tungsten illumination to a medium 
intended for cool-white-fluorescent. The Input profile handles the adaptation from tungsten to D50, and the 
Output profile handles the adaptation from D50 to cool-white. 
D.5 Aesthetic considerations and the media white point 
Aside from the adaptive effects mentioned above, there is frequently a strong aesthetic preference for 
maintaining highlight detail in all renderings of an image. One way to guarantee this result for typical reflection 
media is to modify the colorimetry of the reproduction so as to factor out the colorimetry of the substrate. This 
approach is called “media-relative colorimetry”, i.e. colorimetry relative to the substrate. In contrast,  
“ICC-absolute colorimetry” is called “relative colorimetry” in the CIE terminology, since the data are normalized 
relative to the perfect diffuser viewed under the same illumination source as the sample. (See Reference [8].) 
According to the media-relative method the PCSLAB media white [100, 0, 0] is associated with the unprinted 
substrate, regardless of its actual colorimetry, and all other colours are modified accordingly. 
However, there are applications in which the goal is to reproduce the actual colours of an image (within the 
limitations of colour gamut and dynamic range), even if highlight detail needs to be sacrificed. For instance, 
the goal may be to simulate one medium on another, for proofing purposes. In these cases, the 
“ICC-absolute” colorimetry is required. The ICC specification provides a mechanism for converting 
“media-relative” into “ICC-absolute” colorimetry. The profile’s mediaWhitePointTag defines the colorimetry of 
the actual substrate, corrected for differences in the adopted white chromaticity, in CIE 1931 XYZ coordinates

(normalized so that CIEXYZ Y = 1 for the perfect diffusing reflector or transmitter). The mechanism for using 
these coordinates in the required “ICC-absolute” conversion is described in 7.3 and Annex A. 
If the white point mapping discussed above is present in both the input and the output transforms, the white 
point of the input medium will be mapped, by way of the PCS white point, to the white point of the output 
medium (media-relative colorimetric intent). The ICC-absolute colorimetric rendering intent is also enabled 
through the use of the mediaWhitePointTags. 
For the perceptual intent, just as it is necessary to correct for viewing environment differences, it is necessary 
to convert the colorimetry of the actual medium to that desired for the reference medium. This can include 
mapping the white point of the actual medium to the white point of the reference medium. The white point of 
the reference medium is then mapped to the PCS white point [see D.2.2 and D.6.2 e)]. 
In other cases, the goal may be to introduce colour shifts which provide a unique aesthetic effect. (See 
Reference [14], p.425.) In these cases, the white point of the actual medium may be mapped to a colour other 
than the white point of the reference medium. This is another means by which unique value may be added to 
profiles while maintaining interoperability. 
D.6 Discussion of colorimetric intents 
D.6.1 Relative and absolute intents 
For ICC-absolute colorimetric transformations in the context of ICC profiles the media values are reproduced 
relative to the PCS adopted white tristimulus values. The reproduction provided by the ICC-absolute 
colorimetric intent is said to be relative to the PCS adopted white, and CIELAB L* = 100 for the perfect diffuser. 
The profile format does not define an explicit transform for ICC-absolute colorimetric intent. For a given profile, 
the nCIEXYZ values for the ICC-absolute colorimetric intent are obtained from the media-relative colorimetric 
transform. 
For media-relative colorimetric transforms in the context of ICC profiles the media values are reproduced 
relative to the media white point. The reproduction provided by the media-relative colorimetric intent is said to 
be media-relative, and PCSLAB L* = 100 for media white. The PCSXYZ values for a media-relative 
colorimetric transform are also media-relative, i.e. PCSXYZ Y = 1,0 for media white. 
The PCS-side XYZ values of a colorimetric transform (XYZr for media-relative colorimetric transforms, XYZa 
for ICC-absolute colorimetric transforms) are calculated from the CIEXYZ values of the actual medium under 
the actual illumination source (XYZ), scaled by the CIE Y value (the luminance) of the actual adopted white 
(YAW), followed by chromatic adaptation to the PCS adopted white, and, for media-relative colorimetric 
transforms, scaling relative to the media white point.  
The first scaling is shown in Equation (D.1), in which nCIEXYZ XYZAWR are values of the actual medium 
relative to the actual adopted white. For all calculations in this clause, values are not quantized in a specific 
encoding. 
XAWR = X / YAW 
YAWR = Y / YAW 
(D.1) 
ZAWR = Z / YAW 
When the actual adopted white (XYZAW) chromaticity is equal to the PCS adopted white (XYZW) chromaticity 
(see 3.1), no chromatic adaptation is required for transforming nCIEXYZ XYZAWR values (relative to the actual 
adopted white) to nCIEXYZ XYZa values (relative to the PCS adopted white). 
Therefore 
XYZa = XYZAWR 
(D.2)

and 
C

M
⎧
⎫
⎪
⎪
= ⎨
⎬
⎪
⎪
⎩
⎭
 
(D.3) 
When the actual adopted white (XYZAW) chromaticity differs from the PCS adopted white (XYZW) chromaticity 
(see 3.16), then chromatic adaptation as described in D.4 is required for transforming nCIEXYZ XYZAWR 
values (relative to the actual adopted white) to nCIEXYZ XYZa values (relative to the PCS adopted white). 
Prior to the chromatic adaptation, the actual adopted white (XYZAW) is required to be normalized as is the 
PCS adopted white (XYZW). 
XNAW = XAW / YAW 
YNAW = YAW / YAW 
(D.4) 
ZNAW = ZAW / YAW 
XYZa = MC(XYZNAW, XYZW) XYZAWR 
(D.5) 
where: 
MC 
is the chromatic adaptation matrix, a 3 × 3 matrix that adapts the nCIEXYZ tristimulus values 
(XYZAWR) from the normalized actual adopted white (XYZNAW) to the PCS adopted white (XYZW), 
see D.4 and Annex E. 
The XYZa values corresponding to the media white point (XYZmw) are placed in the mediaWhitePointTag. 
The media-relative PCSXYZ values (XYZr) are then obtained as follows: 
Xr = (Xi / Xmw)Xa 
Yr = (Yi / Ymw)Ya 
(D.6) 
Zr = (Zi / Zmw)Za 
MC is required to be stored in the chromaticAdaptationTag, 'chad' (63686164h), when the chromaticity of the 
actual adopted white is not equal to the chromaticity of the PCS adopted white. 
NOTE 1 
The scaling between media-relative and ICC-absolute colorimetric values is performed under the assumption 
that the observer is adapted to the adopted white, not to the media white.  
The ICC profile format does not include a separate transform for the ICC-absolute colorimetric intent, and only 
the XYZr values are stored. When using a profile, after obtaining the media-relative colorimetric transform of 
the profile, the XYZa tristimulus values for the ICC-absolute colorimetric intent are calculated, if needed, from 
the media-relative colorimetric values through a simple scaling operation: 
Xa = (Xmw / Xi)Xr 
Ya = (Ymw / Yi )Yr 
(D.7) 
Za = (Zmw / Zi )Zr 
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
nCIEXYZ values for the actual adopted white. Y = 1,0 
X, Y, Z, XYZW 
nCIEXYZ values for the PCS adopted white. X = 0,964 2, Y = 1,0, Z = 0,824 9 
X, Y, Z, XYZa 
nCIEXYZ values for ICC-absolute colorimetry 
X, Y, Z, XYZi 
PCSXYZ values for the PCS white point. X = 0,964 2, Y = 1,0, Z = 0,824 9 
X, Y, Z, XYZmw 
nCIEXYZ values for the media white point after adaptation to the PCS adopted 
white [see Equation (D.2)] 
X, Y, Z, XYZr 
PCSXYZ values of a media-relative colorimetric transform 
 
D.6.2 Procedural summary 
The various colorimetric adjustments discussed above can be organized into a computational procedure for 
calculating PCS coordinates for profile transforms. The following procedure is given in the data-to-PCS 
direction for the media-relative colorimetric rendering intent (AToB1Tag) transform. 
a) 
Obtain CIE 1931 XYZ tristimulus values for a set of colour patches on the medium to be profiled. More 
information about measurement procedures is provided in D.3. There should be at least one 
measurement of the “media white” and the tristimulus values of the adopted white should be specified for 
the actual illumination with which the medium is viewed. 
b) 
Remove any measuring instrument flare or excess veiling glare flare from the measured XYZ values as 
needed to match the PCS measurement conditions. Veiling glare consistent with the measurement 
conditions should not be removed. 
c) 
If necessary, scale the measurement values so they are relative to the actual adopted white by dividing all 
values by the YAW value. After scaling YAWR = 1 for the adopted white [see Equation (D.1)]. 
d) 
If the chromaticity of the adopted white is different from that of D50, convert the XYZAWR values from the 
actual adopted white chromaticity to the PCS adopted white chromaticity using an appropriate chromatic 
adaptation transform and Equation (D.2). This may be done by applying a transformation matrix 
determined as described in D.4 and Annex E. The matrix used is required to be specified in the 
chromaticAdaptationTag. 
e) 
Record the converted media white point tristimulus values (XYZmw) in the mediaWhitePointTag. 
f) 
Convert colorimetry from D50-relative to media-white-relative tristimulus values, by scaling each value by 
the ratio of the PCS adopted white to the media white point [see Equation (D.3)]. After scaling, the XYZ 
values for the media white point will be equal to the XYZ values of the PCS adopted white. 
g) 
Optionally, convert the PCSXYZ coordinates to PCSLAB as described in Annex A. 
h) 
Encode the PCSXYZ coordinates or the PCSLAB coordinates digitally in 8-bit or 16-bit representations, 
as defined in 6.3.4. 
These values can now be used to populate the AToB1Tag.

D.6.3 Example 
This example shows how the standard data for SWOP, as published in CGATS TR001, could be used when 
building a data to PCS transform for the media-relative colorimetric intent. The TR001 data can be used as the 
measurement data needed for step one in D.6.2. The example shows how white and black would be 
converted into PCS values for a transform implementing the media-relative colorimetric rendering intent of a 
profile. 
a) 
The white (no colorant, Patch 26 of IT8.7/3) and black (100 % of all colorants, Patch 24 of IT8.7/3) 
patches have the nCIEXYZ values given in Table D.2. 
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
These values are already relative to the actual adopted white, so they do not need to be scaled. The 
white and black values are unchanged. 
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
−0,3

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
One possible definition for the PCS is that it specifies the colorimetry of an image reproduction. Colorimetry, 
as established by the CIE, is a system of measurement and quantification of visual colour stimuli. As such, it is 
independent of any particular device, medium, or process. This makes it a suitable candidate for a common 
interface. With this choice, the output reproduction of an image would present the same colour (if not spectral) 
stimuli to an observer as the input, even if it employs a different process of colour reproduction. This seems to 
guarantee the same colours on all media, which would make it the right definition for the PCS for the purposes 
of colour management. 
Unfortunately, this simple definition is inadequate for appearance matching. The appearance of a colour 
depends not only on the colour stimulus presented to the retina, but also on the state of visual adaptation of 
the observer. In certain cases, different media require different visual colour stimuli because they will be 
viewed in different environments. For example, differences in surround condition or illumination source 
chromaticity will cause the observer to experience different visual adaptation effects. In order to preserve the 
same colour appearance in these environments, the colorimetry is required to be corrected to compensate for 
the adaptation of the human visual system and for physical differences in the viewing environments. By 
extension, these effects occur in images where the immediate surround of any colour in an image consists of 
other colours in the image. If the relationship between any of the colours in the image is changed, for example 
because of gamut limitations, the colour stimuli required to reproduce the image may change, even though the 
viewing environment for the whole image does not change. It should be noted that colour appearance is still 
an active research topic. Although colour appearance models for single stimuli work fairly well for limited 
applications like chromatic adaptation, the science in support of generalized image appearance modelling is 
less well developed as we do not fully understand how human visual system adaptation works. 
There are also aesthetic reasons why it may be necessary or desirable to alter the colorimetry for specific 
media. For instance, hard-copy media, even those intended for the same viewing environment, differ 
considerably in their dynamic range and colour gamut. A well-crafted rendering of an image on a specific 
medium will take advantage of the capabilities of that medium without creating objectionable artefacts 
imposed by its limitations. For instance, the tone reproduction of the image should attempt to provide sufficient 
contrast in the midtones without producing blocked-up shadows or washed-out highlights. The detailed shape 
of the tone curve will depend on the brightest and darkest tones (the maximum and minimum reflectances) 
attainable in the medium. Clearly, there is considerable art involved in shaping the tone reproduction and 
colour reproduction characteristics for different media and much of this art is based on subjective, aesthetic 
judgments. As a result, the substrate and the colorants used in a medium will be exploited to impart a 
particular personality to the reproduction that is characteristic of the medium. In reproducing an image on 
various types of media, it may be desirable to adjust the colorimetry to accommodate the differing 
characteristics of those media. In any case, it is necessary to accommodate the gamut differences. Such 
considerations go beyond the simplistic matching of colour stimuli or even of colour appearance.

These adjustments need to be incorporated in the colour transforms of ICC profiles. Since the PCS is the 
common interface of these profiles, it has to be defined in a way that facilitates these adjustments. Thus, 
although the definition of the PCS may be based on the principles of colorimetry, it is also required to take into 
account various issues that lie outside the realm of colorimetry and that involve adaptive corrections, 
pragmatic considerations, and aesthetic judgments. 
D.7.2 Purpose and intent of the PCS 
These considerations led to the fundamental statement that the PCS colorimetry produced using the 
perceptual rendering intent represents the desired appearance on the perceptual intent reference medium. 
The term “desired” implies that the PCS is oriented towards colours to be produced on an output medium. 
Obviously, “desired” is open to various interpretations, but in order to enable the decoupling of input and 
output transforms, it is interpreted in a way that, to the extent possible, transcends the capabilities and 
limitations of the specific colour-reproduction processes, devices, and media for which profiles are provided. 
For instance, the perceptual intent transform in an Input profile for a slide scanner should attempt to yield 
“desired” colours on the perceptual intent reference medium, as represented in the PCS. The use of a 
standard reference medium decouples the PCS colours from the actual device colours, allowing the Input 
profile to be used in conjunction with any Output profile. These desired colours will be based on the colours of 
the input slide but are not necessarily identical to those colours or limited to the gamut of the slide medium. 
They are the colours that would be desired on output if the characteristics of the potential output medium 
match those of the perceptual intent reference medium. 
Similarly, the perceptual intent transform in an Output profile for a colour printer needs to reproduce “desired” 
colours considering the capabilities and limitations of the output medium and device. This reproduction may 
involve some adjustment of the reference medium colours to re-render them for the actual output medium. 
This permits the use of the Output profile in conjunction with a variety of different Input profiles. 
With this perceptual intent reference medium definition, it is the responsibility of the profile perceptual intent 
transforms to handle any required modifications to the colorimetry of an actual reproduction. Input profiles are 
responsible for modifying the colorimetry of the input media to account for adaptation, flare, and differences 
between the actual input and reference medium characteristics. They also need to provide the artistic intent 
implicit in the word “desired”, which allows latitude for various preferences. Different colour rendering and re-
rendering styles can produce somewhat different results, although the fundamental artistic intent conveyed by 
the source profile, as interpreted on the perceptual reference medium, should be considered when producing 
the actual reproductions. 
In the same manner, Output profile perceptual intent transforms are responsible for modifying the colorimetry 
to account for the differences in the observer's state of adaptation as well as any substantial differences in 
viewing flare from the perceptual reference medium. This is needed in order to preserve colour appearance. 
Output profile perceptual transforms also need to incorporate adjustments to the dynamic range and colour 
gamut of the image in order to re-optimize the reference medium colorimetry for the actual medium. 
D.7.3 Reference medium and reference viewing environment 
The perceptual intent reference medium is a hypothetical medium on which the colours are being rendered 
(see D.2.2). It has a large gamut and dynamic range which approximate the limits of current reflection-print 
technology. It is described using “real world” specifications so that even though the medium is not real, it can 
be treated as if it were real and “proofed” to verify that the perceptual transforms are producing the desired 
appearance on that medium. 
It is also necessary to define a “reference viewing environment” which is the environment in which the 
reference medium is being viewed (see D.2.2). This environment is used to determine the observer's 
adaptation state and establishes the connection between colour stimulus and colour appearance. 
For the perceptual intent, the colorimetry represented in the PCS is that of the image as optimally colour 
rendered to the perceptual intent reference medium and viewing conditions. The concept of a reference 
medium viewed in the reference viewing environment helps the profile designer to understand how to produce 
“desired appearance” in the PCS. At the same time, it preserves the goal of decoupling the characteristics of

actual media through a virtual intermediate reproduction description. Where the real viewing environment 
differs from that of the reference environment, such that the illumination source used to view the actual image 
has a chromaticity different from that of D50, chromatic adaptation may be an important component in the set 
of adaptation transforms that are applied to obtain conformance with the reference viewing environment. 
However, the colour rendering used to produce the reference medium image colorimetry will also consider 
other factors, such as dynamic range and gamut mapping, adaptation for other differences between the 
reference and actual viewing conditions, and preferential colour adjustments. For this reason, it may not make 
sense to invert the chromatic adaptation as specified in the chromaticAdaptationTag for the perceptual intent, 
because the result will be the reference medium colorimetry transformed to be relative to the actual 
illumination source, which may not produce the colorimetry of the actual image. There is no guarantee that the 
colorimetry produced by the inverse of the chromaticAdaptationTag will be optimal for the reference medium 
under the actual illumination source, since the colour rendering to the reference medium could include 
optimizations based on the D50 reference adopted white. 
D.7.4 Aesthetic considerations and the media white point 
As discussed in D.5, for the perceptual intent the white point of the actual medium can be mapped to the white 
point of the reference medium. On the other hand, based on aesthetic considerations, the white point of the 
actual medium can be mapped to a colour other than the white point of the reference medium. 
In either case, the white point of the reference medium will correspond, after scaling, to the PCS white point 
[see D.2.2 and D.6.2 f)]. This is another means by which unique value may be added to profiles while 
maintaining data interoperability. 
D.7.5 Brightness adaptation and tone-scale correction 
One of the most fundamental corrections that needs to be applied to the measured colorimetry has to do with 
issues of tone reproduction and overall brightness level. These issues involve adaptive effects, as well as 
aesthetic and pragmatic considerations. 
When viewing a reflection print under normal viewing conditions (i.e. where the print and the area surrounding 
the print are similarly illuminated), the observer becomes adapted to things perceived as white in the 
environment. A reflection print is perceived as an object in this environment. Now, the brightest areas in the 
image are those in which the paper (or other substrate) is blank (no colorant). Since the reflectance of any 
actual paper is limited (typically 85 % to 90 %), the medium viewed in this environment cannot realistically 
create the appearance of specular highlights or other very bright objects that may have existed in the original 
scene, which can be several times brighter than 100 % diffuse white, let alone the paper substrate. Thus, the 
highlights are required to be considerably compressed in the reproduction. 
On the other hand, slides or movies projected in a darkened room do not suffer from the same limitation. In 
the absence of dominant external references, the observer's state of adaptation is controlled by the bright 
image on the screen. Thus, these media are designed to reproduce diffuse white at a lower luminance than 
the maximum attainable, which leaves some headroom for the reproduction of specular highlights and other 
very bright tones. To the adapted observer, these tones actually have the appearance of being brighter than 
100 % diffuse white; they sparkle and shine with a more realistic intensity than is possible for a print viewed 
under normal conditions. Thus, their representation in the PCS would require an apparent luminance greater 
than that of the white reference (Y > 1, or L* > 100). The same illusion is possible with back-lit transparencies 
and video, as long as the viewing environment is sufficiently dim that the observer is adapted primarily to the 
image, rather than the surround. 
Of course, there are limits to the apparent brightness that can be simulated by these media, but they are far 
higher than those of reflection prints in a normal surround; perhaps 200 %, as compared with 90 %, relative to 
diffuse white. The practical consequence of this difference is that the tonal compression of highlights is much 
less severe in the case of movies, slides, and video, than in the case of typical prints on paper. 
All real media have a limit at the dark end of the tone scale, so that tonal compression is required in the 
shadows as well. Furthermore, the level of flare in the intended viewing environment has a strong effect on the 
apparent tone scale, particularly in the darker tones and shadows; media designed for viewing conditions with 
different levels of flare tend to incorporate different amounts of flare compensation in their tone reproduction.

PCS colorimetry also needs to be corrected to account for the change in colour appearance caused by 
differences in the absolute luminance level. For example, the 500 lx illuminance of the reference viewing 
environment is specified to be typical of actual home and office viewing environments. Corrections may be 
needed to correct for the darker, less colourful appearance of reproductions when they are viewed at lower 
levels of illumination, or the lighter, more colourful appearance when they are viewed at higher levels of 
illumination. 
In photographic systems, the tone-reproduction characteristics are implemented in the construction of the 
sensitized layers and the chemistry of the emulsions and developers, or in the case of digital photography, in 
the image processing. In video, they are implemented in the electronics of the camera and receiver. Thus, a 
colour management system usually deals with an image originating from a medium or device that has already 
imposed its own tone characteristic on the luminances captured from a scene, so that the highlights and 
shadows are already compressed. However, it is often necessary to reproduce the image on a different 
medium, for which the original compression may be less than ideal. In such cases, for best results, the tone 
scale of the image should be adjusted for the output medium. 
D.7.6 The reference medium and tonal compression 
The PCS and the perceptual intent reference medium provide a convenient interface for the tone-scale 
adjustments just discussed. Input transforms apply adjustments to map the tone scale of the original medium 
onto that of the reference medium; output transforms incorporate adjustments to map the tone scale of the 
reference medium onto that of the reproduction medium. 
These adjustments can take on many different forms, depending on the aesthetic effect to be achieved. In 
some cases, the appearance of the original may be accurately preserved; in others, it may be preferable to 
make deliberate alterations in the appearance, in order to optimize the rendering for the output medium. This 
range of possibilities is implicit in the phrase “desired colour appearance” in the definition of the perceptual 
intent. 
Reproductions on media with a dynamic range different from that of the reference medium may be handled by 
tone-shaping techniques which compress or expand the tone scale to the range of the actual output medium. 
Furthermore, different perceptual transforms can incorporate different adjustments. Some perceptual 
transforms, for example, can be designed to preserve the tone scale of the reference medium, clipping 
abruptly at the minimum reflectance if necessary, while other perceptual transforms may apply a more subtle 
reshaping of the highlight and shadow tones. 
Input from media with a dynamic range different from the reference medium also may have tone-shaping 
techniques applied, along with luminance scaling to maintain brightness balance. These adjustments should 
be invertible (in the sense that they match the precision of the data and the computation) for high-quality 
output to the same devices. For instance, images with an extended highlight range (such as those from 
scanned photographic transparencies) need to be remapped for the reference medium, so that the highlights 
will be compressed in a way that allows them to be re-expanded in the case of reproduction on another 
extended highlight range medium. 
The details of these techniques may vary with the intended market, and aesthetic choices made by the profile 
builder. If the intent is to preserve the appearance of the original, adjustments to the tone scale can be limited 
to those compensating for differences between the actual viewing conditions and those of the reference 
environment. These include the effects of brightness adaptation, surround adaptation, and viewing flare. In 
other cases, there is plenty of latitude for profile vendors to differentiate their products with respect to 
aesthetic choices, while still basing their profile transforms on the common definition of the PCS. Thus, 
proprietary art can be fostered and encouraged in a context of interoperability. 
D.7.7 Monitor display 
Some special considerations apply to monitor profiles. Since a CRT monitor is a self-luminous display, the 
interpretation of tone is somewhat ambiguous: 
Should full-drive monitor white be regarded as 100% diffuse white?

In terms of colour appearance, the answer to that question depends on the state of the observer's adaptation, 
which is influenced by the viewing environment. For example, in a brightly-lit office environment, the observer 
may adapt to the ambient illumination. In a dim environment, the observer may adapt to the monitor screen 
itself. In general, it is very difficult to predict the observer's actual state of adaptation. 
Furthermore, the monitor profile transforms that are common on many systems are based on oversimplified 
mathematical models. Often they take the form of a linear transformation from XYZ to RGB (a 3 × 3 matrix) 
followed by a simple power law in each channel for gamma correction. Such transforms often fail to model the 
behaviour of the monitor accurately in the shadows, since they ignore veiling glare and the biases that 
commonly occur in the CRT and support electronics. These biases are variable from unit to unit and are also 
dependent on the user-selectable settings of contrast and brightness. 
However, for desktop applications, the document editor or graphic artist typically has an expectation that 
monitor white will be associated with the blank paper (or other substrate) of the output medium, regardless of 
his or her actual state of adaptation. Thus, for practical reasons, it is typically best for monitor profiles to be 
constructed with the adopted white at full-drive monitor white (R = G = B = 255 on a typical 24-bit display). 
Simple monitor profiles generally satisfy typical user expectations if monitor white is mapped to the XYZ 
values of the PCS white point and the profile is constructed based on the actual monitor settings.

Annex E 
(informative) 
 
Chromatic adaptation tag 
E.1 General 
This annex describes the derivation and use of the Chromatic Adaptation Tag in more detail. The first part 
recommends a chromatic adaptation transform (CAT) for general use. The second part provides a 
mathematical description of this recommended CAT. The last part provides basic guidelines and instructions 
for possible use of the Chromatic Adaptation Tag.  
The chromatic adaptation tag is required in order to allow measurement values relative to adopted white 
chromaticities different from the PCS adopted white to be calculated from the profile data. Such values are not 
needed in the normal application of ICC colour management (see 6.3.1). Also, the chromatic adaptation tag 
may not apply to the perceptual intent (see D.7.3). 
Actual adopted white relative measurement values may be useful for comparison, and to allow users (or 
software) to deal with chromatic adaptation directly (for example, to ensure the same CAT method is used in 
going from source to output). There are several possibilities when using the chromatic adaptation tag for this 
purpose. 
E.2 Calculating the chromatic adaptation matrix 
The ICC profile format specification allows the use of different linear (matrix-based) CATs. This flexibility 
allows profile creators to select the most appropriate CAT for their applications. Criteria for selection include 
visual performance, the gamut of the image as transformed to the PCS, and other considerations. However, 
the use of different CATs will produce different results, which may be undesirable. Therefore, it is 
recommended that the linear Bradford CAT be used when there is no reason to use a different CAT. The 
linear Bradford CAT has been widely implemented in the digital imaging industry, with demonstrated excellent 
visual performance. If a profile creator decides to use a CAT other than linear Bradford, they should do so only 
to address specific known issues, recognizing that the resulting profile will most likely produce different results 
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