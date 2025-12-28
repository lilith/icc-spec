# 7.3.4 Offset to beginning of tag data element (byte position 8 to 11 and repeating)

Byte positions 8 to 11 (and repeating at 12-byte intervals) shall specify the offset in bytes from the beginning of 
the profile header (which has offset 0) to the beginning of the tag data element, encoded as a ulnt32Number. 
NOTE 1 
For profiles that are not embedded, the number specified is the same as the file offset. 
All tag data elements shall start on a 4-byte boundary (relative to the start of the profile data stream) and the 
two least-significant bits of each tag data offset shall be zero. This means that a tag starting with a 32-bit value 
will be properly aligned without the tag handler needing to know the contents of the tag.  
NOTE 2 
A data element is aligned with respect to a data type if the address of the data element is an integral multiple of 
the number of bytes in the data type.