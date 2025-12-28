# 0.210 Annex B  Embedding profiles 

Annex B 
(informative) 
 
Embedding profiles 
B.1 General 
This annex gives guidelines for embedding device profiles within EPS, TIFF, JFIF, and GIF image files. All 
profiles except Abstract and DeviceLink profiles can be embedded. The complete profile should be embedded 
with all tags intact and unchanged. 
NOTE 
Other file formats, such as ISO 15444-2 [4] and proprietary file formats such as PSD, specify the embedding of 
ICC profiles. The embedding guidelines given in this annex are for file formats that do not specifically define how they are 
to be embedded. File formats that support embedding of ICC profiles are given on www.color.org. 
B.2 Embedding ICC profiles in EPS files 
The two places within EPS files that embedding ICC profiles are appropriate are when associated with a 
screen preview and when associated with the page description. Embedding ICC profiles within a screen 
preview is necessary so that applications using this screen preview to display a representation of the EPS 
page description can do so with accurate colours. Embedding ICC profiles within a page description is 
necessary so that sophisticated applications, such as OPI server software, can perform colour conversions 
along with image replacement. For general information concerning PostScript’s Document Structuring 
Conventions (DSC), the EPS file format, or specific PostScript operators, see the PostScript Language 
Reference Manual[11]. 
There are a variety of different methods of storing a screen preview within an EPS file depending on the 
intended environment. For cross platform applications with embedded ICC profiles, TIFF screen previews are 
recommended. The TIFF format has been extended to support the embedding of ICC profiles. ICC profiles 
can also be embedded in a platform specific manner.  
A given page description may use multiple distinct colour spaces. In such cases, colour conversions should be 
performed to a single colour space to associate with the screen preview. 
ICC profiles can also be embedded in the page description portion of an EPS file using 
the %%BeginICCProfile: / %%EndICCProfile comments. This convention is defined as follows. 
 
%%BeginICCProfile: <profileid> <numberof> [<type> [<bytesorlines>]] 
 
<profileid> ::= <text> (Profile ID) 
 
<numberof> ::= <int> (Lines or physical bytes) 
 
<type> ::= Hex | ASCII (Type of data) 
 
<bytesorlines> ::= Bytes | Lines (Read in bytes or lines) 
 
%%EndICCProfile (no keywords) 
These comments are designed to provide information about embedded ICC profiles. If the type argument is 
missing, ASCII data is assumed. ASCII refers to an ASCII base-85 representation of the data. If the 
bytesorlines argument is missing, <numberof> should be considered to indicate bytes of data. If 
<numberof> = −1, the number of bytes of data are unknown. In this case, to skip over the profile it is 
necessary to read data until the encountering the %%EndICCProfile comment. 
<profileID> provides the profile’s ID in order to synchronize it with PostScript’s setcolorspace and 
findcolorrendering operators and associated operands (see below). Note that <numberof> indicates the 
bytes of physical data, which vary from the bytes of virtual data in some cases. With hex, each byte of virtual

data is represented by two ASCII characters (two bytes of physical data). Although the PostScript interpreter 
ignores white space and percent signs in hex and ASCII data, these count toward the byte count. 
Each line of profile data should begin with a single percent sign (%) followed by a space. This makes the 
entire profile section a PostScript language comment so the file can be sent directly to a printer without 
modification. The space avoids confusion with the open extension mechanism associated with DSC 
comments. 
ICC profiles can be embedded within EPS files to allow sophisticated applications, such as OPI server 
software, to extract the profiles, and to perform colour processing based on these profiles. In such situations it 
is desirable to locate the page description’s colour space and rendering intent, since this colour space and 
rendering intent may need to be modified based on any colour processing. The %%BeginSetColorSpace: 
/ %%EndSetColorSpace and %%BeginRenderingIntent: / %%EndRenderingIntent comments are 
used to delimit the colour space and rendering intent respectively. 
 
