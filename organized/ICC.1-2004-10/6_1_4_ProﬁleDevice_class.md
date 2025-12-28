# 6.1.4 Proﬁle/Device class

There are three basic classifications (classes) of device profiles: input, display
and output profiles.
Within each of these classes there can be a variety of subclasses, such as
RGB scanners, CMYK scanners and many others. These basic classes have the
following signatures:
In addition to the three basic device profile classes, four additional color
processing profiles are defined. These profiles provide a standard
implementation for use by the CMM in general color processing or for the
convenience of CMMs which may use these types to store calculated transforms.
These four profile classes are: device link, color space conversion, abstract, and
named color profiles.
Device link profiles provide a mechanism in which to save and store a
series of device profiles and non-device profiles in a concatenated format as long
as the series begins and ends with a device profile.   This is extremely useful for
workflow issues where a combination of device profiles and non-device profiles
are used repeatedly.
byte
offset
content

Major Revision in BCD

Minor Revision & Bug Fix Revision in each nibble in BCD

reserved, must be set to 0

reserved, must be set to 0
TABLE 9.
signature
encoding
description
'scnr'
73636E72h
input devices - scanners and digital cameras
'mntr'
6D6E7472h
display devices - CRTs and LCDs
'prtr'
70727472h
output devices - printers.
TABLE 10.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
Color space conversion profiles are used as a convenient method for
CMMs to convert between different non-device color spaces.
The abstract color profiles provide a generic method for users to make
subjective color changes to images or graphic objects by transforming the color
data within the PCS.
Named color profiles can be thought of as sibling profiles to device
profiles.  For a given device there would be one or more device profiles to
handle process color conversions and one or more named color profiles to
handle named colors.  There might be multiple named color profiles to account
for different consumables or multiple named color vendors.
These profiles have the following signatures: