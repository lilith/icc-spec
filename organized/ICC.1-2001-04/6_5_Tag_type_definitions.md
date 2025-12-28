# 6.5 Tag type definitions

File Format for Color Profiles
© 2001 ICC
– 39 –
Spec ICC.1:2001-04
6.5  Tag type definitions
This clause specifies the type and structure definitions used to create all of the individual tagged elements
in the ICC Profile Format. The data type description identifiers are indicated at the right margin of each
data or structure definition. An effort was made to make sure one-byte, two-byte and four-byte data lies on
one-byte, two-byte and four-byte boundaries respectively. This required occasionally including extra
spaces indicated with “reserved for padding” in some tag type definitions. Value 0 is defined to be of
“unknown value” for all enumerated data structures. 
All tags, including private tags, have as their first four bytes (0..3) a tag signature (a 4-byte sequence) to
identify to profile readers what kind of data is contained within a tag. This encourages tag type reuse and
allows profile parsers to reuse code when tags use common tag types. The second four bytes (4..7) are
reserved for future expansion and must be set to 0 in this version of the specification. Each new tag signa-
ture and tag type signature must be registered with the International Color Consortium (see 0.7) in order to
prevent signature collisions.
Where not specified otherwise, the least-significant 16 bits of all 32-bit flags in the type descriptions below
are reserved for use by the International Color Consortium.
When 7-bit ASCII text representation is specified in types below, each individual character is encoded in 8
bits with the most-significant bit set to zero.   The details are presented in 5.3.11.
6.5.1  chromaticityType
The chromaticityType information provides basic chromaticity data and type of phosphors or colorants of a
monitor to applications and utilities. The byte stream is given below..
When using this type, it is necessary to assign each color space component to device channel. Table 48
in 6.5.7 shows these assignments.
Table 34 — chromaticityType encoding
Byte 
Offset
Content
Encoded as...
0..3
’chrm’ (6368726Dh) type signature
4..7
reserved, must be set to 0
8..9
Number of Device Channels
uInt16Number
10..11
encoded value of phosphor or colorant type
see below
12..19
CIE xy coordinate values of channel 1
u16Fixed16Number[2]
20..27
CIE xy coordinate values of channel 2
u16Fixed16Number[2]
28..35
CIE xy coordinate values of channel 3
u16Fixed16Number[2]
36..end
CIE xy coordinate values of other channels (if needed)
u16Fixed16Number[]