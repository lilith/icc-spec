# 0.3 International Color Consortium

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