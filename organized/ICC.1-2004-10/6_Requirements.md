# 6 Requirements

An ICC profile shall include the following elements, in the order shown below
in Figure 2, as a single file.
FIGURE 2.  Proﬁle Map
First, the 128 byte file header as defined in clause 6.1 'Header Description'.
Second, the tag table as defined in clause 6.2 'Tag Table Definition'.
Third, the tag data elements in accordance with the requirements of
clauses 6.3 'Device Profile Requirements', 6.4 'Tag Descriptions' and 6.5
'Tag Type Definitions'.
Header
Tag Table
tagged element data
Tag Count

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
Note: The information necessary to understand and create the Tag Data
Elements is arranged within this standard as follows. Each class, and
subclass, of device (e.g.: input, RGB) requires the use of specific tags and
allows other optional tags. These relationships are described in clause 6.3
'Device Profile Requirements'. Tags themselves are described in clause 6.4
'Tag Descriptions'. However tag descriptions draw upon a series of
commonly used “tag types” which are defined in clause 6.5 'Tag Type
Definitions'. The definition of the basic number types used for data
encoding and the classes of ASCII codes used are found in clause 5
'Notation, symbols and abbreviations'.
All profile data must be encoded as big-endian.
All color spaces used in this standard shall be in accordance with Annex
A : 'Color Spaces'.