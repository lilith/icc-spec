# 6.1 Header Description

The profile header provides the necessary information to allow a receiving
system to properly search and sort ICC profiles. Table 8 gives the byte position,
content and encoding of the profile header.
This header provides a set of parameters at the beginning of the profile
format. For color transformation profiles, the device profile dependent fields are
set to zero if irrelevant. Having a fixed length header allows for performance
enhancements in the profile searching and sorting operations.
byte
offset
content
Encoded As...
0-3
Proﬁle size
uInt32Number
4-7
CMM Type
see below
8-11
Proﬁle version number
see below
12-15
Proﬁle/Device class
see below
16-19
Color space of data (possibly a derived
space) [i.e. “the canonical input space”]
see below
20-23
Proﬁle connection space [i.e. “the canonical
output space”]
see below
24-35
Date and time this proﬁle was ﬁrst created
dateTimeNumber
36-39
‘acsp’ (61637370h) proﬁle ﬁle signature
40-43
Primary platform target for the proﬁle
see below
TABLE 8.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements