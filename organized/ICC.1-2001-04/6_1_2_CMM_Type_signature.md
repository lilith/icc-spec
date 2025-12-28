# 6.1.2 CMM Type signature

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