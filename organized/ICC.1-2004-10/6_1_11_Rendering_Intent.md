# 6.1.11 Rendering Intent:

Perceptual, relative colorimetric, saturation and absolute colorimetric are the
four intents required to be supported.   The first 16 bits  (low word in big-endian
notation) worth of numbers are reserved for the ICC.
Flags
Bit Position
Embedded Proﬁle (0 if not embedded, 1 if embed-
ded in ﬁle)

Proﬁle cannot be used independently from the
embedded color data (set to 1 if true, 0 if false)

TABLE 15.
Attribute
bit position
Reﬂective (off) or Transparency (on)

Glossy (off) or Matte (on)

TABLE 16.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
The encoding is such that:
Note that this flag might not have any meaning until the profile is used in
some context, e.g. in a DeviceLink or an embedded source profile.