# 0.1 Intended audience

File Format for Color Profiles
© 2001 ICC
– 1 –
Spec ICC.1:2001-04
0  Introduction
This specification describes the International Color Consortium® profile format. The intent of this format is
to provide a cross-platform device profile format. Such device profiles can be used to translate color data
created on one device into another device’s native color space. The acceptance of this format by operating
system vendors allows end users to transparently move profiles and images with embedded profiles
between different operating systems. For example, this allows a printer manufacturer to create a single
profile for multiple operating systems.
A large number of companies and individuals from a variety of industries participated in very extensive dis-
cussions on 
these 
issues. 
Many 
of 
these discussions occurred 
under the 
auspices of
Forschungsgesellschaft Druck e.V. (FOGRA), the German graphic arts research institute, during 1993.
The present specification evolved from these discussions and the ColorSync™ 1.0 profile format. 
This is a very complex set of issues and the organization of this document strives to provide a clear, clean,
and unambiguous explanation of the entire format. To accomplish this, the overall presentation is from a
top-down perspective, beginning with a summary overview and continuing down into more detailed specifi-
cations to a byte stream description of format.
0.1  Intended audience
This specification is designed to provide developers and other interested parties a clear description of the
profile format. A nominal understanding of color science is assumed, such as familiarity with the CIELAB
color space, general knowledge of device characterizations, and familiarity of at least one operating sys-
tem level color management system.
0.2  Organizational description of this specification
This specification is organized into a number of major clauses and annexes. Each clause and subclause is
numbered for easy reference. A brief introduction is followed by a detailed summary of the issues involved
in this document including: International Color Consortium, device profiles, profile element structure,
embedded profiles, registration authority, and color model arbitration.
Clause 1 describes the scope of this specification.
Clause 2 provides the normative references for this specification.
Clause 3 describes the conformance requirements for this specification.
Clause 4 provides general definitions used within this specification.
Clause 5 provides descriptions of notations, symbols and abbreviations used in this specification.
Clause 6 describes the requirements of this specification.  6.1 describes the format header definition.  6.2
describes the tag table.  6.3 provides a top level view of what tags are required for each type of profile clas-
sification and a brief description of the algorithmic models associated with these classes. Four additional
color transformation formats are also described: device link, color space conversion, abstract transforma-
tions, and named color transforms.  6.4 is a detailed algorithmic and intent description of all of the tagged
elements described in the previous clauses.  6.5 provides a byte stream definition of the structures that
make up the tags in 6.4.
Annex A describes the color spaces used in this specification.  Annex B provides the necessary details to
embed profiles into PICT, EPS, TIFF, and JFIF files. Annex C provides a general description of the Post-