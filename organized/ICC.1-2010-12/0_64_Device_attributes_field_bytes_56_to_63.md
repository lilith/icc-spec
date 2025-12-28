# 0.64  Device attributes field (bytes 56 to 63

7.2.9 Profile file signature field (bytes 36 to 39) 
The profile file signature field shall contain the value “acsp” (61637379h) as a profile file signature. 
7.2.10 Primary platform field (bytes 40 to 43) 
This field may be used to identify the primary platform/operating system framework for which the profile was 
created. The primary platforms that have been identified, and the signatures that shall be used are shown in 
Table 20. If there is no primary platform identified, this field shall be set to zero (00000000h). 
Table 20 — Primary platforms 
Primary platform 
Signature 
Hex encoding 
Apple Computer, Inc. 
‘APPL’ 
4150504Ch 
Microsoft Corporation 
‘MSFT’ 
4D534654h 
Silicon Graphics, Inc. 
‘SGI ’ 
53474920h 
Sun Microsystems, Inc. 
‘SUNW’ 
53554E57h 
 
7.2.11 Profile flags field (bytes 44 to 47) 
The profile flags field shall contain flags to indicate various hints for the CMM such as distributed processing 
and caching options. The least-significant 16 bits are reserved for the ICC. Flags in bit positions 0 and 1 shall 
be used as indicated in Table 21. Annex B describes embedding device profiles within EPS, TIFF, JFIF and 
GIF image files. 
Table 21 — Profile flags 
Bit 
position 
Field length 
bits 
Field contents 

Embedded profile (0 if not embedded, 1 if embedded in file) 

Profile cannot be used independently of the embedded colour data 
(set to 1 if true, 0 if false) 
 
7.2.12 Device manufacturer field (bytes 48 to 51) 
This field may be used to identify a device manufacturer. If used the signature shall match the signature 
contained in the appropriate section of the ICC signature registry found at www.color.org (see Clause 5). If not 
used this field shall be set to zero (00000000h). 
7.2.13 Device model field (bytes 52 to 55) 
This field may be used to identify a device model. If used the signature shall match the signature contained in 
the appropriate section of the ICC signature registry found at www.color.org (see Clause 5). If not used this 
field shall be set to zero (00000000h). 
7.2.14 Device attributes field (bytes 56 to 63) 
The device attributes field shall contain flags used to identify attributes unique to the particular device setup 
for which the profile is applicable. The least-significant 32 bits of this 64-bit value are defined by the ICC. Bit 
usage shall be used as shown in Table 22.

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