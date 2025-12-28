# 7.2.14 Device attributes field (bytes 56 to 63)

The device attributes field shall contain flags used to identify attributes unique to the particular device setup for 
which the profile is applicable. The least-significant 32 bits of this 64-bit value are defined by the ICC. Bit usage 
shall be used as shown in Table 22. 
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