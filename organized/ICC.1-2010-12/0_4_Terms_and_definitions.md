# 0.4  Terms and definitions 

Terms, definitions and abbreviated terms 
3.1 Terms and definitions 
For the purposes of this document, the following terms and definitions apply. 
3.1.1 
adopted white 
spectral radiance distribution as seen by an image capture or measurement device and converted to colour 
signals that are considered to be perfectly achromatic and to have an observer adaptive luminance factor of 
unity; i.e. colour signals that are considered to correspond to a perfect white diffuser 
NOTE 1 
The adopted white can vary within a scene. 
NOTE 2 
No assumptions should be made concerning the relationship between the adapted or adopted white and 
measurements of near perfectly reflecting diffusers in a scene, because measurements of such diffusers will depend on 
the illumination and viewing geometry, and other elements in the scene that can affect perception. It is easy to arrange 
conditions for which a near perfectly reflecting diffuser will appear to be grey or coloured. 
[ISO 22028-1] 
3.1.2 
ASCII text string 
sequence of bytes, each containing a graphic character specified in ISO/IEC 646, the last character in the 
string being a NULL (character 0/0) 
3.1.3 
big-endian 
addressing the bytes within a 16-bit, 32-bit or 64-bit value from the most significant to the least significant, as 
the byte address increases 
3.1.4 
bit position 
bits are numbered such that bit 0 is the least significant bit 
3.1.5 
byte 
8-bit unsigned binary integer 
3.1.6 
byte offset 
number of bytes from the beginning of a field 
3.1.7 
CIELAB 
CIE 1976 L*, a* and b* values calculated from nCIEXYZ according to CIE 15 
3.1.8 
CIEXYZ 
XYZ tristimulus values based on the CIE 1931 Standard Colorimetric Observer as defined in CIE 15 
NOTE 
Y is expressed in candelas per square meter. 
3.1.9 
nCIEXYZ 
CIEXYZ values that have been uniformly scaled so that Y = 1,0 for the adopted white  
NOTE 
In this ICC specification, this is referred to as ICC-absolute colorimetry.

3.1.10 
colour encoding 
generic term for a quantized digital encoding of a colour space, encompassing both colour space encodings 
and colour image encodings 
[ISO 22028-1] 
NOTE 
Values specified by an encoding are the closest representation to the colour space or image values permitted 
by the encoding precision. 
3.1.11 
colour management 
communication of the associated data required for unambiguous interpretation of colour content data, and 
application of colour data conversions, as required, to produce the intended reproductions 
NOTE 1 
Colour content can consist of text, line art, graphics, and pictorial images, in raster or vector form, all of which 
can be colour managed. 
NOTE 2 
Colour management considers the characteristics of input and output devices in determining colour data 
conversions for these devices. 
3.1.12 
colour rendering 
mapping of image data representing the colour-space coordinates of the elements of a scene to  
output-referred image data representing the colour-space coordinates of the elements of a reproduction 
NOTE 
Colour rendering generally consists of one or more of the following: 
⎯ 
compensating for differences in the input and output viewing conditions, 
⎯ 
tone scale and gamut mapping to map the scene colours onto the dynamic range and colour gamut of the 
reproduction, and 
⎯ 
applying preference adjustments. 
[ISO 22028-1] 
3.1.13 
encoding maximum white 
highest luminance achromatic colour that can be represented using a specified colour encoding 
NOTE 
For the purpose of this definition, a colour is achromatic if it has the same chromaticity as the adopted white. 
The choice of the adopted white is an user decision. 
3.1.14 
fixed point 
method of encoding a real number into binary by putting an implied binary point at a fixed bit position 
NOTE 
Many of the tag types defined in this ICC specification contain fixed point numbers. Several references can 
be found (MetaFonts, etc.) illustrating the benefit of fixed point representation when compared to pure floating point 
representation in very structured circumstances. 
3.1.15 
hexadecimal 
numeral system with a radix, or base, of 16, written using the symbols 0–9 and A–F, or a–f 
NOTE 
The notation used to indicate hexadecimal numbers in this 
 is xxh. 
