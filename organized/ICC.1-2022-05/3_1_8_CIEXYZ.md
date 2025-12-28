# 3.1.8 CIEXYZ

XYZ tristimulus values based on the CIE 1931 Standard Colorimetric Observer as defined in CIE 15 
NOTE 
Y is expressed in candelas per square meter. 
3.1.9 
nCIEXYZ 
CIEXYZ values that have been uniformly scaled so that Y  1,0 for the adopted white  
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
 
compensating for differences in the input and output viewing conditions, 
 
tone scale and gamut mapping to map the scene colours onto the dynamic range and colour gamut of the reproduction, 
and 
 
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
Many of the tag types defined in this ICC specification contain fixed point numbers. Several references can be 
found (MetaFonts, etc.) illustrating the benefit of fixed point representation when compared to pure floating point 
representation in very structured circumstances. 
3.1.15 
hexadecimal 
numeral system with a radix, or base, of 16, written using the symbols 0–9 and A–F, or a–f 
NOTE 
The notation used to indicate hexadecimal numbers in this ICC specification is xxh. 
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