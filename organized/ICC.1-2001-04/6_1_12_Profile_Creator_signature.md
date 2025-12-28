# 6.1.12 Profile Creator signature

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