%%BeginSetColorSpace: <profileid> 
 
<profileid> ::= <text> (ICC Profile ID) 
 
%%EndSetColorSpace (no keywords) 
<profileid> provides the ICC profile’s ID corresponding to this colour space. The ICC profile with this 
profile 
ID 
should 
have 
occurred 
in 
the 
PostScript 
job 
using 
the %%BeginICCProfile: 
/ %%EndICCProfile comment convention prior to this particular %%BeginSetColorSpace: comment. 
NOTE 1 
An example of usage is shown here for CIE 1931 XYZ with D65 white point that refers to the ICC profile with 
<profileid> = XYZProfile. 
 
%%BeginSetColorSpace: XYZProfile  
 
[/CIEBasedABC << 
 
/WhitePoint [0.9505 1 1.0890] 
 
/RangeABC [0 0.9505 0 1 0 1.0890] 
 
/RangeLMN [0 0.9505 0 1 0 1.0890]  
 
>>] setcolorspace  
 
%%EndSetColorSpace 
The setcolorspace command is included within the comments. The PostScript enclosed in these comments 
should not perform any other operations other than setting the colour space and should have no side effects. 
 
%%BeginRenderingIntent: <profileid> 
 
<profileid> ::= <text> (ICC Profile ID) 
 
%%EndRenderingIntent (no keywords) 
<profileid> provides the ICC profile’s ID corresponding to this rendering intent. The ICC profile with this 
profile 
ID 
sholuld 
have 
occurred 
in 
the 
PostScript 
job 
using 
the %%BeginICCProfile: 
/ %%EndICCProfile 
comment 
convention 
prior 
to 
invocation 
of 
this 
particular %%BeginRenderingIntent: comment. 
NOTE 2 
An example of usage is shown here for the Perceptual rendering intent that refers to the ICC profile with 
<profileid> = RGBProfile. 
 
%%BeginRenderingIntent: RGBProfile  
 
/Perceptual findcolorrendering pop  
 
/ColorRendering findresource setcolorrendering  
 
%%EndRenderingIntent 
The setcolorrendering command is included within the comments. The PostScript enclosed in these 
comments should not perform any other operations other than setting the rendering intent and should have no 
side effects. 
Annex C describes the method to be used to identify ICC profiles used to generate PostScript CSAs and 
CRDs.

B.3 Embedding ICC profiles in TIFF files 
The discussion below assumes some familiarity with TIFF internal structure. It is beyond the scope of this ICC 
 to detail the TIFF format, and readers are referred to the “TIFF™ Revision 6.0” specification, 
which is available from Adobe Systems Incorporated. 
specificatoin
The International Color Consortium has been assigned a private TIFF tag for purposes of embedding ICC 
device profiles within TIFF image files. This is not a required TIFF tag, and Baseline TIFF readers are not 
currently required to read it. It is, however, strongly recommended that this tag be honoured. 
An ICC device profile is embedded, in its entirety, as a single TIFF field or Image File Directory (IFD) entry in 
the IFD containing the corresponding image data. An IFD should contain no more than one embedded profile. 
A TIFF file may contain more than one image, and so, more than one IFD. Each IFD may have its own 
embedded profile. Note, however, that Baseline TIFF readers are not required to read any IFDs beyond the 
first one. 
The structure of the ICC Profile IFD Entry is given in Table B.1. 
Table B.1 — ICC profile IFD entry structure 
Byte offset 
Field length 
bytes 
Content 
0 to 1 

The TIFFTag that identifies the field = 34675(8773h) 
2 to 3 

The field Type is 7 = UNDEFINED (treated as 8-bit bytes). 
4 to 7 

The Count of values = the size of the embedded ICC profile in bytes. 
8 to 11 

The Value Offset = the file offset, in bytes, to the beginning of the ICC profile. 
 
