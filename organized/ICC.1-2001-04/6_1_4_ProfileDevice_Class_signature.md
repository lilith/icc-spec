# 6.1.4 Profile/Device Class signature

File Format for Color Profiles
© 2001 ICC
– 13 –
Spec ICC.1:2001-04
6.1.2  CMM Type signature 
Identifies the preferred CMM to be used. The signatures must be registered in order to avoid conflicts (see
0.7).  If no CMM is preferred, this field should be set to zero.
6.1.3  Profile version
Profile version number where the first 8 bits are the major revision and the next 8 bits are for the minor revi-
sion and bug fix revision. The major and minor revision are set by the International Color Consortium and
will match up with editions of this specification.
The current profile version number is "2.4.0" (encoded as 02400000h).
The encoding is such that:
A major revision change will only happen when a profile specification change requires that all CMMs to be
upgraded in order to correctly use the profile. For example, the addition of new required tags would cause
the major revision to change. A minor version change will occur when new profiles can still be used by
existing CMMs. For example, the addition of new optional tags would cause the minor revision to change,
because existing CMMs will be able to process the profiles correctly while ignoring the new tags.
6.1.4  Profile/Device Class signature
There are three basic classes of device profiles: Input, Display and Output profiles. 
Within each of these classes there can be a variety of subclasses, such as RGB scanners, CMYK scan-
ners and many others. These basic classes have the following signatures: 
In addition to the three basic device profile classes, four additional color processing profiles are defined.
These profiles provide a standard implementation for use by the CMM in general color processing or for
the convenience of CMMs which may use these types to store calculated transforms. These four profile
classes are: device link, color space conversion, abstract, and named color profiles.
DeviceLink profiles provide a mechanism in which to save and store a series of device profiles and non-
device profiles in a concatenated format as long as the series begins and ends with a device profile.   This
Table 10 — Profile version
Byte Offset
Content

Major Revision in Binary-Coded Decimal

Minor Revision & Bug Fix Revision in each nibble in Binary-Coded Decimal

reserved, must be set to 0

reserved, must be set to 0
Table 11 — Device class
Device Class
Signature
Hex Encoding
Input Device profile
‘scnr’
73636E72h
Display Device profile
‘mntr’
6D6E7472h
Output Device profile
‘prtr’
70727472h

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