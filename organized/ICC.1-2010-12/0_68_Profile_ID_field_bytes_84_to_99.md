# 0.68  Profile ID field (bytes 84 to 99) 

7.2.18 Profile ID field (bytes 84 to 99) 
This field, if not zero (00h), shall hold the Profile ID. The Profile ID shall be calculated using the MD5 
fingerprinting method as defined in Internet RFC 1321. The entire profile, whose length is given by the size 
field in the header, with the profile flags field (bytes 44 to 47, see 7.2.11), rendering intent field (bytes 64 to 67, 
see 7.2.15), and profile ID field (bytes 84 to 99) in the profile header temporarily set to zeros (00h), shall be 
used to calculate the ID. A profile ID field value of zero (00h) shall indicate that a profile ID has not been 
calculated. 
It is suggested that profile creators compute and record a profile ID. 
7.2.19 Reserved field (bytes 100 to 127) 
This field of the profile header is reserved for future ICC definition and shall be set to zero. 
7.3 Tag table 
7.3.1 Overview 
The tag table acts as a table of contents for the tags and an index into the tag data element in the profiles. It 
shall consist of a 4-byte entry that contains a count of the number of tags in the table followed by a series of 
12-byte entries with one entry for each tag. The tag table therefore contains 4+12n bytes where n is the 
number of tags contained in the profile. The entries for the tags within the table are not required to be in any 
particular order nor are they required to match the sequence of tag data element within the profile. 
Each 12-byte tag entry following the tag count shall consist of a 4-byte tag signature, a 4-byte offset to define 
the beginning of the tag data element, and a 4-byte entry identifying the length of the tag data element in 
bytes. Table 24 illustrates the structure for this tag table. 7.3.2 to 7.3.5 specify the position and content of the 
entries composing the tag table. 
Table 24 — Tag table structure 
Byte offset a 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

Tag count (n) 
 
4 to 7 

Tag Signature 
 
8 to 11 

Offset to beginning of tag data element 
ulnt32Number 
12 to 15 

Size of tag data element 
ulnt32Number 
16 to (12n+3) 
12(n−1) 
Signature, offset and size respectively of 
subsequent n−1 tags 
 
n is the number of tags contained in the profile  
a 
The byte offset shown in this table is with respect to the 128-byte header. Thus the tag table starts at byte 
position 128. 
 
7.3.2 Tag count (byte position 0 to 3) 
Byte positions 0 to 3 shall specify the number of tags contained in the tag table, encoded as a uInt32Number. 
7.3.3 Tag signature (byte position 4 to 7 and repeating) 
Byte positions 4 to 7 (and repeating at 12-byte intervals) shall specify the signature of a tag listed in Clause 10, 
or of a private tag. Signatures of private tags shall be registered with the ICC as defined in Clause 5.