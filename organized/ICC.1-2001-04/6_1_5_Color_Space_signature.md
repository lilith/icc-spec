# 6.1.5 Color Space signature

File Format for Color Profiles
© 2001 ICC
– 14 –
Spec ICC.1:2001-04
is extremely useful for workflow issues where a combination of device profiles and non-device profiles are
used repeatedly. 
ColorSpace Conversion profiles are used as a convenient method for CMMs to convert between different
non-device color spaces. 
The Abstract color profiles provide a generic method for users to make subjective color changes to images
or graphic objects by transforming the color data within the PCS. 
Named Color profiles can be thought of as sibling profiles to device profiles.  For a given device there
would be one or more device profiles to handle process color conversions and one or more named color
profiles to handle named colors.  There might be multiple named color profiles to account for different con-
sumables or multiple named color vendors.
These profiles have the following signatures:
6.1.5  Color Space signature 
The encoding is such that:
Table 12 — Profile class
Profile Class
Signature
Hex Encoding
DeviceLink profile
‘link’
6C696E6Bh
ColorSpace Conversion profile
‘spac’
73706163h
Abstract profile
‘abst’
61627374h
Named Color profile
‘nmcl’
6E6D636Ch
Table 13 — Color space signature  (Part 1 of 2)
Color Space
Signature
Hex Encoding
XYZData
‘XYZ ’
58595A20h
labData
‘Lab ’
4C616220h
luvData
‘Luv ’
4C757620h
YCbCrData
‘YCbr ’
59436272h
YxyData
‘Yxy ’
59787920h
rgbData
‘RGB ’
52474220h
grayData
‘GRAY’
47524159h
hsvData
‘HSV ’
48535620h
hlsData
‘HLS ’
484C5320h
cmykData
‘CMYK’
434D594Bh
cmyData
‘CMY ’
434D5920h
2colorData
‘2CLR’
32434C52h
3colorData (if not listed above)
‘3CLR’
33434C52h
4colorData (if not listed above)
‘4CLR’
34434C52h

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