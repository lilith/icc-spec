# 0.167 D.1 Introduction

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

File Format for Color Profiles
© 2001 ICC
– 79 –
Spec ICC.1:2001-04
D.2  Colorimetry and its interpretation
The issue of interpretation has received little attention in the recent past, because it has been widely
believed that the choice of a suitable coordinate system—preferably one founded on CIE colorimetry, a
system of measurement and quantification of visual color stimuli created and promoted by the Commission
Internationale de l’Éclairage—would suffice to guarantee device independence. The notion was that color-
imetric matching of the renderings on various media was the key to satisfactory color reproduction, and
that interpretation was not needed. However, although colorimetry can be an essential element of a suc-
cessful approach to color management, it is usually necessary to modify the colorimetric specification for
renderings on different media.
Different media require different physical color stimuli, in certain cases, because they will be viewed in dif-
ferent environments—e.g., different surround conditions or illuminants; the observers, therefore, will expe-
rience different adaptive effects. In order to preserve the same color appearance in these different
environments, the colorimetry must be corrected to compensate for the adaptation of the human visual
system and for physical differences in the viewing environments, such as flare. Although color appearance
is still an active research topic, the most common forms of adaptation are understood reasonably well, so
that the required corrections in the colorimetry for different viewing conditions can be modeled with suffi-
cient accuracy. 
There are other reasons why the colorimetry may be altered for specific media. For instance, hard-copy
media—even those intended for the same viewing conditions—differ considerably in their dynamic range
and color gamut. A well-crafted rendering of an image on a specific medium will take advantage of the
capabilities of that medium without creating objectionable artifacts imposed by its limitations. For instance,
the tone reproduction of the image should provide sufficient contrast in the midtones without producing
blocked-up shadows or washed-out highlights. The detailed shape of the tone curve will depend on the
minimum and maximum densities (Dmin and Dmax) attainable in the medium. Clearly, there is consider-
able art involved in shaping the tone-reproduction and color-reproduction characteristics of different media,
and much of this art is based on subjective, aesthetic judgments. As a result, the substrate (paper, trans-
parency material, etc.) and the colorants used in a medium will be exploited to impart a particular “person-
ality” to the reproduction that is characteristic of the medium. 
Furthermore, the desired behavior of a color-management system depends strongly on artistic intent. If the
output medium is identical to the input medium—say, 35-mm slides—, the desired behavior is typically to
create a duplicate of the original. But if the two media are different, it is not so obvious what the default
behavior should be. In some cases, the intent may be to retain all or part of the personality of the original;
in other cases, it may be more important to remove the personality of the original and replace it with a fresh
rendering that has the full personality of the output medium. Sometimes the simulation of a third medium
may be important—as when an image is displayed on a monitor to preview a rendering on a dye-diffusion
printer, retaining (as well as possible) the personality of an original image scanned from a photographic
print! It is essential to the success of color-management systems that a broad range of options be kept
open. The interpretation of the PCS merely defines the particular default behavior that will be facilitated by
the system without explicit intervention by the application or user. Alternative behaviors are not excluded
by this choice; they simply will not be the default and will require more work.
With this context in mind, we present the following interpretation: 
The PCS represents desired color appearances. 
Here, the term desired is used to indicate that the interpretation is oriented towards colors to be produced
on an output medium. It also is used to imply that these colors are not restricted by the limitations of any
particular output medium. It is helpful here to conceptualize a “reference reproduction medium”, with a
large gamut and dynamic range, as the target medium for the desired colors. Consequently, it is the