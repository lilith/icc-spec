# 2 Normative references

File Format for Color Profiles
© 2001 ICC
– 4 –
Spec ICC.1:2001-04
algorithm should be used by the software implementation: if an 8-bit or 16-bit lookup table is present, it
should be used; if a lookup table is not present (and not required), the appropriate default modeling param-
eters are used. 
1  Scope
This specification defines the data necessary to describe the color characteristics used to input, display, or
output images, and an associated file format for the exchange of this data.
2  Normative references
The following standards contain provisions which, through reference in this text, constitute provisions of
this specification. At the time of publication, the editions indicated were valid. All standards are subject to
revision, and parties to agreements based on this specification are encouraged to investigate the possibil-
ity of applying the most recent editions of the standards indicated below. Members of ISO and IEC main-
tain registers of currently valid International Standards.
CIE Publication 15.2-1986, “Colorimetry, Second Edition”
EBU Tech. 3213-E: EBU standard for chromaticity tolerances for studio monitors
ISO 5-1:1984, “Photography -- Density measurements -- Part 1: Terms, symbols and notations”
ISO 5-2:1991, “Photography -- Density measurements -- Part 2: Geometric conditions for transmission
density”
ISO 5-4:1995, “Photography -- Density measurements -- Part 4: Geometric conditions for reflection
density”         
ISO/IEC 646:1991, “Information technology -- ISO 7-bit coded character set for information interchange”
ISO 3664:1975, “Photography -- Illumination conditions for viewing colour transparencies and their
reproductions”
ISO/IEC 8824-1:1995, “Information technology -- Abstract Syntax Notation One (ASN.1): Specification of
basic notation”
ISO/IEC 10918-1:1994, “Information technology -- Digital compression and coding of continuous-tone still
images: Requirements and guidelines”
ISO/DIS 12234, “Photography -- Electronic still picture cameras -- Removeable memory (TIFF/EP)”
ISO/FDIS 12639, “Graphic Technology -- Prepress digital data exchange -- Tag image file format for
image technology (TIFF/IT)”  
ISO 12641:1997, “Graphic technology -- Prepress digital data exchange -- Colour targets for input
scanner calibration”
ISO 12642:1996, “Graphic technology -- Prepress digital data exchange -- Input data for characterization
of 4-colour process printing”
ISO 13655:1996, “Graphic technology -- Spectral measurement and colorimetric computation for graphic
arts images”

File Format for Color Profiles
© 2001 ICC
– 5 –
Spec ICC.1:2001-04
ITU-R BT.709-2, Parameter values for the HDTV standards for production and international programme
exchange
PICT Standard Specifications, published by Apple Computer, Inc.
PostScript Language Reference Manual, Second Edition, Adobe Systems Inc.
SMPTE RP 145-1994: SMPTE C Color Monitor Colorimetry
TIFF 6.0 Specification, published by Adobe Systems Incorporated.
3  Conformance
Any color management system, application, utility or device driver that is in conformance with this specifi-
cation shall have the ability to read the profiles as they are defined in this specification. Any profile-gener-
ating software and/or hardware that is in conformance with this specification shall have the ability to create
profiles as they are defined in this specification. ICC conforming software will use the ICC profiles in an
appropriate manner.
4  Definitions
For the purposes of this specification, the following definitions shall apply:
4.1
aligned
A data element is aligned with respect to a data type if the address of the data element is an integral multi-
ple of the number of bytes in the data type.
4.2
ASCII string
A sequence of bytes, each containing a graphic character from ISO/IEC 646, the last character in the
string being a NULL (character 0/0).
4.3
big-endian
Addressing the bytes within a 16, 32 or 64-bit value from the most significant to the least significant, as
the byte address increases.
4.4
byte 
An 8-bit unsigned binary integer.
4.5
byte offset
The number of bytes from the beginning of a field.
4.6
fixed point representation
A method of encoding a real number into binary by putting an implied binary point at a fixed bit position.
See Table 3 in 5.3.3 for an example.
Many of the tag types contain fixed point numbers. Several references can be found (MetaFonts, etc.)
illustrating the preferability of fixed point representation to pure floating point representation in very struc-
tured circumstances.