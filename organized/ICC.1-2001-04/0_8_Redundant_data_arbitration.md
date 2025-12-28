# 0.8 Redundant data arbitration

File Format for Color Profiles
© 2001 ICC
– 3 –
Spec ICC.1:2001-04
0.5  Profile element structure
The profile structure is defined as a header followed by a tag table followed by a series of tagged elements
that can be accessed randomly and individually. This collection of tagged elements provides three levels of
information for developers: required data, optional data and private data. An element tag table provides a
table of contents for the tagging information in each individual profile. This table includes a tag signature,
the beginning address offset and size of the data for each individual tagged element. Signatures in this
specification are defined as a four-byte hexadecimal number. This tagging scheme allows developers to
read in the element tag table and then randomly access and load into memory only the information neces-
sary to their particular software application. Since some instances of profiles can be quite large, this pro-
vides significant savings in performance and memory. The detailed descriptions of the tags, along with
their intent, are included later in this specification.
The required tags provide the complete set of information necessary for the default CMM to translate color
information between the profile connection space and the native device space. Each profile class deter-
mines which combination of tags is required. For example, a multi-dimensional lookup table is required for
output devices, but not for display devices.
In addition to the required tags for each device profile, a number of optional tags are defined that can be
used for enhanced color transformations. Examples of these tags include PostScript Level 2 support, cali-
bration support, and others. In the case of required and optional tags, all of the signatures, an algorithmic
description, and intent are registered with the International Color Consortium.
Private data tags allow CMM developers to add proprietary value to their profiles. By registering just the
tag signature and tag type signature, developers are assured of maintaining their proprietary advantages
while maintaining compatibility with this specification. However, the overall philosophy of this format is to
maintain an open, cross-platform standard, therefore the use of private tags should be kept to an absolute
minimum.
0.6  Embedded profiles
In addition to providing a cross-platform standard for the actual disk-based profile format, this specification
also describes the convention for embedding these profiles within graphics documents and images.
Embedded profiles allow users to transparently move color data between different computers, networks
and even operating systems without having to worry if the necessary profiles are present on the destina-
tion systems.   The intention of embedded profiles is to allow the interpretation of the associated color data.
Embedding specifications are described in  of this document.
0.7  Registration authority
This specification requires that signatures for CMM type, device manufacturer, device model, profile tags
and profile tag types be registered to insure that all profile data is uniquely defined. The registration author-
ity for these data is the ICC Technical Secretary.  See the ICC Web Site (www.color.org) for contact infor-
mation.
If and when this document becomes an International Standard this registration responsibility must be
brought into conformance with ISO procedures. These procedures are being investigated on behalf of ICC
and TC130. 
0.8  Redundant data arbitration
There are several methods of color rendering described in the following structures that can function within
a single CMM. If data for more than one method are included in the same profile, the following selection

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