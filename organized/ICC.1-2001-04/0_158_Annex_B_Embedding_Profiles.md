# 0.158 Annex B Embedding Profiles

File Format for Color Profiles
© 2001 ICC
– 70 –
Spec ICC.1:2001-04
Annex B
Embedding Profiles
This annex details the requirements and options for embedding device profiles within PICT, EPS, TIFF,
JFIF, and GIF image files.   All profiles except Abstract and  DeviceLink profiles can be embedded. The
complete profile must be embedded with all tags intact and unchanged.
B.1  Embedding ICC profiles in PICT files
Apple has defined a new QuickDraw picture comment type for embedded ICC profiles. The picture com-
ment value of 224 is followed by a 4-byte selector that describes the type of data in the comment. Using a
selector allows the flexibility to embed more CMM related information in the future. The following selectors
are currently defined:
Because the dataSize parameter of the PicComment procedure is a signed 16-bit value, the maximum
amount of profile data that can be embedded in a single picture comment is 32763 bytes (32767 - 4 bytes
for the selector). You can embed a larger profile by using multiple picture comments of selector type 1. The
profile data must be embedded in consecutive order, and the last piece of profile data must be followed by
a picture comment of selector type 2.
All embedded ICC profiles, including those that fit within a single picture comment, must be followed by the
end-of-profile picture comment (selector 2), as shown in the following examples.
Example 1: Embedding a 20K profile.
PicComment kind = 224, dataSize = 20K + 4, selector = 0, profile data = 20K
PicComment kind = 224, dataSize = 4, selector = 2
Example 2: Embedding a 50K profile.
PicComment kind = 224, dataSize = 32K, selector = 0, profile data = 32K - 4 PicComment 
kind = 224, dataSize = 18K + 8, selector = 1, profile data = 18K + 4
PicComment kind = 224, dataSize = 4, selector = 2
In ColorSync 1.0, picture comment types CMBeginProfile (220) and CMEndProfile (221) are used to
begin and end a picture comment. The CMBeginProfile comment is not supported for ICC profiles;
however, the CMEndProfile comment can be used to end the current profile and begin using the System
Profile for both ColorSync 1.0 and 2.0.
The CMEnableMatching (222) and CMDisableMatching (223) picture comments are used to begin
and end color matching in both ColorSync 1.0 and 2.0
See “Advanced Color Imaging on the Mac OS”, Apple Computer 1995,  for more information about picture
comments.
Table 83 — PICT selectors
Selector
Description

Beginning of an ICC profile.
Profile data to follow.

Continuation of ICC profile data.
Profile data to follow.

End of ICC profile data.
No profile data follows.