ICC specification
3.1.16 
image state 
attribute of a colour image encoding indicating the rendering state of the image data 
[ISO 22028-1]

3.1.17 
media white point 
reference colour that is used as the basis for scaling of media relative transforms 
NOTE 
In a reproduction process, this is usually the colour with the highest luminance that can be produced by an 
imaging medium, measured using the specified measurement geometry. In a capture process this is usually the colour 
associated with the device side encoding maximum white. 
3.1.18 
NULL 
character coded in position 0/0 as specified in ISO/IEC 646 
3.1.19 
PCS 
profile connection space 
colour space used to connect the source and destination profiles 
NOTE 
See Annex D for a full description. 
3.1.20 
PCS adopted white 
adopted white where the spectral radiance distribution is that of the PCS illuminant 
3.1.21 
PCS illuminant 
illuminant with the spectral radiance distribution of CIE illuminant D50 and nCIEXYZ X = 0,964 2, 
nCIEXYZ Y = 1,0, nCIEXYZ Z = 0,824 9 
3.1.22 
PCSLAB 
CIELAB values calculated from PCSXYZ 
3.1.23 
PCSLAB encoding 
PCSLAB values that have been encoded as 8-bit or 16-bit numbers, or as floating point numbers 
3.1.24 
PCSXYZ 
nCIEXYZ values that have been linearly scaled so that PCSXYZ X = 0,964 2, PCSXYZ Y = 1,0, 
PCSXYZ Z = 0,824 9 for media white 
3.1.25 
PCSXYZ encoding 
PCSXYZ values that have been encoded as 16-bit numbers, or as floating point numbers 
3.1.26 
picture-referred image state 
image state associated with image data that represents the colour-space coordinates of the elements of a 
hardcopy or softcopy image, encompassing both original-referred image data and output-referred image data 
NOTE 1 
When the phrase “picture-referred” is used as a qualifier to an object, it implies that the object is in a 
picture-referred image state. For example, picture-referred image data are image data in a picture-referred image state. 
NOTE 2 
Picture-referred image data will generally be colour-rendered for a specific real or virtual imaging medium and 
viewing condition. 
NOTE 3 
Picture-referred image data can include image data that do not originate from an original scene, such as text, 
line art, vector graphics and other forms of original artwork. 
[ISO 22028-1]

3.1.27 
rendering intent 
style of mapping colour values from one image description to another 
NOTE 
See Clause 6 and Annexes A and D for a description of the four rendering intents (ICC-absolute colorimetric, 
relative colorimetric, perceptual and saturation) used in ICC profiles 
3.1.28 
scene 
spectral radiances of a view of the natural world as measured from a specified vantage point in space and at a 
specified time 
NOTE 
A scene can correspond to an actual view of the natural world or to a computer-generated virtual scene 
simulating such a view. 
[ISO 22028-1] 
3.1.29 
spot colour 
single colorant, identified by name, whose printing tone-values are specified independently from the colour 
values specified in a colour coordinate system 
3.1.30 
signature 
alphanumerical 4-byte value, registered with the ICC 
NOTE 
Shorter values are padded at the end with 20h bytes. 
3.1.31 
viewing flare 
veiling glare that is observed in a viewing environment but not accounted for in radiometric measurements 
made using a prescribed measurement geometry 
[ISO 22028-1] 
NOTE 
The viewing flare is expressed as a percentage of the luminance of adapted white. 
3.1.32 
veiling glare 
light, reflected from an imaging medium, that has not been modulated by the means used to produce the 
image 
[ISO 22028-1] 
3.2 Abbreviated terms 
ANSI 
American National Standards Institute 
CIE 
Commission Internationale de l’eclairage 
(International Commission on Illumination) 
CLUT 
Colour lookup table (multi-dimensional) 
CMM 
Colour management module 
CMY 
Cyan, magenta, yellow 
CMYK 
Cyan, magenta, yellow, key (black)