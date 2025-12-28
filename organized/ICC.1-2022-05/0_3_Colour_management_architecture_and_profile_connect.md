# 0.3 Colour management architecture and profile connection space

The underlying architecture assumed in this document is based around a reference colour space that is 
unambiguously defined. The colour specification method selected was that defined by CIE which is 
internationally accepted. The CIE system enables a set of tristimulus values (CIEXYZ) to be specified for a 
coloured stimulus. These tristimulus values enable a user to determine whether colours match in appearance 
when viewed by a typical observer in a specific viewing environment. It follows that it is possible to define the 
colour appearance of a sample by these tristimulus values (or some defined transformation of them) for a 
specified state of viewer adaptation. The colour appearance is simply the appearance of the colour to a typical 
human observer, as opposed to the physical characteristics of the colour stimulus, which is not fully specified 
using tristimulus values. 
Calculation of the CIEXYZ values for transmitting or reflecting media is achieved from the spectral sum-product 
of the reflectance or transmittance of the sample, the relative spectral power distribution of the illumination 
source used to view it and the spectral 'sensitivity' of the standard observer. However, as CIE defines two 
standard observers, two measurement geometries (for reflecting media) and a large number of standard 
illuminants, it is necessary to restrict these options in order to have a colour specification system that is not 
ambiguous for a particular application. For this document, the ICC has defined such a restriction, based on 
ISO 13655, and the resultant colour spaces are known as PCSXYZ and PCSLAB. Furthermore, the simple CIE 
system (whether CIEXYZ or the CIELAB values derived from them) does not accommodate the effect of

vi 
 
surrounding stimuli to the sample being measured (which can be different for various types of media) or the 
illumination. Both of these affect appearance so the PCS values do not by themselves specify appearance. To 
overcome this problem, the PCS is used in two different ways. The first accounts only for the assumed state of 
chromatic adaptation of the viewer, and describes the colorimetry of actual originals and their reproductions, 
chromatically adapted to the PCS adopted white chromaticity, through the colorimetric rendering intents. The 
second, which describes the colorimetry of an image colour rendered to a standard reference medium under a 
specified viewing condition, is employed for the perceptual rendering intent and optionally for the saturation 
rendering intent. Thus, it can incorporate corrections for different states of viewer adaptation and other desired 
rendering effects, as well as accommodating differences between actual colour encoding and device dynamic 
ranges and colour gamuts, and those of the perceptual intent reference medium. When required, the viewing 
conditions can be specified to allow colour appearance to be determined for the colorimetric rendering intents. 
So, in summary, the PCS is based on CIEXYZ (or CIELAB) determined for a specific observer (CIE Standard 
1931 Colorimetric Observer, often known colloquially as the 2 degree observer), relative to a specific illuminant 
chromaticity (that of CIE D50), and measured with a specified measurement geometry (0°:45° or 45°:0°), for 
reflecting media. Measurement procedures are also defined for transmitting and self-luminous media. Since the 
conversion from CIEXYZ to CIELAB is quite unambiguous, profile builders can use either colour space for the 
PCS; the colour management system is able to determine which has been used from a tag in the header. 
For colorimetric renderings where the measured data were not obtained relative to a D50 adopted white 
chromaticity, the profile builder is expected to adapt the data to achieve this. Therefore, a mechanism for 
identifying the chromatic adaptation used in such situations is provided. For the perceptual rendering intent the 
viewing conditions and reference medium are specified in order to provide a clear target for colour rendering 
and re-rendering (including gamut mapping). In the following paragraphs, the reference colour space, to which 
reference is made, needs to include the viewing conditions and reference medium when the perceptual intent 
is being considered. For the perceptual rendering intent, profile builders are expected to undertake any 
corrections for appearance effects if the viewing conditions used for monitors and transmitting media (such as 
dark surrounds) differ from those typical for reflecting media, and to account for differences between actual 
media and the reference medium. 
Figure 1 shows how a reference colour space can be used to provide the common interface for transformations 
between different colour encodings, as used by different devices, or even different operational modes of the 
same device. Without it, a separate transformation would be required for each pair of device modes. If there are 
n device modes to be supported in a system, and it is necessary to provide a transformation between each pair 
of device modes, n2 transforms would need to be defined and n new transforms would need to be defined every 
time a new device mode was added. As a new printer device mode can consist simply of a new paper type, this 
is not a practical solution. By using a reference colour space, only n transforms need be defined and only one 
new transform needs to be defined each time a new device mode is added; whatever device-to-device 
transforms are needed can be constructed by linking the source and destination profiles using the reference 
colour space as the interface.

vii 
 
Key 
T 
colour management transform 
Figure 1 — Use of a reference colour space 
While images can be encoded directly in PCSXYZ or PCSLAB, this will not generally be the case. A number of 
colour encodings for open exchange have been standardized to meet a variety of needs. Depending on the use 
case, different bit depths, image states, reference media and colour gamuts are needed. Devices also have 
different characteristics resulting in different native encodings. Except for a few cases where default encodings 
for key system devices are used for exchange (like the sRGB encoding), it is not practical or productive to 
attempt to restrict system colour encoding support. 
For reasons of precision, it is usually desirable to define the transformation between the colour data encoding 
and the profile connection space (PCS) at a high precision. If the transformation between a colour data encoding 
and the PCS is provided with an image file, it can be utilized when images are reproduced. In order that the 
transformation between the colour data encoding and the PCS can be interpreted by all applications it is 
important that it be defined in an open specification. The profile format defined in this document provides that 
specification.