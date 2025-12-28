# 6.2.1 Tag signature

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

File Format for Color Profiles
© 2001 ICC
– 18 –
Spec ICC.1:2001-04
6.2.2  Offset
The address of the tag data element.  This is the number of bytes from the beginning of the profile data
stream (i.e. the offset to the first byte in the profile header is 0).  For profiles that are not embedded in
images, this number is the same as the file offset.
All tag data is required to start on a 4-byte boundary (relative to the start of the profile data stream) so that
a tag starting with a 32-bit value will be properly aligned without the tag handler needing to know the con-
tents of the tag.  This means that the least-significant two bits of each offset must be zero. 
6.2.3  Element size
The number of bytes in the tag data element.  The element size must be for the actual data and must not
include any padding at the end of the tag data.  An element may have any size (up to the limit imposed by
the 32-bit offsets).
6.3   Required tags for profiles
This clause provides a top level view of what tags are required for each type of profile classification and a
brief description of the algorithmic models associated with these classes. A general description for each
tag is included in this clause.
Note that these descriptions assume two things; every profile contains a header, and may include addi-
tional tags beyond those listed as required in this clause. The explicitly listed tags are those which are
required in order to comprise a legal profile of each type. 
In general, multi-dimensional tables refer to lookup tables with more than one input component.
The intent of requiring tags with profiles is to provide a common base level of functionality. If a custom
CMM is not present, then the default CMM will have enough information to perform the requested color
transformations. The particular models implied by the required data are also described below.   While this
data might not provide the highest level of quality obtainable with optional data and private data, the data
provided is adequate for sophisticated device modeling.
In the following tables, the term "undefined" means that the use of the tag in that situation is not specified
by the ICC.  The ICC recommends that such tags not be included in profiles.  If the tag is present, its use is
implementation dependent.  In general, the BToAxTags represent the inverse operation of the 
AToBxTags.
Note that AToB1Tag and BToA1Tag are used to provide both of the colorimetric intents.
Note that tags may reference the same tag data.
If an optional transformation tag is not present, the general fall back strategy of the CMM is implementation
dependent.