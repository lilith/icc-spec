# 0.2 Organizational description of this specification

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

File Format for Color Profiles
© 2001 ICC
– 2 –
Spec ICC.1:2001-04
Script Level 2 tags used in this specification. Annex D is a paper describing details of the profile connection
space.  Annex E provide details on the chromaticAdaptationTag.  Annex F is a summary of the changes
made in the last few revisions of the spec.  The C language ICC header file has been removed as an
appendix.  It is available on the ICC web site as file ICC.3.
0.3  International Color Consortium
Considering the potential impact of this specification on various industries, a consortium has been formed
that will administer this specification and the registration of tag signatures and descriptions. The founding
members of this consortium are: Adobe Systems Inc., Agfa-Gevaert N.V., Apple Computer, Inc., Eastman
Kodak Company, FOGRA (Honorary), Microsoft Corporation, Silicon Graphics, Inc., Sun Microsystems,
Inc., and Taligent, Inc (resigned). These companies have committed to fully support this specification in
their operating systems, platforms and applications.
0.4  Device profiles
Device profiles provide color management systems with the information necessary to convert color data
between native device color spaces and device independent color spaces. This specification divides color
devices into three broad classifications: input devices, display devices and output devices. For each device
class, a series of base algorithmic models are described which perform the transformation between color
spaces. These models provide a range of color quality and performance results. Each of the base models
provides different trade-offs in memory footprint, performance and image quality. The necessary parame-
ter data to implement these models is described in the required portions on the appropriate device profile
descriptions. This required data provides the information for the color management framework default
color management module (CMM) to transform color information between native device color spaces. A
representative architecture using these components is illustrated in Figure 1 below.
Figure 1 — Color management architecture