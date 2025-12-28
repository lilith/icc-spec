# 0.2  Normative references 

ICC SPECIFICATION  
 
 

Image technology colour management — Architecture, profile 
format and data structure  

Scope 
operate. This architecture supports the exchange of information which specifies the intended colour image 
processing of digital data. The required reference colour spaces and the data structures (tags) are also 
specified. 
ICC.1 specifies a colour profile format and describes the architecture within which it can 
NOTE 
The technical content of 
is identical to that of 
:2010. 

ISO 5076-1

Normative references 
The following referenced documents are indispensable for the application of this document. For dated 
references, only the edition cited applies. For undated references, the latest edition of the referenced 
document (including any amendments) applies. 
ISO 5-3, Photography and graphic technology — Density measurements — Part 3: Spectral conditions 
ISO 639-1, Codes for the representation of names of languages — Part 1: Alpha-2 code 
ISO/IEC 646, Information technology — ISO 7-bit coded character set for information interchange 
ISO 3166-1, Codes for the representation of names of countries and their subdivisions — Part 1: Country 
codes 
ISO 3664, Graphic technology and photography — Viewing conditions 
ISO 13655, Graphic technology — Spectral measurement and colorimetric computation for graphic arts 
images 
DIN 16536-2, Testing of prints and printing inks in graphic technology — Colour density measurements on on-
press or off-press prints — Part 2: Instrument specifications for reflection densitometers and their calibration 
EBU Tech. 3213-E, EBU standard for chromaticity tolerances for studio monitors 
ITU-R BT.709-2, Parameter values for the HDTV standards for production and international programme 
exchange 
SMPTE RP 145, SMPTE C Color Monitor Colorimetry. Available from: <http://store.smpte.org/category-
s/22.htm> 
Internet RFC 1321, The MD5 Message-Digest Algorithm, R. Rivest, April 1992, Available from Internet  
<ftp://www.ietf.org/rfc/rfc1321.txt> 
IEEE 754, Standard for Binary Floating-Point Arithmetic. Available from: <http://ieeexplore.ieee.org>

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