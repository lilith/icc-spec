# 6.1.6 Profile Connection Space signature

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