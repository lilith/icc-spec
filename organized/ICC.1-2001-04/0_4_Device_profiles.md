# 0.4 Device profiles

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