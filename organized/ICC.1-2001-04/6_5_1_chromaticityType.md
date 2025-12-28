# 6.5.1 chromaticityType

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

File Format for Color Profiles
© 2001 ICC
– 40 –
Spec ICC.1:2001-04
The encoding for the phosphor or colorant type field is such that:.
When the encoded value is 0000h, the actual set of chromaticity values shall be described. Otherwise, the
chromaticity values shall match the table values for the given phosphor type.
6.5.2  crdInfoType
This type contains the PostScript product name to which this profile corresponds and the names of the
companion CRDs.  Recall that a single profile can generate multiple CRDs.
If a companion CRD is not available for a given profile, then the character count field is zero and there is
no string.
Table 35 — Phosphor or colorant encoding
Phosphor or
Colorant Type
Encoded
Value
Channel 1 x,y
Channel 2 x,y
Channel 3 x,y
unknown
0000h
any
any
any
ITU-R BT.709
0001h
(0.640, 0.330)
(0.300, 0.600) 
(0.150, 0.060)
SMPTE RP145-1994
0002h
(0.630, 0.340)
(0.310, 0.595)
(0.155, 0.070)
EBU Tech.3213-E
0003h
(0.64 0.33)
(0.29, 0.60)
(0.15, 0.06)
P22
0004h
(0.625, 0.340)
(0.280, 0.605)
(0.155, 0.070)
Table 36 — crdInfoType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘crdi’ (63726469h) type signature
4..7
reserved, must be set to 0
8..11
PostScript product name character count, including termi-
nating null
uInt32Number
12..m-1
PostScript product name string
7-bit ASCII
m..m+3
Rendering intent 0 CRD character count, including termi-
nating null
uInt32Number
m+4
..n-1
Rendering intent 0 CRD name string
7-bit ASCII
n..n+3
Rendering intent 1 CRD character count, including termi-
nating null
uInt32Number
n+4..p-1
Rendering intent 1 CRD name string
7-bit ASCII
p..p+3
Rendering intent 2 CRD character count, including termi-
nating null
uInt32Number
p+4..q-1
Rendering intent 2 CRD name string 
7-bit ASCII
q..q+3
Rendering intent 3 CRD character count, including termi-
nating null
uInt32Number
q+4..r
Rendering intent 3 CRD name string
7-bit ASCII