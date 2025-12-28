# 7.2.16 Device attributes field (bytes 56 to 63)

The device attributes field shall contain flags used to identify attributes unique to the particular device 
setup for which the profile is applicable. The least‐significant 32 bits of this 64‐bit value are defined by 
the ICC. Bit usage shall be used as shown in Table 19. 
Table 19 — Device attributes 
Bit position 
Field length 
(bits) 
Attribute

Reflective (0) or transparency (1) 

Glossy (0) or matte (1) 

Media polarity, positive (0) or negative (1) 

Colour media (0), black and white media (1) 

Paper/paperboard (0), non‐paper‐based (1) 

Non‐textured (0), textured (1) 

Isotropic (0), non‐isotropic (1) 

Non self‐luminous (0) or self‐luminous (1) 
8 to 31 

Reserved (set to binary zero) 
32 to 63 

Use not defined by ICC (vendor specific) 
NOTE 
Notice that bit 0 to bit 6 describe the media, not the device. For example, a profile for a colour scanner 
that has been loaded with black and white film has bit 3 set on, regardless of the value in the data colour space field 
(see 7.2.8). If the media is not inherently "colour" or "black and white" (such as the paper in an inkjet printer), the 
reproduction takes on the property of the device. Thus, an inkjet printer loaded with a colour ink cartridge can be 
thought to have "colour" media.