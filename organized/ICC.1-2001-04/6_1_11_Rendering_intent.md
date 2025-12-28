# 6.1.11 Rendering intent

File Format for Color Profiles
© 2001 ICC
– 16 –
Spec ICC.1:2001-04
6.1.8  Profile flags 
Flags to indicate various hints for the CMM such as distributed processing and caching options. The least-
significant 16 bits are reserved for the ICC.
The encoding is such that:
6.1.9  Device manufacturer and model signatures
The signatures for various manufacturers and models are listed in a separate document (ICC Signatures).
New signatures must be registered with the ICC (see 0.7). 
6.1.10  Attributes
Attributes unique to the particular device setup such as media type. The least-significant 32 bits of this
64-bit value are reserved for the ICC.
The encoding is such that (with “on” having value 1 and “off” having value 0):
Notice that bits 0, 1, 2, and 3 describe the media, not the device. For example, a profile for a color scanner
that has been loaded with black & white film will have bit 3 set on, regardless of the colorspace of the scan-
ner (see 6.1.5).
If the media is not inherently "color" or "black & white" (such as the paper in an inkjet printer), the reproduc-
tion takes on the property of the device. Thus, an inkjet printer loaded with a color ink cartridge can be
thought to have "color" media.
6.1.11  Rendering intent 
Perceptual, media-relative colorimetric, saturation and ICC-absolute colorimetric are the four intents
required to be supported.   The least-significant 16 bits are reserved for the ICC.
Table 16 — Profile flags
Flags
Bit Position
Embedded Profile (0 if not embedded, 1 if embedded in file)

Profile cannot be used independently from the embedded color data 
(set to 1 if true, 0 if false)

Table 17 — Header attributes
Attribute
Bit Position
Reflective (off) or Transparency (on)

Glossy (off) or Matte (on)

Positive (off) or negative (on) media

Color (off) or black & white (on) media

File Format for Color Profiles
© 2001 ICC
– 17 –
Spec ICC.1:2001-04
The encoding is such that:
The rendering intent specifies the style of reproduction which should be used (or, in the case of a Device-
Link profile, was used) when this profile is (was) combined with another profile.  In a sequence of profiles,
it applies to the combination of this profile and the next profile in the sequence and not to the entire
sequence.  Typically, the user or application will set the rendering intent dynamically at runtime or embed-
ding time.  Therefore, this flag may not have any meaning until the profile is used in some context, e.g in a
DeviceLink or an embedded source profile.
6.1.12  Profile Creator signature
Identifies the creator of the profile.  The signatures are from the group of signatures used for the device
manufacturer field.
6.2  Tag table definition
The tag table acts as a table of contents for the tags and tag element data in the profiles.  The first four
bytes contain a count of the number of tags in the table itself.  The tags within the table are not required to
be in any particular order.
Each tag signature in the tag table must be unique; a profile cannot contain more than one tag with the
same signature.
Individual tag structures within the Tag Table:
6.2.1  Tag signature
A four-byte value registered with the ICC (see 0.7).
Table 18 — Header rendering intents
Rendering Intent
Value
Perceptual

Media-Relative Colorimetric

Saturation

ICC-Absolute Colorimetric

Table 19 — Tag table structure
Byte 
Offset
Content
Encoded as...
0..3
Tag Signature
4..7
Offset to beginning of tag data
uInt32Number
8..11
Element Size
uInt32Number