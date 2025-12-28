# 0.162 B.4 Embedding ICC profiles in JFIF files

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

File Format for Color Profiles
© 2001 ICC
– 74 –
Spec ICC.1:2001-04
B.5  Embedding ICC profiles in GIF files
The GIF89a image file format supports Application Extension blocks, which are used for "application spe-
cific” information.  These blocks may be used for tagging images with ICC profiles.
The Application Identifier for an embedded profile shall be the following 8 bytes: "ICCRGBG1". The
Authentication Code shall be "012".  The entire profile shall be embedded as application data, using the
conventional technique of breaking the data into chunks of at most 255 bytes of data.