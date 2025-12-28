# 0.160 B.2 Embedding ICC profiles in EPS files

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

File Format for Color Profiles
© 2001 ICC
– 72 –
Spec ICC.1:2001-04
/ %%EndSetColorSpace and %%BeginRenderingIntent: / %%EndRenderingIntent comments are
used to delimit the color space and rendering intent respectively.  
%%BeginSetColorSpace: <profileid>
<profileid> ::= <text> (ICC Profile ID)
%%EndSetColorSpace (no keywords)
<profileid> provides the ICC profile’s ID corresponding to this color space.  The ICC profile with this
profile must have occurred in the PostScript job using the  %%BeginICCProfile: / %%EndICCProfile
comment convention prior to this particular %%BeginSetColorSpace: comment.
An example usage is shown here for CIE 1931 (XYZ)-space with D65 white point that refers to the ICC pro-
file with <profileid> = XYZProfile.
%%BeginSetColorSpace: XYZProfile 
[/CIEBasedABC <<   
/WhitePoint [0.9505 1 1.0890]   
/RangeABC [0 0.9505 0 1 0 1.0890]   
/RangeLMN [0 0.9505 0 1 0 1.0890] 
>>] setcolorspace 
%%EndSetColorSpace
Note that the setcolorspace command is included within the comments.  The PostScript enclosed in these
comments shall not perform any other operations other than setting the color space and shall have no side
effects.
%%BeginRenderingIntent: <profileid>
<profileid> ::= <text>            (ICC Profile ID)
%%EndRenderingIntent (no keywords)
<profileid> provides the ICC profile’s ID corresponding to this rendering intent.  The ICC profile with
this profile must have occurred in the PostScript job using the  %%BeginICCProfile: /
%%En dICCP rofil e co mment conve ntio n prior to invo catio n of th is par ticular
%%BeginRenderingIntent: comment.
An example usage is shown here for the Perceptual rendering intent that refers to the ICC profile with
<profileid> = RGBProfile.
%%BeginRenderingIntent: RGBProfile 
/Perceptual findcolorrendering pop 
/ColorRendering findresource setcolorrendering 
%%EndRenderingIntent
Note that the setcolorrendering command is included within the comments.  The PostScript enclosed in
these comments shall not perform any other operations other than setting the rendering intent and shall
have no side effects.

File Format for Color Profiles
© 2001 ICC
– 73 –
Spec ICC.1:2001-04
B.3  Embedding ICC profiles in TIFF files
The discussion below assumes some familiarity with TIFF internal structure. It is beyond the scope of this
document to detail the TIFF format, and readers are referred to the “TIFF™ Revision 6.0” specification,
which is available from Adobe Systems Incorporated.
The International Color Consortium has been assigned a private TIFF tag for purposes of embedding ICC
device profiles within TIFF image files. This is not a required TIFF tag, and Baseline TIFF readers are not
currently required to read it. It is, however, strongly recommended that this tag be honored.
An ICC device profile is embedded, in its entirety, as a single TIFF field or Image File Directory (IFD) entry
in the IFD containing the corresponding image data. An IFD should contain no more than one embedded
profile. A TIFF file may contain more than one image, and so, more than one IFD. Each IFD may have its
own embedded profile. Note, however, that Baseline TIFF readers are not required to read any IFDs
beyond the first one.
The structure of the ICC Profile IFD Entry is as follows.
Like all IFD entry values, the embedded profile must begin on a 2-byte boundary, so the Value Offset will
always be an even number.
A TIFF reader should have no knowledge of the internal structure of an embedded ICC profile and should
extract the profile intact.
B.4  Embedding ICC profiles in JFIF files
The JPEG standard (ISO/IEC 10918-1) supports application specific data segments.  These segments
may be used for tagging images with ICC profiles. The APP2 marker is used to introduce the tag. Given
that there are only 15 supported APP markers, there is a chance of many applications using the same
marker.  ICC tags are thus identified by beginning the data with a special null terminated byte sequence,
"ICC_PROFILE".
The length field of a JPEG marker is only two bytes long; the length of the length field is included in the
total. Hence, the values 0 and 1 are not legal lengths.  This would limit maximum data length to 65533.
The identification sequence would lower this even further.  As it is quite possible for an ICC profile to be
longer than this, a mechanism must exist to break the profile into chunks and place each chunk in a sepa-
rate marker. A mechanism to identify each chunk in sequence order would thus be useful.
The identifier sequence is followed by one byte indicating the sequence number of the chunk (counting
starts at 1) and one byte indicating the total number of chunks.  All chunks in the sequence must indicate
the same total number of chunks. The one-byte chunk count limits the size of embeddable profiles to
16,707,345 bytes.
Table 84 — ICC profile IFD entry structure
Byte
Offset
Content
0..1
The TIFFTag that identifies the field = 34675(8773.H)
2..3
The field Type = 7 = UNDEFINED (treated as 8-bit bytes).
4..7
The Count of values = the size of the embedded ICC profile in bytes.
8..11
The Value Offset = the file offset, in bytes, to the beginning of the ICC profile.