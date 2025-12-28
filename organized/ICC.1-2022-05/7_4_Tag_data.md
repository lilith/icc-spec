# 7.4 Tag data

As per 7.1.2, the first set of tag data elements immediately follows the tag table and all tag data elements, 
including the last tag data element, are padded by no more than three following pad bytes to reach a 4-byte 
boundary. 
The size of individual tag data elements and the accumulated size of all tag data elements shall only be restricted 
by the limits imposed by the 32-bit tag data offset value and the 32-bit tag data element size value. 

Required tags