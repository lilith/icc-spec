# 6.1.7 Primary Platform signature

File Format for Color Profiles
© 2001 ICC
– 15 –
Spec ICC.1:2001-04
6.1.6  Profile Connection Space signature 
The encoding is such that:
When the profile is a DeviceLink profile, the Profile Connection Space Signature is taken from the Color
Space Signatures table. (See 6.1.5)
6.1.7  Primary Platform signature
Signature to indicate the primary platform/operating system framework for which the profile was created.
The encoding is such that:
If there is no primary platform, this field should be set to zero.
5colorData
‘5CLR’
35434C52h
6colorData
‘6CLR’
36434C52h
7colorData
‘7CLR’
37434C52h
8colorData
‘8CLR’
38434C52h
9colorData
‘9CLR’
39434C52h
10colorData
‘ACLR’
41434C52h
11colorData
‘BCLR’
42434C52h
12colorData
‘CCLR’
43434C52h
13colorData
‘DCLR’
44434C52h
14colorData
‘ECLR’
45434C52h
15colorData
‘FCLR’
46434C52h
Table 14 — Profile connection space signature 
Profile Connection Color Space
Signature
Hex Encoding
XYZData
‘XYZ ’
58595A20h
labData
‘Lab ’
4C616220h
Table 15 — Primary platform signature
Primary Platform
Signature
Hex Encoding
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
Taligent, Inc.
‘TGNT’
54474E54h
Table 13 — Color space signature  (Part 2 of 2)

File Format for Color Profiles
© 2001 ICC
– 16 –
Spec ICC.1:2001-04
6.1.8  Profile flags 
Flags to indicate various hints for the CMM such as distributed processing and caching options. The least-
significant 16 bits are reserved for the ICC.
The encoding is such that:
6.1.9  Device manufacturer and model signatures
The signatures for various manufacturers and models are listed in a separate document (ICC Signatures).
New signatures must be registered with the ICC (see 0.7). 
6.1.10  Attributes
Attributes unique to the particular device setup such as media type. The least-significant 32 bits of this
64-bit value are reserved for the ICC.
The encoding is such that (with “on” having value 1 and “off” having value 0):
Notice that bits 0, 1, 2, and 3 describe the media, not the device. For example, a profile for a color scanner
that has been loaded with black & white film will have bit 3 set on, regardless of the colorspace of the scan-
ner (see 6.1.5).
If the media is not inherently "color" or "black & white" (such as the paper in an inkjet printer), the reproduc-
tion takes on the property of the device. Thus, an inkjet printer loaded with a color ink cartridge can be
thought to have "color" media.
6.1.11  Rendering intent 
Perceptual, media-relative colorimetric, saturation and ICC-absolute colorimetric are the four intents
required to be supported.   The least-significant 16 bits are reserved for the ICC.
Table 16 — Profile flags
Flags
Bit Position
Embedded Profile (0 if not embedded, 1 if embedded in file)

Profile cannot be used independently from the embedded color data 
(set to 1 if true, 0 if false)

Table 17 — Header attributes
Attribute
Bit Position
Reflective (off) or Transparency (on)

Glossy (off) or Matte (on)

Positive (off) or negative (on) media

Color (off) or black & white (on) media