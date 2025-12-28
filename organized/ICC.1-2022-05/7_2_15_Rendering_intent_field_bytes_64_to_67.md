# 7.2.15 Rendering intent field (bytes 64 to 67)

The rendering intent field shall specify the rendering intent which should be used (or, in the case of a DeviceLink 
profile, was used) when this profile is (was) combined with another profile. In a sequence of more than two 
profiles, it applies to the combination of this profile and the next profile in the sequence and not to the entire 
sequence. Typically, the user or application will set the rendering intent dynamically at runtime or embedding 
time. Therefore, this flag may not have any meaning until the profile is used in some context, e.g. in a DeviceLink 
or an embedded source profile. 
The field is a uInt32Number in which the least-significant 16 bits shall be used to encode the rendering intent. 
The most significant 16 bits shall be set to zero (0000h). 
The defined rendering intents are perceptual, media-relative colorimetric, saturation and ICC-absolute 
colorimetric. These shall be identified using the values shown in Table 23. 
Table 23 — Rendering intents 
Rendering intent 
Value 
Perceptual 

Media-relative colorimetric 

Saturation 

ICC-absolute colorimetric