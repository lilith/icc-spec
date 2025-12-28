# 9.2.45 BToD3Tag

Tag signature ‘B2D3’ (42324433h).

Permitted tag types: multiProcessElementsType. 
This tag defines a colour transform from a spectrally‐based PCS (determined by the spectralPCS and PCS 
fields in the header) to Device. The spectralPCS header field shall be non‐zero when this tag is present. 
This tag defines a spectrally‐based PCS to device transform with the spectral PCS defined by the 
spectralPCS, spectralRange, and biSpectralRange fields in the profile header. It supports float32Number‐
encoded input range, output range and transform. As with the BToA0Tag, it defines a transform to achieve 
an 
absolute 
rendering 
(see 
Table 30). 
The 
processing 
mechanism 
is 
described 
in 
multiProcessElementsType (see 10.2.16). 
If this tag is not present then absolute processing shall be performed by adjusting the PCS values by the 
media white point and then using the relative rendering BToD1Tag. 
9.2.46 calibrationDateTimeTag 
Tag signature: ‘calt’ (63616C74h). 
Permitted tag type: dateTimeType. 
Profile calibration date and time. This allows applications and utilities to verify if this profile matches a 
vendor’s profile and how recently calibration has been performed. 
9.2.47 charTargetTag 
Tag signature: ‘targ’ (74617267h). 
Permitted tag type: utf8Type or utf8ZipType. 
This tag contains the name of the registered characterization data set, or it contains the measurement 
data for a characterization target. This tag is provided so that distributed utilities can identify the 
underlying characterization data, create transforms "on the fly" or check the current performance against 
the original device performance. 
The first seven characters of the text shall identify the nature of the characterization data. 
If the first seven characters are "ICCHDAT", then the remainder of the text shall be a single space followed 
by the Reference Name of a characterization data set in the Characterization Data Registry maintained by 
ICC, and terminated with a NULL byte (00h). The Reference Name in the text shall match exactly 
(including case) the Reference Name in the registry, which may be found on the ICC website 
(http://www.color.org). 
If the first seven characters match one of the identifiers defined in an ANSI or ISO standard, then the tag 
embeds the exact data file format defined in that standard. Each of these file formats contains an 
identifying character string as the first seven characters of the format, allowing an external parser to 
determine which data file format is being used. This provides the facilities to include a wide range of 
targets using a variety of measurement specifications in a standard manner. 
9.2.48 cicpTag 
Tag signature: ‘cicp’ (63696370h) 
Permitted tag type: cicpType 
This tag defines Coding‐Independent Code Points (CICP) for video signal type identification. 
The colour encoding specified by the CICP tag content shall be equivalent to the data colour space 
encoding represented by this ICC profile. 
NOTE The ICC colour transform cannot match every possible rendering of a CICP colour encoding.

This tag may be present when the data colour space in the profile header is RGB, YCbCr, or XYZ, and the 
profile class in the profile header is Input or Display. The tag shall not be present for other data colour 
spaces or profile classes indicated in the profile header. 
9.2.49 colorEncodingParamsTag 
Tag Signature: ‘cept’ (63657074h). 
Tag Type: tagStructType of type colorEncodingParamsStructure. 
The colorEncodingParamsTag is defined using a colorEncodingParamsStructure. Element members in 
this structure are assumed to be overrides of parameters assumed by the encoding reference name. 
9.2.50 colorSpaceNameTag 
Tag Signature: 'csnm' (63736e6dh). 
Tag Type: utf8Type. 
This tag defines the reference name for the three component colour encoding when the profile uniquely 
defines all the necessary parameters for the encoding. This occurs when the referenceNameTag solely 
contains the text “ISO 22028‐1” (quotes excluded). 
If the referenceNameTag does not solely contain the text “ISO 22028‐1” then the colorSpaceNameTag 
shall contain the same text as the referenceNameTag (if the profile is present). 
9.2.51 colorantOrderTag 
Tag signature: ’clro’ (636C726Fh). 
Permitted tag type: colorantOrderType. 
This tag specifies the laydown order of colorants associated with the data colour space field in the profile 
header (see 7.2.8) when the data colour space field is either an xCLR where x is a hexadecimal value from 
1 to F, or has a signature representation of “ncXXXX” where X is a hexadecimal value from 1 to FFFF. 
9.2.52 colorantOrderOutTag 
Tag signature: ’cloo’ (636c6f6fh). 
Permitted tag type: colorantOrderType. 
This tag specifies the laydown order of colorants associated with the PCS field in the profile header (see 
7.2.8) when the PCS field is either an xCLR where x is a hexadecimal value from 1 to F, or has a signature 
representation of “ncXXXX” where X is a hexadecimal value from 1 to FFFF. This tag is used for DeviceLink 
profiles only. 
9.2.53 colorantInfoTag 
Tag signature: 'clin' (636c696eh). 
Permitted tag type: tagArrayType with an array type identifier of ‘cinf’ (63696e66h). 
This tag identifies the colorants associated with the data colour space field header (see 7.2.8) when the 
data colour space field is either an xCLR where x is a hexadecimal value from 1 to F, or has a signature 
representation of “ncXXXX” where X is a hexadecimal value from 1 to FFFF. The colorant information is 
provided as an array of colorantInfoStructure elements. Each colorantInfoStructure entry provides a 
name for the colorant and optionally colorimetric or spectral information. See 12.2.2 for a complete 
description of contents and usage of a colorantInfoStructure.

9.2.54 colorantInfoOutTag 
Tag signature: ‘clio’ (636C696fh). 
Permitted tag type: tagArrayType with an array type identifier of ‘cinf’ (63696e66h). 
This tag identifies the colorants associated with the PCS colour space field header (see 7.2.8) when the 
PCS colour space field is either an xCLR where x is a hexadecimal value from 1 to F, or has a signature 
representation of “ncXXXX” where X is a hexadecimal value from 1 to FFFF. The colorant information is 
provided as an array of colorantInfoStructure elements. Each colorantInfoStructure entry provides a 
name for the colorant and optionally colorimetric and/or spectral information. See 12.2.2 for a complete 
description of contents and usage of a colorantInfoStructure. 
This tag is used for DeviceLink profiles only. 
9.2.55 colorimetricIntentImageStateTag 
Tag signature: ‘ciis’ (63696973h). 
Permitted tag type: signatureType. 
This tag is fully specified by ISO 15076‐1 colorimetricIntentImageStateTag. 
This tag indicates the image state of PCS colorimetry produced using the colorimetric intent transforms. 
If present, the colorimetricIntentImageStateTag shall specify one of the ICC‐defined image states shown 
in Table 31 and described herein. Other image state specifications are reserved for future ICC use. 
The notable difference between usage in ISO 15076‐1 and this document is that an arbitrary observer 
and white point can now be associated with the colorimetric PCS using PCC (see 6.3.2) resulting in a 
deprecation of the chromaticAdaptationTag defined in ISO 15076‐1. Therefore, colorimetry for each of 
the states defined by this tag should be directly encoded without the need for chromatic adaptation in the 
colorimetric colour transforms. 
NOTE 1 
When the state of the image colorimetry represented in the PCS is different from that of the image data 
in the file, the colorimetric intent image state includes the word "estimates". This will be the case when 
transformation of the image file data to colorimetry is not fully deterministic. 
EXAMPLE 
If the spectral sensitivities of a digital camera sensor (or photographic film) are not a linear 
transform of the CIE XYZ CMFs, there will not be a single "correct" transform to focal plane colorimetry. 
Table 31 — colorimetricIntentImageStateTag signatures 
Colorimetric intent image state 
Signature 
Hexadecimal 
encoding 
scene colorimetry estimates 
'scoe' 
73636F65h 
scene appearance estimates 
'sape' 
73617065h 
focal plane colorimetry estimates 
'fpce' 
66706365h 
reflection hardcopy original colorimetry 
‘rhoc’ 
72686F63h 
reflection print output colorimetry 
‘rpoc’ 
72706F63h 
The tag value 'scoe' (scene colorimetry estimates) shall indicate that colorimetry in the PCS represents 
estimates of the colorimetry of the scene, as viewed from the capture point. With the media‐relative 
colorimetric intent, the colorimetry is relative to the scene encoding maximum. With the ICC‐absolute 
colorimetric intent, the colorimetry is relative to the scene adopted white. The scene colorimetry can 
result from a real scene, a synthetically generated scene, an edited scene, or some combination of these, 
but shall be interpreted as actual scene colorimetry for subsequent processing. 
For scene colorimetry estimates, the mediaWhitePointTag is populated with the XYZ tristimulus values 
of the scene encoding maximum white, normalized to be relative to the scene adopted white (perfect

diffuser), and then converted to the corresponding tristimulus values for the PCS white. The scene 
adopted white Y value is normalized to 1,0; the mediaWhitePointTag Y value is relative to the scene 
adopted white Y value and can be larger than 1,0. 
NOTE 2 
The un‐normalized adopted white values are stored in the illuminant field in the viewing conditions tag. 
The tag value 'sape' (scene appearance estimates) shall indicate that colorimetry in the PCS represents 
estimates of the appearance of the scene, as viewed from the capture point, fully adapted to the ISO 3664 
P2 viewing conditions. With the media relative colorimetric intent, the corresponding colorimetry is 
relative to the scene encoding maximum white. With the ICC‐absolute colorimetric intent, the 
corresponding colorimetry is relative to the scene adopted white. The scene appearance estimates may 
result from a real scene, a synthetically generated scene, an edited scene, or some combination of these, 
but shall be interpreted as scene appearance estimates for an actual scene in subsequent processing. 
When this image state is specified, the ISO 3664 P2 viewing conditions shall be specified in the spectral 
viewing conditions tag. 
For scene appearance estimates, the mediaWhitePointTag is populated with the XYZ tristimulus values 
of the scene encoding maximum white, normalized to be relative to the scene adopted white (perfect 
diffuser), and then converted to the corresponding tristimulus values for the PCS white point defined in 
the spectral viewing conditions tag. The scene adopted white Y value is normalized to 1,0; the 
mediaWhitePointTag Y value is relative to the scene adopted white Y value and can be larger than 1,0. 
The tag value 'fpce' (focal plane colorimetry estimates) shall indicate that colorimetry in the PCS 
represents estimates of the colorimetry of the light present at the focal plane of a camera (digital or film). 
With the media relative colorimetric intent, the colorimetry is relative to the focal‐plane encoding 
maximum white. With the ICC‐absolute colorimetric intent, the colorimetry is relative to the focal plane 
adopted white. The focal plane colorimetry may result from a real scene, a synthetically generated scene, 
an edited scene, or some combination of these, but shall be interpreted as focal plane colorimetry for 
subsequent processing. When this colorimetric intent image state is specified, the actual focal plane 
viewing conditions, including the adopted white, shall be specified in the spectral viewing conditions tag. 
For focal plane colorimetry estimates, the mediaWhitePointTag is populated with the XYZ tristimulus 
values of the focal plane encoding maximum white, normalized to be relative to the focal plane adopted 
white (perfect diffuser), and then converted to the corresponding tristimulus values for the PCS white 
point (if required). The focal plane adopted white Y value is normalized to 1,0; the mediaWhitePointTag 
Y value is relative to the focal plane adopted white Y value and can be larger than 1,0. 
NOTE 3 
The effects of any optics in or attached to the camera are included in the focal plane colorimetry 
estimates; this includes lens flare and filters. 
NOTE 4 
The un‐normalized adopted white values are stored in the illuminant field in the spectral viewing 
conditions tag. 
The tag value 'rhoc' (reflection hardcopy original colorimetry) shall indicate that colorimetry in the PCS 
represents the colorimetry of a reflection hardcopy original that has been digitally scanned. With the 
media relative colorimetric intent, the colorimetry is normalized relative to the scan condition encoding 
maximum white. With the ICC‐absolute colorimetric intent, the colorimetry is relative to the perfect 
reflecting diffuser. When this colorimetric intent image state is specified, the scan illumination conditions, 
including the adopted white, shall be specified in the spectral viewing conditions. 
NOTE 5 
The un‐normalized adopted white values are stored in the illuminant field in the spectral viewing 
conditions tag. 
The tag value 'rpoc' (reflection print output colorimetry) shall indicate that colorimetry in the PCS 
represents the colorimetry of reflection print output. With the media relative colorimetric intent, the 
colorimetry is normalized relative to the print medium white point, measured under the actual print 
viewing conditions. With the ICC‐absolute colorimetric intent, the colorimetry is relative to the perfect 
reflecting diffuser after chromatic adaptation. When this colorimetric intent image state is specified, the

print viewing conditions, including the adopted white, shall be specified in the spectral viewing 
conditions tag. 
NOTE 6 
The un‐normalized adopted white values are stored in the illuminant field in the spectral viewing 
conditions tag. 
9.2.56 copyrightTag 
Tag signature: ‘cprt’ (63707274h). 
Permitted tag types: multiLocalizedUnicodeType, textType, utf8Type. 
This tag contains the text copyright information for the profile. 
9.2.57 customToStandardPccTag 
Tag signature: 'c2sp' (63327370h). 
Permitted Tag types: multiProcessElementsType 
This tag provides the transform needed to convert from the colorimetry defined by the observer and 
illuminant defined in the spectralViewingConditionsTag to the colorimetry defined by the CIE 1931 
Standard Colorimetric Observer with a D50 illuminant. The multiProcessElementsType structure shall 
define a sequence of one or more transforms that performs this conversion. 
The number of both the input and output channels of the transform shall be three. 
9.2.58 cxfTag 
Tag signature: ‘CxF ’ (43784620). 
Permitted tag type: utf8Type, utf8ZipType. 
This tag contains a Color Exchange Format file. The CxF/X file contains the characterization target and 
corresponding measurement data. The CxF/X file is an XML document and shall be encoded as specified 
by ISO 17972‐1. The CxF/X specification requires that UTF‐8 be used. 
The cxfTag shall contain the characterization set and measurement data used to create the profile. The 
tag may contain any other data that conforms to the CxF/X specification. 
9.2.59 deviceMfgDescTag 
Tag signature: ‘dmnd’ (646D6E64h). 
Permitted tag type: multiLocalizedUnicodeType. 
Structure containing invariant and localizable versions of the device manufacturer for display. The 
content of this structure is described in 10.2.15. 
9.2.60 deviceModelDescTag 
Tag signature: ‘dmdd’ (646D6464h). 
Permitted tag type: multiLocalizedUnicodeType. 
Structure containing invariant and localizable versions of the device model for display. The content of 
this structure is described in 10.2.15. 
9.2.61 directionalAToB0Tag 
Tag signature: ‘dAB0’ (64414230 h). 
Permitted tag types: multiProcessElementsType.

This tag defines the transform to achieve perceptual intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and Device or Colour Encoding to the colorimetric‐based PCS 
specified by the PCS field in the profile header. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
 
 
 
 
 
 
Table 32 — Directional device channel encoding 
Input 
channel 
index 
Channel identification 
Encoding type 

Viewing azimuth angle Φr 
azimuthNumber 

Viewing zenith angle θr 
zenithNumber 

Relative Horizontal Position rx 
horizontalType 

Relative Vertical Position ry 
verticalType 

Device channel 0 
  
… 
… 
  
4+N 
Device channel N−1 
  
The output channels are defined by the encoding implied by the PCS field in the profile header. 
9.2.62 directionalAToB1Tag 
Tag signature: ‘dAB1’ (64414231h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve media‐relative colorimetric intent rendering in relation to 
viewing angles and relative position of a viewing area. Specifically, it describes the colour transform from 
viewing angle and relative position of the viewing area, and Device or Colour Encoding to the 
colorimetric‐based PCS specified by the PCS field in the profile header. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
The output channels are defined by the encoding implied by the PCS field in the profile header.

If this tag is not present then relative directional‐based colorimetric processing shall be performed by 
using the absolute colorimetric directionalAToB3Tag and then adjusting the colorimetric PCS values by 
the media white point. 
9.2.63 directionalfAToB2Tag 
Tag signature: ‘dAB2’ (64414232h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and Device or Colour Encoding to the colorimetric‐based PCS 
specified by the PCS field in the profile header. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
The output channels are defined by the encoding implied by the PCS field in the profile header. 
9.2.64 directionalAToB3Tag 
Tag signature: ‘dAB3’ (64414233h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve absolute intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and Device or Colour Encoding to the colorimetric‐based PCS 
specified by the PCS field in the profile header. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
The output channels are defined by the encoding implied by the PCS field in the profile header. 
If this tag is not present then relative directional‐based colorimetric processing shall be performed by 
using the relative colorimetric directionalAToB1Tag and then adjusting the colorimetric PCS values by 
the media white point. 
9.2.65 directionalBToA0Tag 
Tag signature: ‘dBA0’ (64424130 h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve perceptual intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and colorimetric‐based PCS specified by the PCS field in the profile 
header to Device or Colour Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the directional information and device channels provided to the multiProcessElementsType are shown 
in Table 33.

Table 33 — Directional colorimetric encoding 
Input 
channel 
index 
Channel identification 
Encoding type 

Viewing azimuth angle Φr 
azimuthNumber 

Viewing zenith angle θr 
zenithNumber 

Relative Horizontal Position rx 
horizontalNumber 

Relative Vertical Position ry 
verticalNumber 

PCS channel 0 
  
… 
… 
  
4+N 
PCS channel N−1 
  
The output channels shall be the number of device channels defined by the colorSpace signature in the 
profile header. 
9.2.66 directionalBToA1Tag 
Tag signature: ‘dBA1’ (64424131h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve media‐relative colorimetric intent rendering in relation to 
viewing angles and relative position of a viewing area. Specifically, it describes the colour transform from 
viewing angle and relative position of the viewing area, and colorimetric‐based PCS specified by the PCS 
field in the profile header to Device or Colour Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the directional information and device channels provided to the multiProcessElementsType are shown 
in Table 33. 
The number of output channels shall be the number of device channels defined by the colorSpace 
signature in the profile header. 
If this tag is not present then relative directional‐based colorimetric processing shall be performed by 
first adjusting the colorimetric PCS values by the media white point and then using the absolute 
colorimetric directionalBToA3Tag. 
9.2.67 directionalBToA2Tag 
Tag signature: ‘dBA2’ (64424132h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and colorimetric‐based PCS specified by the PCS field in the profile 
header to Device or Colour Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the directional information and device channels provided to the multiProcessElementsType are shown 
in Table 33.

The number of output channels shall be the number of device channels defined by the colorSpace 
signature in the profile header. 
9.2.68 directionalBToA3Tag 
Tag signature: ‘dBA3’ (64424133h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve absolute intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and colorimetric‐based PCS specified by the PCS field in the profile 
header to Device or Colour Encoding. 
This use of this tag is not defined when the PCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the PCS field in the profile header. The order and encoding 
of the directional information and device channels provided to the multiProcessElementsType are shown 
in Table 33. 
The number of output channels shall be the number of device channels defined by the colorSpace 
signature in the profile header. 
If this tag is not present then relative BRDF‐based colorimetric processing shall be performed by first 
adjusting the colorimetric PCS values by the media white point and then using the relative colorimetric 
brdfAToB1Tag. 
9.2.69 directionalBToD0Tag 
Tag signature: ‘dBD0’ (64424430 h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve perceptual intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and the spectral‐based PCS specified by the spectralPCS field in the 
profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header. The order and 
encoding of the directional information and device channels provided to the multiProcessElementsType 
are shown in Table 34. 
Table 34 — Directional spectral encoding 
Input channel 
index 
Channel identification 
Encoding type 

Viewing azimuth angle Φr 
azimuthNumber 

Viewing zenith angle θr 
zenithNumber 

Relative Horizontal Position rx 
horizontalNumber 

Relative Vertical Position ry 
verticalNumber 

Spectral PCS channel 0 
  
… 
… 
  
4+N 
Spectral PCS channel N−1

The number of output channels shall be the number of channels implied by the colorSpace signature in 
the profile header. 
9.2.70 directionalBToD1Tag 
Tag signature: ‘dBD1’ (64424431h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve relative intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and the spectral‐based PCS specified by the spectralPCS field in the 
profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header. The order and 
encoding of the directional information and device channels provided to the multiProcessElementsType 
are shown in Table 34. 
The number of output channels shall be the number of channels implied by the colorSpace signature in 
the profile header. 
If this tag is not present then relative BRDF‐based spectral processing shall be performed by first 
adjusting the spectral PCS values by the spectral media white point, and then using the absolute 
brdfDToB3Tag. 
9.2.71 directionalBToD2Tag 
Tag signature: ‘bBD2’ (64424432h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and the spectral‐based PCS specified by the spectralPCS field in the 
profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header. The order and 
encoding of the directional information and device channels provided to the multiProcessElementsType 
are shown in Table 34. The number of output channels shall be the number of channels implied by the 
colorSpace signature in the profile header. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
9.2.72 directionalBToD3Tag 
Tag signature: ‘dBD3’ (64424433h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and the spectral‐based PCS specified by the spectralPCS field in the 
profile header to Device or Colour Encoding. 
This use of this tag is not defined when the spectralPCS field in the profile header is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels defined by the encoding implied by the spectralPCS field in the profile header. The order and

encoding of the directional information and device channels provided to the multiProcessElementsType 
are shown in Table 34. The number of output channels shall be the number of channels implied by the 
colorSpace signature in the profile header. 
If this tag is not present then relative BRDF‐based spectral processing shall be performed by using the 
relative brdfDToB1Tag and then adjusting the spectral PCS values by the spectral media white point. 
9.2.73 directionalDToB0Tag 
Tag signature: ‘dDB0’ (64444230 h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve perceptual intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and Device or Colour Encoding to the spectral‐based PCS specified 
by the spectralPCS field in the profile header. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
9.2.74 directionalDToB1Tag 
Tag signature: ‘dDB1’ (64444231h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve relative intent rendering in relationship viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and Device or Colour Encoding to the spectral‐based PCS specified 
by the spectralPCS field in the profile header. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
If this tag is not present then relative directional‐based spectral processing shall be performed by using 
the absolute directionalDToB3Tag and then adjusting the spectral PCS values by the spectral media white 
point. 
9.2.75 directionalDToB2Tag 
Tag signature: ‘dDB2’ (64444232h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and Device or Colour Encoding to the spectral‐based PCS specified 
by the spectralPCS field in the profile header. 
This use of this tag is not defined when the spectralPCS tag is set to zero.

The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
9.2.76 directionalDToB3Tag 
Tag signature: ‘dDB3’ (64444233h). 
Permitted tag types: multiProcessElementsType. 
This tag defines the transform to achieve saturation intent rendering in relation to viewing angles and 
relative position of a viewing area. Specifically, it describes the colour transform from viewing angle and 
relative position of the viewing area, and Device or Colour Encoding to the spectral‐based PCS specified 
by the spectralPCS field in the profile header. 
This use of this tag is not defined when the spectralPCS tag is set to zero. 
The number of input channels to the multiProcessElementsType‐based tag shall be four plus the number 
of channels implied by the colorSpace signature in the profile header. The order and encoding of the 
directional information and device channels provided to the multiProcessElementsType are shown in 
Table 32. 
The output channels are defined by the encoding implied by the spectralPCS field in the profile header. 
If this tag is not present then relative directional‐based spectral processing shall be performed by using 
the relative directionalDToB1Tag and then adjusting the spectral PCS values by the spectral media white 
point.