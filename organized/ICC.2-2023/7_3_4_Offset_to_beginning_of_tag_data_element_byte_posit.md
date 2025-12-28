# 7.3.4 Offset to beginning of tag data element (byte position 8 to 11 and repeating)

Byte positions 8 to 11 (and repeating at 12‐byte intervals) shall specify the address of the beginning of 
the tag data element, with respect to the beginning of the profile data stream (which has an address of 
zero), encoded as a uInt32Number. 
NOTE 
For profiles that are not embedded, the number specified is the same as the file offset. 
All tag data elements shall start on a 4‐byte boundary (relative to the start of the profile data stream) and 
the two least‐significant bits of each tag data offset shall be zero. This means that a tag starting with a 32‐
bit value is properly aligned without the tag handler needing to know the contents of the tag.