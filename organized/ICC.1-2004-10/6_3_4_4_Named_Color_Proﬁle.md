# 6.3.4.4 Named Color Proﬁle

This profile class is designated by setting the header’s “Profile/Device
class” field to ‘nmcl’. Named color profiles can be thought of as sibling profiles
to device profiles.  For a given device there would be one or more device profiles
to handle process color conversions and one or more named color profiles to
handle named colors.  There might be multiple named color profiles to account
for different consumables or multiple named color vendors.
This profile provides a PCS and optional device representation for a list of
named colors.  Named color profiles are device-specific in that their data is
shaped for a particular device.
The namedColor2Tag provides a PCS and optional device representation
for each named color in a list of named colors.  The PCS representation is
provided to support general color management functionality.  It is very useful
for display and emulation of the named colors.
When using a named color profile with the device for which it is
intended, the device representation of the color specifies the exact device
coordinates for each named color.  The PCS representation in conjunction with
the device's output profile can provide an approximation of these exact
coordinates.  The exactness of this approximation is a function of the accuracy of
the output profile and the color management system performing the
transformations.
The combination of the PCS and device representations provides for flexibility
with respect to accuracy and portability.
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable
versions of the proﬁle name for display
namedColor2Tag
PCS and optional device representation for
named colors
mediaWhitePointTag
Media XYZ white point
copyrightTag
7 bit ASCII proﬁle copyright information
TABLE 31.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2