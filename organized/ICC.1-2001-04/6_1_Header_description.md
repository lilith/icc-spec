# 6.1 Header description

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