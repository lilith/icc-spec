# 0.126 deviceMfgDescTag 

focal plane colorimetry for subsequent processing. When this colorimetric intent image state is specified, the 
actual focal plane viewing conditions, including the adopted white, shall be specified in the viewing conditions 
tag. 
For focal plane colorimetry estimates, the mediaWhitePointTag is populated with the XYZ tristimulus values of 
the focal plane encoding maximum white, normalized to be relative to the focal plane adopted white (perfect 
diffuser), and then converted to the corresponding tristimulus values for the D50 PCS white point using the 
chromaticAdaptationTag matrix (if required). The focal plane adopted white Y value is normalized to 1,0; the 
mediaWhitePointTag Y value is relative to the focal plane adopted white Y value and can be larger than 1,0. 
NOTE 5 
The effects of any optics in or attached to the camera are included in the focal plane colorimetry estimates; 
this includes lens flare, filters, etc. 
NOTE 6 
The un-normalized adopted white values are stored in the illuminant field in the viewing conditions tag. 
NOTE 7 
Since the media white point Y value can be larger than 1,0, brighter than diffuse white colours can be 
represented (e.g. specular highlights). 
The tag value 'rhoc' (reflection hardcopy original colorimetry) shall indicate that colorimetry in the PCS 
represents the colorimetry of a reflection hardcopy original that has been digitally scanned, and chromatically 
adapted from the scanner adopted white chromaticity to the PCS D50 adopted white chromaticity. With the 
media relative colorimetric intent, the colorimetry is normalized relative to the scan condition encoding 
maximum white after chromatic adaptation to D50. With the ICC-absolute colorimetric intent, the colorimetry is 
relative to the perfect reflecting diffuser after chromatic adaptation to D50. When this colorimetric intent image 
state is specified, the scan illumination conditions, including the adopted white, shall be specified in the 
viewing conditions tag and the chromatic adaptation shall be specified in the chromaticAdaptationTag. 
NOTE 8 
The un-normalized adopted white values are stored in the illuminant field in the viewing conditions tag. 
The tag value 'rpoc' (reflection print output colorimetry) shall indicate that colorimetry in the PCS represents 
the colorimetry of reflection print output, after chromatic adaptation from the print viewing condition adopted 
white chromaticity to the PCS D50 adopted white chromaticity. With the media relative colorimetric intent, the 
colorimetry is normalized relative to the print medium white point, measured under the actual print viewing 
conditions. With the ICC-absolute colorimetric intent, the colorimetry is relative to the perfect reflecting diffuser 
after chromatic adaptation to D50. When this colorimetric intent image state is specified, the print viewing 
conditions, including the adopted white, shall be specified in the viewing conditions tag, and the chromatic 
adaptation shall be specified in the chromaticAdaptationTag. 
NOTE 9 
The un-normalized adopted white values are stored in the illuminant field in the viewing conditions tag. 
9.2.21 copyrightTag 
Tag signature: ‘cprt’ (63707274h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag contains the text copyright information for the profile. 
9.2.22 deviceMfgDescTag 
Tag signature: ‘dmnd’ (646D6E64h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the device manufacturer for 
display. The content of this structure is described in 10.13.

9.2.23 deviceModelDescTag 
Tag signature: ‘dmdd’ (646D6464h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the device model for display. 
The content of this structure is described in 10.13. 
9.2.24 DToB0Tag 
Tag signature ‘D2B0’ (44324230h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB0Tag. As with the AToB0Tag, it 
defines a transform to achieve a perceptual rendering. The processing mechanism is described in 
multiProcessElementsType (see 10.14). 
9.2.25 DToB1Tag 
Tag signature ‘D2B1’ (44324231h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB1Tag. As with the AToB1Tag, it 
defines a transform to achieve a media-relative colorimetric rendering. The processing mechanism is 
described in multiProcessElementsType (see 10.14). 
9.2.26 DToB2Tag 
Tag signature ‘D2B2’ (44324232h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB2Tag. As with the AToB2Tag, it 
defines a transform to achieve a saturation rendering. The processing mechanism is described in 
multiProcessElementsType (see 10.14). 
9.2.27 DToB3Tag 
Tag signature ‘D2B3’ (44324233h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, 
output range and transform, and provides a means to override the AToB1Tag with associated ICC-absolute 
colorimetric rendering intent processing. As with the AToB1Tag and associated ICC-absolute colorimetric 
rendering intent processing, it defines a transform to achieve an ICC-absolute colorimetric rendering. The 
processing mechanism is described in multiProcessElementsType (see 10.14). 
9.2.28 gamutTag 
Tag signature: ‘gamt’ (67616D74h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType