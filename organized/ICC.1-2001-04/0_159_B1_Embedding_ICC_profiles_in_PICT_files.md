# 0.159 B.1 Embedding ICC profiles in PICT files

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

File Format for Color Profiles
© 2001 ICC
– 71 –
Spec ICC.1:2001-04
B.2  Embedding ICC profiles in EPS files
There are two places within EPS files that embedding International Color Consortium (ICC) profiles are
appropriate. 1) Associated with a screen preview. 2) Associated with the page description. Embedding ICC
profiles within a screen preview is necessary so that applications using this screen preview to display a
representation of the EPS page description can do so with accurate colors. Embedding ICC profiles within
a page description is necessary so that sophisticated applications, such as OPI server software, can per-
form color conversions along with image replacement. For general information concerning PostScript’s
Document Structuring Conventions (DSC), the EPS file format, or specific PostScript operators, see the
PostScript Language Reference Manual, second edition.
1) There are a variety of different methods of storing a screen preview within an EPS file depending on the
intended environment. For cross platform applications with embedded ICC profiles, TIFF screen previews
are recommended. The TIFF format has been extended to support the embedding of ICC profiles. ICC pro-
files can also be embedded in a platform specific manner. For example on the Macintosh, Apple has
defined a method for embedding ICC profiles in PICT files (see B.1).
Note that a given page description may use multiple distinct color spaces. In such cases, color conversions
must be performed to a single color space to associate with the screen preview.
2) ICC profiles can also be embedded in the page description portion of an EPS file using the
%%BeginICCProfile: / %%EndICCProfile comments. This convention is defined as follows.
%%BeginICCProfile:  <profileid> <numberof> [<type> [<bytesorlines>]]
<profileid> ::= <text> (Profile ID)
<numberof> ::= <int> (Lines or physical bytes)
<type> ::= Hex | ASCII (Type of data)
<bytesorlines> ::= Bytes | Lines  (Read in bytes or lines)
%%EndICCProfile (no keywords)
These comments are designed to provide information about embedded ICC profiles.  If the type argument
is missing, ASCII data is assumed.  ASCII refers to an ASCII base-85 representation of the data.  If the
bytesorlines argument is missing, <numberof> shall be considered to indicate bytes of data. If
<numberof> = -1, the number of bytes of data are unknown. In this case, to skip over the profile one must
read data until the encountering the %%EndICCProfile comment.
<profileID> provides the profile’s ID in order to synchronize it with PostScript’s setcolorspace and
findcolorrendering operators and associated operands (see below). Note that <numberof> indicates the
bytes of physical data, which vary from the bytes of virtual data in some cases. With hex, each byte of
virtual data is represented by two ASCII characters (two bytes of physical data). Although the PostScript
interpreter ignores white space and percent signs in hex and ASCII data, these count toward the byte
count. 
Each line of profile data shall begin with a single percent sign followed by a space (%). This makes the
entire profile section a PostScript language comment so the file can be sent directly to a printer without
modification. The space avoids confusion with the open extension mechanism associated with DSC com-
ments.
ICC profiles can be embedded within EPS files to allow sophisticated applications, such as OPI server
software, to extract the profiles, and to perform color processing based on these profiles. In such situations
it is desirable to locate the page description’s color space and rendering intent, since this color space and
rendering intent may need to be modified based on any color processing. The %%BeginSetColorSpace: