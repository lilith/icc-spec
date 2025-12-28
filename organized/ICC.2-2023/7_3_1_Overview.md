# 7.3.1 Overview

The tag table acts as a table of contents for the tags and an index into the tag data element in the profiles. 
It shall consist of a 4‐byte entry that contains a count of the number of tags in the table followed by a 
series of 12‐byte entries with one entry for each tag. The tag table therefore contains 4 + 12n bytes where 
n is the number of tags contained in the profile. The entries for the tags within the table are not required 
to be in any particular order nor are they required to match the sequence of tag data element within the 
profile. 
Each 12‐byte tag entry following the tag count shall consist of a 4‐byte tag signature, a 4‐byte offset to 
define the beginning of the tag data element and a 4‐byte entry identifying the length of the tag data 
element in bytes. Table 24 illustrates the structure for this tag table. Clauses 7.3.2 to 7.3.5 specify the 
position and content of the entries composing the tag table. 
The tag table shall define a contiguous sequence of unique tag elements, with no gaps between the last 
byte of any tag data element referenced from the tag table (inclusive of any necessary additional pad 
bytes required to reach a four‐byte boundary) and the byte offset of the following tag element, or the end 
of the file. Duplicate tag signatures shall not be included in the tag table. 
Tag data elements shall not partially overlap, so there shall be no part of any tag data element that falls 
within the range defined for another tag in the tag table. 
The tag table may contain multiple tags signatures that all reference the same tag data element offset, 
allowing efficient reuse of tag data elements. In such cases, both the offset and size of the tag data 
elements in the tag table shall be the same. 
A profile should only include tags whose signatures have been registered with ICC and appear in the ICC 
Tag Registry. This includes both public and private tags. 
Table 24 — Tag table structure 
Byte offset 
Field 
length 
(bytes) 
Content 
Encoded as… 
0 to 3 

Tag count (n) 
  
4 to 7 

Tag signature 
  
8 to 11 

Offset to beginning of tag data element 
uInt32Number 
12 to 15 

Size of tag data element 
uInt32Number 
16 to 
(12n+3) 
12(n−1) 
Signature, offset and size respectively of 
subsequent n−1 tags

Key 
n: Number of tags contained in the profile 
NOTE 
The byte offset shown in Table 24 is with respect to the 128‐byte header. Thus the tag table starts at 
byte position 128.