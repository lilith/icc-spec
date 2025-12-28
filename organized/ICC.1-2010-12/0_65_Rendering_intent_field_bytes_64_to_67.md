# 0.65  Rendering intent field (bytes 64 to 67)

Table 22 — Device attributes 
Bit position 
Field length  
bits 
Attribute 

Reflective (0) or transparency (1) 

Glossy (0) or matte (1) 

Media polarity, positive (0) or negative (1) 

Colour media (0), black & white media (1) 
4 to 31 

Reserved (set to binary zero) 
32 to 63 

Use not defined by ICC (vendor specific) 
NOTE 
Notice that bits 0, 1, 2, and 3 describe the media, not the device. For example, a profile for a 
colour scanner that has been loaded with black & white film will have bit 3 set on, regardless of the value in 
the data colour space field (see 7.2.6). If the media is not inherently “colour” or “black & white” (such as the 
paper in an inkjet printer), the reproduction takes on the property of the device. Thus, an inkjet printer loaded 
with a colour ink cartridge can be thought to have “colour” media. 
 
7.2.15 Rendering intent field (bytes 64 to 67) 
The rendering intent field shall specify the rendering intent which should be used (or, in the case of a 
DeviceLink profile, was used) when this profile is (was) combined with another profile. In a sequence of more 
than two profiles, it applies to the combination of this profile and the next profile in the sequence and not to the 
entire sequence. Typically, the user or application will set the rendering intent dynamically at runtime or 
embedding time. Therefore, this flag may not have any meaning until the profile is used in some context, e.g. 
in a DeviceLink or an embedded source profile. 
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

7.2.16 PCS illuminant field (Bytes 68 to 79) 
The PCS illuminant field shall contain the nCIEXYZ values X = 0,964 2, Y = 1,0 and Z = 0,824 9 encoded as 
an XYZNumber. See Annex A for further details. 
NOTE 
These values are the nCIEXYZ values of CIE illuminant D50 
7.2.17 Profile creator field (bytes 80 to 83) 
This field may be used to identify the creator of the profile. If used the signature should match the signature 
contained in the device manufacturer section of the ICC signature registry found at www.color.org. If not used 
this field shall be set to zero (00000000h).