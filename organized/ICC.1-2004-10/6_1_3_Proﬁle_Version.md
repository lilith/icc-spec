# 6.1.3 Proﬁle Version

Profile version number where the first 8 bits are the major version number and
the next 8 bits are for the minor version number. The major and minor version
numbers are set by the International Color Consortium and will match up with
the profile format revisions. The current version number is 02h with a minor
version number of 00h.
44-47
Flags to indicate various options for the
CMM such as distributed processing and
caching options
see below
48-51
Device manufacturer of the device for which
this proﬁle is created
see below
52-55
Device model of the device for which this
proﬁle is created
see below
56-63
Device attributes unique to the particular
device setup such as media type
see below
64-67
Rendering Intent
see below
68-79
The XYZ values of the illuminant of the pro-
ﬁle connection space. This must correspond
to D50. It is explained in more detail in
Annex A.1 'Proﬁle Connection Spaces'.
XYZNumber
80-83
Identiﬁes the creator of the proﬁle
see below
84-127
44 bytes reserved for future expansion
TABLE 8.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
The encoding is such that:
Major version change can only happen if there is an incompatible change.
An example of a major version change may be the addition of new required tags.
Minor version change can happen with compatible changes. An example of a
minor version number change may be the addition of new optional tags.