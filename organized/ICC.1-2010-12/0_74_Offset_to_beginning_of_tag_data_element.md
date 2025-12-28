# 0.74  Offset to beginning of tag data element

7.3.4 Offset to beginning of tag data element (byte position 8 to 11 and repeating) 
Byte positions 8 to 11 (and repeating at 12-byte intervals) shall specify the address of the beginning of the tag 
data element, with respect to the beginning of the profile data stream (which has an address of zero), encoded 
as a ulnt32Number. 
NOTE 1 
For profiles that are not embedded, the number specified is the same as the file offset. 
All tag data elements shall start on a 4-byte boundary (relative to the start of the profile data stream) and the 
two least-significant bits of each tag data offset shall be zero. This means that a tag starting with a 32-bit value 
will be properly aligned without the tag handler needing to know the contents of the tag.  
NOTE 2 
A data element is aligned with respect to a data type if the address of the data element is an integral multiple 
of the number of bytes in the data type. 
7.3.5 Tag data element size (byte position 12 to 15 and repeating) 
The tag data element size shall be the number of bytes in the tag data element encoded as a ulnt32Number. 
The value of the tag data element size shall be the number of actual data bytes and shall not include any 
padding at the end of the tag data element. 
7.4 Tag data 
The first set of tag data elements shall immediately follow the tag table and all tag data elements, including the 
last tag data element, shall be padded by no more than three following pad bytes to reach a 4-byte boundary. 
The size of individual tag data elements and the accumulated size of all tag data elements shall only be 
restricted by the limits imposed by the 32-bit tag data offset value and the 32-bit tag data element size value. 

Required tags 
8.1 General 
8.2 to 8.9 identify the tags that are required, in addition to the header defined in 7.2, for each profile type. 
(These required tags are also given in tabular form in Annex G.) 
NOTE 
Profiles can include additional tags beyond those listed as required. The explicitly listed tags are those which 
are required in order to comprise a legal profile of each type.  
The intent of requiring certain tags with each type of profile is to provide a common base level of functionality. 
If a custom CMM is not present, then the required tags will have enough information to allow the default CMM 
to perform the requested colour transformations. The particular models implied by the required data are 
identified for each profile type and described in detail in Annex F. While the data provided by the required tags 
might not provide the level of quality obtainable with optional tags and private data, the data provided is 
adequate for sophisticated device modelling. 
8.2 Common requirements 
With the exception of DeviceLink profiles, all profiles shall contain the following tags: 
⎯ profileDescriptionTag (see 9.2.41); 
⎯ copyrightTag (see 9.2.21); 
⎯ mediaWhitePointTag (see 9.2.34); 
⎯ chromaticAdaptationTag, when the measurement data used to calculate the profile was specified for an 
adopted white with a chromaticity different from that of the PCS adopted white (see 9.2.15). 
NOTE 
A DeviceLink profile is not required to have either a mediaWhitePointTag or a chromaticAdaptationTag.