# 0.166 Annex D Profile Connection Space explanation

File Format for Color Profiles
© 2001 ICC
– 78 –
Spec ICC.1:2001-04
Annex D
Profile Connection Space explanation
D.1  Introduction
This Appendix is intended to clarify certain issues of interpretation in the ICC Profile Format.
The goal of color management is to provide the capability of maintaining control over color rendering
among various devices and media that may be interconnected through a computer system or network. To
achieve this goal, the color characteristics of each device are determined and encapsulated in a device
profile, which is a digital representation of the relation between device coordinates and a device-indepen-
dent specification of color. 
By device coordinates we mean the numerical quantities through which a computer system communicates
with a color peripheral—such as the digital code values used to drive a monitor or printer, or the digital sig-
nals received from a scanner. These quantities are usually labeled RGB (or CMYK), but the labels identify
the channels of the device rather than specific visual colors; the quantities are often encoded as unsigned
8-bit integers for each channel in the typical digital interface.
The device-independent specification is best given in a color space based on human visual experience.
Thus, a device profile provides a means of translating (or transforming) color image data from device
coordinates into a visual color space or vice versa. 
Furthermore, if the various profiles available to a color-management system are referenced to the same
visual color space, the system can translate data from one device’s coordinates to another’s—while main-
taining color consistency—by (conceptually) passing through the intermediary of the visual color space;
the latter, then, constitutes a standard interface for color communication, allowing profiles to be connected
together in a meaningful sequence. A color space used in this way may be termed a Profile Connection
Space (PCS). For example, the transformation of a color image from a scanner into monitor coordinates
can be described as a transformation into the PCS (via the scanner’s device profile) followed by a transfor-
mation out of the PCS (via the monitor’s device profile). In practice, these successive transformations may
be implemented in a variety of ways, and the image may never actually be represented in the PCS on disk
or in computer memory. Thus, the PCS is to be regarded as a convenient reference for the definition of
profiles—as an intermediate, or virtual, stage of the image processing—, in contrast to an interchange or
exchange color space, which is an encoding for the storage and transmission of color images. The issues
regarding the choice or design of a PCS are somewhat different from those related to an interchange
space; this annex is concerned only with PCS issues.
A PCS consists of a coordinate system for color space and an interpretation of the data represented in that
coordinate system. In fact, multiple coordinate systems can easily be supported in the same or different
color-management systems, as long as they share a common interpretation, since it is usually a well-
defined and relatively simple mathematical task to transform from one coordinate system to another. How-
ever, if the interpretation of the represented colors is different, there may be no satisfactory way of translat-
ing the data from one to another.
The purpose of this paper is to present an unambiguous interpretation for the PCS implicit in the ICC Pro-
file Format. It is especially important in the heterogeneous environments currently found on desktop plat-
forms and networks to establish this interpretation in an open, non-proprietary specification, so that
different color-management systems can communicate with each other and exchange profiles within and
across platforms and operating systems.