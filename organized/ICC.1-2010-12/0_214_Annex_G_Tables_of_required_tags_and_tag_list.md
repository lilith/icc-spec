# 0.214 Annex G Tables of required tags and tag list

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
Converts an nCIEXYZ colour relative to the actual adopted white to 
the nCIEXYZ colour relative to the PCS adopted white. Required only 
if the chromaticity of the actual adopted white is different from that of 
the PCS adopted white. 
 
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
 
Table G.13 — Public tags defined in this 
 
ICC specification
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
white to the nCIEXYZ colour relative to the PCS adopted 
white. Required only if the chromaticity of the actual adopted 
white is different from that of the PCS adopted white. 
chromaticityTag 
Set of phosphor/colorant chromaticity 
colorantOrderTag 
Identifies the laydown order of colorants 
colorantTableTag 
Identifies the colorants used in the profile. Required for 
N-component based Output profiles and DeviceLink profiles 
only if the data colour space field is xCLR (e.g. 3CLR) 
colorantTableOutTag 
Identifies the output colorants used in the profile, required 
only if the PCS Field is xCLR (e.g. 3CLR) 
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

Bibliography 
[1] 
ISO/IEC 8824 (all parts), Information technology — Abstract Syntax Notation One (ASN.1) 
[2] 
ISO/IEC 10918-1, Information technology — Digital compression and coding of continuous-tone still 
images: Requirements and guidelines 
[3] 
ISO 12640-3, Graphic technology — Prepress digital data exchange — Part 3: CIELAB Standard 
colour image data (CIELAB/SCID) 
[4] 
ISO/IEC 15444-2, Information technology — JPEG 2000 image coding system: Extensions — Part 2 
[5] 
ISO 22028-1:2004, Photography and graphic technology — Extended colour encodings for digital 
image storage, manipulation and interchange — Part 1: Architecture and requirements 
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
WALKER, D. The Effects of Illuminant Spectra on Desktop Color Reproduction, in Device Independent 
Color Imaging. R. Motta and H. Berberian, ed., Proc. SPIE, 1909, 1993, pp. 236-246

ICS  37.100.99 
Price based on 113 pages