# 9.2.88 HdrToSdr3Tag

Tag signature: ‘H2S3’ (48325333h) 
Permitted tag type: multiProcessElementsType. 
This tag defines a transform that converts extended (HDR) PCS encoding to non‐extended (SDR) PCS 
encoding which may involve tone mapping. For most profile classes it defines a transform associated with 
the absolute rendering intent. The processing mechanisms are described in multiProcessElementsType 
(see 10.2.16). 
This tag represents an optional extension to the associated colorimetric rendering intent transform 
AToBxTag (see 8.14.2) or MToBxTag (see 8.14.7) in a profile for conversion from HDR to SDR when 
needed.  The use of this tag shall be indicated when bit 3 is set in the profile flags field (bytes 44 to 47) of 
the profile header (see 7.2.13) and the same bit is NOT set in the immediately succeeding profile. 
When this tag is used it shall be applied immediately after the associated A2BxTag or M2BxTag is applied 
and before PCS processing is performed going into any transform application of the succeeding connected 
profile. 
9.2.89 multiplexDefaultValuesTag 
Tag signature: ‘mdv ’ (6d647620h). 
Permitted tag types: uInt8ArrayType, uInt16ArrayType, float16ArrayType, float32ArrayType”. 
The multiplexDefaultValuesTag defines a default multiplex channel value for each multiplex channel 
identified in the multiplexTypeArrayTag. The default values shall be used for processing by the 
destination profile when the source profile does contain the multiplex channel identifier in its 
multiplexTypeArrayTag. 
The encoding of integer based values shall be interpreted as a logical 0,0 to 1,0 when processed by the 
MToA0Tag, MToB0Tag, MToB1Tag, MToB2Tag, MToB3Tag, MToS0Tag, MToS1Tag, MToS2Tag, or 
MToS3Tag. Floating point values shall be directly used by the MToA0Tag, MToB0Tag, MToB1Tag, 
MToB2Tag, MToB3Tag, MToS0Tag, MToS1Tag, MToS2Tag, or MToS3Tag. 
The multiplexDefaultValuesTag is optional, and if not present then a default value of 0,0 shall be used for 
processing when source multiplex channel data are not available. 
The number of array entries in a multiplexDefaultValuesTag shall be the same as the number of multiplex 
colour channels indicated by the signature used in the MCS profile header field. 
9.2.90 multiplexTypeArrayTag 
Tag signature: ‘mcta’ (6d637461h). 
Permitted tag type: tagArray of utf8Type. 
tagArray type signature: ‘mcta’ (6d637461h). 
The multiplexTypeArrayTag defines a multiplex channel type name for each channel in the MCS for the 
purpose of profile connection. 
MCS connection between profiles is performed by passing multiplex channel values between channels 
that have identical multiplex channel type identifications. Channels with a multiplex channel type in the 
source profile that are not in the destination profile are ignored. Channels with multiplex channel types 
in the destination profile that are not in the source profile are processed with a multiplex channel value 
of zero. 
NOTE 
The order of multiplex channel identification of connected profiles does not need to be the same. 
Each multiplex channel type name shall be unique within a multiplexTypeArrayTag.

Matching of multiplex channel type names shall be case sensitive. 
The number of sub‐tag entries in a multiplexTypeArrayTag shall be the same as the number of multiplex 
colour channels indicated by the signature used in the MCS profile header field. 
9.2.91 measurementInfoTag 
Tag signature: ‘minf’ (6d696e66h). 
Permitted tag type: tagStructType of type measurementInfo. 
This tag defines measurement conditions for the colorimetric and/or spectral PCS (defined by PCS or 
spectralPCS fields of the profile header respectively). If this tag is not present the measurement 
conditions shall be assumed to have white backing, zero flare, 0°:45° geometry, using M1 illumination 
(ISO 13655). 
NOTE 
Unless otherwise specified, this tag is informative only with no CMM processing associated with the 
contents of this tag. 
9.2.92 measurementInputInfoTag 
Tag signature: ‘miin’ (6d69696eh). 
Permitted tag type: tagStructType of type measurementInfo. 
This tag defines measurement information for measurements related to values on input side of abstract 
profiles (defined by device field of the profile header). This tag may therefore only be present if the profile 
is an abstract profile. 
If this tag is not present the measurement conditions shall be assumed to have white backing, zero flare, 
0°:45° geometry, using M1 illumination (ISO 13655). 
NOTE 
Unless otherwise specified, this tag is informative only with no CMM processing associated with the 
contents of this tag. 
9.2.93 mediaWhitePointTag 
Tag signature: ‘wtpt’ (77747074h). 
Permitted tag type: XYZType. 
This tag, which is used for generating the ICC‐absolute colorimetric intent, specifies the chromatically 
adapted nCIEXYZ tristimulus values of the media white point. It is used for generating either the ICC‐
absolute colorimetric intent using an ICC‐relative intent tag when an ICC‐absolute colorimetric intent tag 
is not used or the ICC‐relative colorimetric intent using an ICC‐absolute intent tag when an ICC‐relative 
colorimetric intent tag is not used. When the measurement data used to create the profile were specified 
relative to an adopted white with a chromaticity different from that of the PCS adopted white, the media 
white point nCIEXYZ values shall be adapted to be relative to the PCS adopted white chromaticity using 
the chromaticAdaptationTag matrix, before recording in the tag. 
It is recommended that the PCC (see 6.3.2) be configured so that the PCS uses the measurement data 
white chromaticity. 
9.2.94 metadataTag 
Tag signature: ‘meta’ (6d657461h). 
Permitted tag type: dictType. 
This tag contains a set of metadata items for the profile.

The names and values in the set shall be taken from the ICC metadata registry, available on the ICC 
website (http://www.color.org). Display elements should be taken from the metadata registry, as this 
provides common localizations.