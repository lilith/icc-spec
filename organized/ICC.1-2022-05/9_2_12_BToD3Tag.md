# 9.2.12 BToD3Tag

Tag signature ‘B2D3’ (42324433h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from PCS to Device. It supports float32Number-encoded input range, output 
range and transform, and provides a means to override the BToA1Tag and associated ICC-absolute colorimetric 
rendering intent processing. As with the BToA1Tag and associated ICC-absolute colorimetric rendering intent 
processing, it defines a transform to achieve an ICC-absolute colorimetric rendering. The processing 
mechanism is described in multiProcessElementsType (see 10.14). 
9.2.13 calibrationDateTimeTag 
Tag signature: ‘calt’ (63616C74h) 
Permitted tag type: dateTimeType 
This tag contains the profile calibration date and time. This allows applications and utilities to verify if this profile 
matches a vendor’s profile and how recently calibration has been performed.

9.2.14 charTargetTag 
Tag signature: ‘targ’ (74617267h) 
Permitted tag type: textType 
This tag contains the name of the registered characterization data set, or it contains the measurement data for 
a characterization target. This tag is provided so that distributed utilities can identify the underlying 
characterization data, create transforms “on the fly” or check the current performance against the original device 
performance. 
The first seven characters of the text shall identify the nature of the characterization data. 
If the first seven characters are “ICCHDAT”, then the remainder of the text shall be a single space followed by 
the Reference Name of a characterization data set in the Characterization Data Registry maintained by ICC, 
and terminated with a NULL byte (00h). The Reference Name in the text shall match exactly (including case) 
the Reference Name in the registry which may be found on the ICC web site (www.color.org). 
If the first seven characters match one of the identifiers defined in an ANSI or ISO standard, then the tag embeds 
the exact data file format defined in that standard. Each of these file formats contains an identifying character 
string as the first seven characters of the format, allowing an external parser to determine which data file format 
is being used. This provides the facilities to include a wide range of targets using a variety of measurement 
specifications in a standard manner. 
9.2.15 chromaticAdaptationTag 
Tag signature: 'chad' (63686164h) 
Permitted tag type: s15Fixed16ArrayType 
This tag contains a matrix, which shall be invertible, and which converts an nCIEXYZ colour, measured using 
the actual illumination conditions and relative to the actual adopted white, to an nCIEXYZ colour relative to the 
PCS adopted white, with complete adaptation from the actual adopted white chromaticity to the PCS adopted 
white chromaticity. 
The tag reflects a survey of the currently used methods of conversion, all of which can be formulated as a matrix 
transformation. The Bradford transform (see Annex E) is recommended for ICC profiles.  
Such a 3  3 chromatic adaptation matrix is organized as a 9-element array of s15Fixed16Number numbers 
(s15Fixed16ArrayType tag). Similarly as in the other occurrences of a 3  3 matrix in the ICC tags, the dimension 
corresponding to the matrix rows varies least rapidly while the one corresponding to the matrix columns varies 
most rapidly. 
array = 

a
a
a
a
a
a
a
a
a



 
(10) 
൥
ܺ௉஼ௌ
ܻ௉஼ௌ
ܼ௉஼ௌ
൩ൌ൥
ܽ଴
ܽଵ
ܽଶ
ܽଷ
ܽସ
ܽହ
ܽ଺
ܽ଻
଼ܽ
൩൥
ܺௌோ஼
ܻௌோ஼
ܼௌோ஼

(11) 
where (XYZ)SRC represents the measured nCIEXYZ value in the actual device viewing condition and (XYZ)PCS 
represents the chromatically adapted nCIEXYZ value. 
The chromatic adaptation matrix is a combination of three separate conversions as defined in Annex E. 
9.2.16 chromaticityTag 
Tag signature: ‘chrm’ (6368726Dh) 
Permitted tag type: chromaticityType

This tag contains the type and the data of the phosphor/colorant chromaticity set used. 
9.2.17 cicpTag 
Tag signature: ‘cicp’ (63696370h) 
Permitted tag type: cicpType 
This tag defines Coding-Independent Code Points (CICP) for video signal type identification. 
The colour encoding specified by the CICP tag content shall be equivalent to the data colour space encoding 
represented by this ICC profile. 
NOTE The ICC colour transform cannot match every possible rendering of a CICP colour encoding. 
This tag may be present when the data colour space in the profile header is RGB, YCbCr, or XYZ, and the 
profile class in the profile header is Input or Display. The tag shall not be present for other data colour spaces 
or profile classes indicated in the profile header. 
9.2.18 colorantOrderTag 
Tag signature: ’clro’ (636C726Fh) 
Permitted tag type: colorantOrderType 
This tag specifies the laydown order of colorants. 
9.2.19 colorantTableTag 
Tag signature: ’clrt’ (636C7274h) 
Permitted tag type: colorantTableType 
This tag identifies the colorants used in the profile by a unique name and set of PCSXYZ or PCSLAB values. 
When used in DeviceLink profiles only the PCSLAB values shall be permitted. 
9.2.20 colorantTableOutTag 
Tag signature: ‘clot’ (636C6F74h)  
Permitted tag type: colorantTableType  
This tag identifies the colorants used in the profile by a unique name and set of PCSLAB values. This tag is 
used for DeviceLink profiles only. 
9.2.21 colorimetricIntentImageStateTag 
Tag signature: ‘ciis’ (63696973h) 
Permitted tag type: signatureType 
This tag indicates the image state of PCS colorimetry produced using the colorimetric intent transforms. If 
present, the colorimetricIntentImageStateTag shall specify one of the ICC-defined image states shown in 
Table 26 and described herein. Other image state specifications are reserved for future ICC use. 
NOTE 1 
When the state of the image colorimetry represented in the PCS is different from that of the image data in the 
file, the colorimetric intent image state includes the word “estimates”. This will be the case when transformation of the image 
file data to colorimetry is not fully deterministic. 
EXAMPLE 
If the spectral sensitivities of a digital camera sensor (or photographic film) are not a linear transform of the 
CIE XYZ colour matching functions, there will not be a single “correct” transform to focal plane colorimetry.

Table 26 — colorimetricIntentImageStateTag signatures 
Colorimetric intent image state 
Signature 
Hex encoding 
Scene colorimetry estimates 
'scoe' 
73636F65h 
Scene appearance estimates 
'sape' 
73617065h 
Focal plane colorimetry estimates 
'fpce' 
66706365h 
Reflection hardcopy original colorimetry 
‘rhoc’ 
72686F63h 
Reflection print output colorimetry 
‘rpoc’ 
72706F63h 
 
The tag value 'scoe' (scene colorimetry estimates) shall indicate that colorimetry in the PCS represents 
estimates of the colorimetry of the scene, as viewed from the capture point, chromatically adapted from the 
scene adopted white chromaticity to the PCS D50 adopted white chromaticity. With the media-relative 
colorimetric intent, the colorimetry is relative to the scene encoding maximum white (after chromatic adaptation). 
With the ICC-absolute colorimetric intent, the colorimetry is relative to the scene adopted white (after chromatic 
adaptation). The scene colorimetry estimates can result from a real scene, a synthetically generated scene, an 
edited scene, or some combination of these, but shall be interpreted as actual scene colorimetry for subsequent 
processing. When this image state is specified, the actual scene viewing conditions, including the adopted white, 
shall be specified in the viewingConditionsTag. 
For scene colorimetry estimates, the mediaWhitePointTag is populated with the XYZ tristimulus values of the 
scene encoding maximum white, normalized to be relative to the scene adopted white (perfect diffuser), and 
then converted to the corresponding tristimulus values for the D50 PCS white point using the 
chromaticAdaptationTag matrix (if required). The scene adopted white Y value is normalized to 1,0; the 
mediaWhitePointTag Y value is relative to the scene adopted white Y value and can be larger than 1,0. 
NOTE 2 
The un-normalized adopted white values are stored in the illuminant field in the ViewingConditionsTag. 
NOTE 3 
Since the media white point Y value can be larger than 1,0, brighter than diffuse white colours (e.g. specular 
highlights) can be represented. 
The tag value 'sape' (scene appearance estimates) shall indicate that colorimetry in the PCS represents 
estimates of the appearance of the scene, as viewed from the capture point, fully adapted to the ISO 3664 P2 
viewing conditions. With the media relative colorimetric intent, the corresponding colorimetry is relative to the 
scene encoding maximum white (after adaptation). With the ICC-absolute colorimetric intent, the corresponding 
colorimetry is relative to the scene adopted white (after adaptation). The scene appearance estimates may 
result from a real scene, a synthetically generated scene, an edited scene, or some combination of these, but 
shall be interpreted as scene appearance estimates for an actual scene in subsequent processing. When this 
image state is specified, the ISO 3664 P2 viewing conditions shall be specified in the viewing conditions tag. 
For scene appearance estimates, the mediaWhitePointTag is populated with the XYZ tristimulus values of the 
scene encoding maximum white, normalized to be relative to the scene adopted white (perfect diffuser), and 
then converted to the corresponding tristimulus values for the D50 PCS white point using the 
chromaticAdaptationTag matrix (if required). The scene adopted white Y value is normalized to 1,0; the 
mediaWhitePointTag Y value is relative to the scene adopted white Y value and can be larger than 1,0. 
NOTE 4 
Since the media white point Y value can be larger than 1,0, brighter than diffuse white colours can be represented 
(e.g. specular highlights). 
The tag value 'fpce' (focal plane colorimetry estimates) shall indicate that colorimetry in the PCS represents 
estimates of the colorimetry of the light present at the focal plane of a camera (digital or film), chromatically 
adapted from the focal plane adopted white chromaticity to the PCS D50 adopted white chromaticity. With the 
media relative colorimetric intent, the colorimetry is relative to the focal-plane encoding maximum white (after 
chromatic adaptation). With the ICC-absolute colorimetric intent, the colorimetry is relative to the focal plane 
adopted white (after chromatic adaptation). The focal plane colorimetry may result from a real scene, a 
synthetically generated scene, an edited scene, or some combination of these, but shall be interpreted as focal 
plane colorimetry for subsequent processing. When this colorimetric intent image state is specified, the actual 
focal plane viewing conditions, including the adopted white, shall be specified in the viewing conditions tag.

For focal plane colorimetry estimates, the mediaWhitePointTag is populated with the XYZ tristimulus values of 
the focal plane encoding maximum white, normalized to be relative to the focal plane adopted white (perfect 
diffuser), and then converted to the corresponding tristimulus values for the D50 PCS white point using the 
chromaticAdaptationTag matrix (if required). The focal plane adopted white Y value is normalized to 1,0; the 
mediaWhitePointTag Y value is relative to the focal plane adopted white Y value and can be larger than 1,0. 
NOTE 5 
The effects of any optics in or attached to the camera are included in the focal plane colorimetry estimates; this 
includes lens flare, filters, etc. 
NOTE 6 
The un-normalized adopted white values are stored in the illuminant field in the viewing conditions tag. 
NOTE 7 
Since the media white point Y value can be larger than 1,0, brighter than diffuse white colours can be represented 
(e.g. specular highlights). 
The tag value 'rhoc' (reflection hardcopy original colorimetry) shall indicate that colorimetry in the PCS 
represents the colorimetry of a reflection hardcopy original that has been digitally scanned, and chromatically 
adapted from the scanner adopted white chromaticity to the PCS D50 adopted white chromaticity. With the 
media relative colorimetric intent, the colorimetry is normalized relative to the scan condition encoding maximum 
white after chromatic adaptation to D50. With the ICC-absolute colorimetric intent, the colorimetry is relative to 
the perfect reflecting diffuser after chromatic adaptation to D50. When this colorimetric intent image state is 
specified, the scan illumination conditions, including the adopted white, shall be specified in the viewing 
conditions tag and the chromatic adaptation shall be specified in the chromaticAdaptationTag. 
NOTE 8 
The un-normalized adopted white values are stored in the illuminant field in the viewing conditions tag. 
The tag value 'rpoc' (reflection print output colorimetry) shall indicate that colorimetry in the PCS represents the 
colorimetry of reflection print output, after chromatic adaptation from the print viewing condition adopted white 
chromaticity to the PCS D50 adopted white chromaticity. With the media relative colorimetric intent, the 
colorimetry is normalized relative to the print medium white point, measured under the actual print viewing 
conditions. With the ICC-absolute colorimetric intent, the colorimetry is relative to the perfect reflecting diffuser 
after chromatic adaptation to D50. When this colorimetric intent image state is specified, the print viewing 
conditions, including the adopted white, shall be specified in the viewing conditions tag, and the chromatic 
adaptation shall be specified in the chromaticAdaptationTag. 
NOTE 9 
The un-normalized adopted white values are stored in the illuminant field in the viewing conditions tag. 
9.2.22 copyrightTag 
Tag signature: ‘cprt’ (63707274h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag contains the text copyright information for the profile. 
9.2.23 deviceMfgDescTag 
Tag signature: ‘dmnd’ (646D6E64h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the device manufacturer for 
display. The content of this structure is described in 10.13. 
9.2.24 deviceModelDescTag 
Tag signature: ‘dmdd’ (646D6464h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the device model for display. 
The content of this structure is described in 10.13.