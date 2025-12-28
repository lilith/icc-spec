# 0.67  Profile creator field (bytes 80 to 83) 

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

7.2.18 Profile ID field (bytes 84 to 99) 
This field, if not zero (00h), shall hold the Profile ID. The Profile ID shall be calculated using the MD5 
fingerprinting method as defined in Internet RFC 1321. The entire profile, whose length is given by the size 
field in the header, with the profile flags field (bytes 44 to 47, see 7.2.11), rendering intent field (bytes 64 to 67, 
see 7.2.15), and profile ID field (bytes 84 to 99) in the profile header temporarily set to zeros (00h), shall be 
used to calculate the ID. A profile ID field value of zero (00h) shall indicate that a profile ID has not been 
calculated. 
It is suggested that profile creators compute and record a profile ID. 
7.2.19 Reserved field (bytes 100 to 127) 
This field of the profile header is reserved for future ICC definition and shall be set to zero. 
7.3 Tag table 
7.3.1 Overview 
The tag table acts as a table of contents for the tags and an index into the tag data element in the profiles. It 
shall consist of a 4-byte entry that contains a count of the number of tags in the table followed by a series of 
12-byte entries with one entry for each tag. The tag table therefore contains 4+12n bytes where n is the 
number of tags contained in the profile. The entries for the tags within the table are not required to be in any 
particular order nor are they required to match the sequence of tag data element within the profile. 
Each 12-byte tag entry following the tag count shall consist of a 4-byte tag signature, a 4-byte offset to define 
the beginning of the tag data element, and a 4-byte entry identifying the length of the tag data element in 
bytes. Table 24 illustrates the structure for this tag table. 7.3.2 to 7.3.5 specify the position and content of the 
entries composing the tag table. 
Table 24 — Tag table structure 
Byte offset a 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

Tag count (n) 
 
4 to 7 

Tag Signature 
 
8 to 11 

Offset to beginning of tag data element 
ulnt32Number 
12 to 15 

Size of tag data element 
ulnt32Number 
16 to (12n+3) 
12(n−1) 
Signature, offset and size respectively of 
subsequent n−1 tags 
 
n is the number of tags contained in the profile  
a 
The byte offset shown in this table is with respect to the 128-byte header. Thus the tag table starts at byte 
position 128. 
 
7.3.2 Tag count (byte position 0 to 3) 
Byte positions 0 to 3 shall specify the number of tags contained in the tag table, encoded as a uInt32Number. 
7.3.3 Tag signature (byte position 4 to 7 and repeating) 
Byte positions 4 to 7 (and repeating at 12-byte intervals) shall specify the signature of a tag listed in Clause 10, 
or of a private tag. Signatures of private tags shall be registered with the ICC as defined in Clause 5.