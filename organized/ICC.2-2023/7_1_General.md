# 7.1 General

An ICC profile shall include the following elements, in the order shown, as a single file: 
a) a 128‐byte profile header as defined in 7.2;

b) a profile tag table as defined in 7.3; 
c) profile tagged element data as defined in 7.4. 
This is illustrated in Figure 5. 
The required tags for each profile type are tabulated in Clause 8. The definition of all publicly available 
tags and their signatures is contained in Clause 9 along with the permitted tag types for each tag. Tag 
types are defined in Clause 10. Extended ICC profiles may support tags defined as using either the 
multiProcessElementsType or the tagStructType. Multiple processing elements are defined in Clause 11. 
Tag structure types are defined in Clause 12. Tag array types are defined in Clause 13.

Figure 5 — Profile structure 
Within the profile structure: 
a) all profile data shall be encoded as big‐endian; 
b) the first set of tagged element data shall immediately follow the tag table; 
c) all tagged element data, including the last, shall be padded by no more than three following pad bytes 
to reach a 4‐byte boundary; 
d) all pad bytes shall be NULL (ISO 646, character 0/0). 
NOTE 1 
This implies that the length of the file is a multiple of four. 
NOTE 2 
The above restrictions result in two key benefits. First, the likelihood of two profiles which contain the 
same tag data, yet have different checksum values, is reduced. Second, all profiles are reduced to a minimum size.