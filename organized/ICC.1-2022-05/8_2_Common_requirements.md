# 8.2 Common requirements

With the exception of DeviceLink profiles, all profiles shall contain the following tags: 
 profileDescriptionTag (see 9.2.41); 
 copyrightTag (see 9.2.21); 
 mediaWhitePointTag (see 9.2.34);

 chromaticAdaptationTag, when the measurement data used to calculate the profile was specified for an 
adopted white with a chromaticity different from that of the PCS adopted white (see 9.2.15). 
NOTE 
A DeviceLink profile is not required to have either a mediaWhitePointTag or a chromaticAdaptationTag. 
If the image state produced in the PCS using the ICC-absolute or media-relative colorimetric rendering intents 
is 
not 
picture-referred, 
the 
colorimetricIntentImageStateTag 
should 
be 
included. 
If 
the 
colorimetricIntentImageStateTag is not included, colorimetry represented in the PCS should be interpreted to 
be picture-referred, with the media class as indicated in the profile header attributes. 
For all profiles it is permissible to reference the same tag data for all rendering intents, and to use the 
media-relative colorimetric intent tag when ICC-absolute colorimetry is specified.