Like all IFD entry values, the embedded profile should begin on a 2-byte boundary, so the Value Offset will 
always be an even number. 
A TIFF reader should have no knowledge of the internal structure of an embedded ICC profile and should 
extract the profile intact. 
B.4 Embedding ICC profiles in JPEG files 
The JPEG standard (ISO/IEC 10918-1[2]) supports application specific data segments. These segments may 
be used for tagging images with ICC profiles. The APP2 marker is used to introduce the ICC profile tag. Given 
that there are only 15 supported APP markers, there is a chance of many applications using the same marker. 
ICC tags are thus identified by beginning the data with a special null terminated byte sequence, 
“ICC_PROFILE”. 
The length field of a JPEG marker is only two bytes long; the length of the length field is included in the total. 
Hence, the values 0 and 1 are not legal lengths. This would limit the maximum data length to 65 533. The 
identification sequence would lower this even further. As it is quite possible for an ICC profile to be longer than 
this, a mechanism is required to break the profile into chunks and place each chunk in a separate marker. A 
mechanism to identify each chunk in sequence order is therefore necessary. 
The identifier sequence is followed by one byte indicating the sequence number of the chunk (counting starts 
at 1) and one byte indicating the total number of chunks. All chunks in the sequence should indicate the same 
total number of chunks. The 1-byte chunk count limits the size of embeddable profiles to 16 707 345 bytes.

B.5 Embedding ICC profiles in GIF files 
The GIF89a image file format supports Application Extension blocks, which are used for “application specific” 
information. These blocks may be used for tagging images with ICC profiles. 
The Application Identifier for an embedded profile should be the following 8 bytes: “ICCRGBG1”. The 
Authentication Code should be “012”. The entire profile should be embedded as application data, using the 
conventional technique of breaking the data into chunks of at most 255 bytes of data.

Annex C 
(informative) 
 
Relationship between ICC profiles and PostScript CSAs and CRDs 
C.1 General 
When ICC profiles are used to generate PostScript “color space arrays” (CSAs) or “color rendering 
dictionaries” (CRDs) it is useful to be able to identify the profile used to define the CSA or CRD. This can be 
achieved by adding the following keys to the CSA or CRD. This mechanism does not rely on comments, and 
enables a parser to obtain the original profile from outside the PostScript file. 
C.2 Profile identification keys for a PostScript CSA 
The following keys are recommended by Adobe Systems for inclusion in PostScript (and EPS) colorspace 
arrays: 
a) 
/CreationDate (string): Identifies the date and time at which the colorspace array was created or most 
recently modified. The value of this entry should be coordinated with the calibrationDateTimeTag attribute 
of any associated ICC profile, and its syntax should conform to this ICC specification and ASN.1 as 
defined in ISO/IEC 8824[1]. 
b) 
/RenderingIntent (name or string): Identifies the rendering intent that this colorspace array is designed 
to achieve. The options are: AbsoluteColorimetric, RelativeColorimetric, Saturation or Perceptual. 
c) 
/Description (string): 7-bit ASCII description string from the ICC profile ‘desc’ tag. 
d) 
/Copyright (string): 7-bit ASCII copyright string from the ICC profile ‘cprt’ tag. 
NOTE 
In profiles conforming to this 
 (ICC v4.0), the copyright and description strings are 
multi-lingual. Only the U.S. English string from the ICC Profile is present in the CSA/CRD. If the ICC Profile does not 
contain a U.S. English string, one can be computed from the first multilingual string. 
ICC specification
e) 
/ColorSpace (string): Data colour space field of the profile data from the ICC profile header. This should 
be the 4-character ASCII string representing the colour space signature (see 7.2.6). 
f) 
/ProfileID (hexadecimal string): This is the Profile ID of the ICC Profile. This should be encoded as 
hexadecimal data, enclosed in < and >. For profiles conforming to ICC.1:2004-10, Profile ID is generally 
present in the profile header. For those ICC profiles not containing a Profile ID, a Profile ID should be 
computed using the method described in 7.2.18.