# 6.1.1 Profile size

File Format for Color Profiles
© 2001 ICC
– 12 –
Spec ICC.1:2001-04
6.1   Header description
The profile header provides the necessary information to allow a receiving system to properly search and
sort ICC profiles.  Table 9 gives the byte position, content and encoding of the profile header.
This header provides a set of parameters at the beginning of the profile format. For color transformation
profiles, the device profile dependent fields are set to zero if irrelevant. Having a fixed length header allows
for performance enhancements in the profile searching and sorting operations.
6.1.1  Profile size
The total size of the profile in bytes.
Table 9 — Header
Byte
Offset
Content
Encoded as...
0..3
Profile size
uInt32Number
4..7
CMM Type signature
see below
8..11
Profile version number
see below
12..15
Profile/Device Class signature
see below
16..19
Color space of data (possibly a derived space) [i.e. 
“the canonical input space”]
see below
20..23
Profile Connection Space (PCS) [i.e. “the canonical 
output space”]
see below
24..35
Date and time this profile was first created
dateTimeNumber
36..39
‘acsp’ (61637370h) profile file signature
40..43
Primary Platform signature 
see below
44..47
Flags to indicate various options for the CMM such as 
distributed processing and caching options
see below
48..51
Device manufacturer of the device for which this 
profile is created
see below
52..55
Device model of the device for which this profile is 
created
see below
56..63
Device attributes unique to the particular device setup 
such as media type
see below
64..67
Rendering Intent
see below
68..79
The XYZ values of the illuminant of the Profile Con-
nection Space. This must correspond to D50. It is 
explained in more detail in A.1.
XYZNumber
80..83
Profile Creator signature
see below
84..127
44 bytes reserved for future expansion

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