# 4.2 ASCII string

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