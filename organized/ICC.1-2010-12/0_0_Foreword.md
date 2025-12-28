# 0.0 Foreword

v

Foreword
The International Color Consortium was formed with the primary intent of developing and administering a 
profile format standard, and for the registration of tag signatures and descriptions. The founding members of 
this consortium were: Adobe Systems Inc., Agfa-Gevaert N.V., Apple Computer, Inc., Eastman Kodak 
Company, FOGRA (Honorary), Microsoft Corporation, Silicon Graphics, Inc., Sun Microsystems, Inc., and 
Taligent, Inc. These companies committed to fully support the standard in their operating systems, platforms 
and applications. The consortium has since been expanded and now has over 60 members. 
In 2003 the ICC entered into a “Co-operative Agreement between ISO/TC130 and the International Color 
Consortium” which established the detailed procedures whereby ISO/TC130 (Graphic technology) and the 
International Color Consortium (ICC) will cooperate to continue the development of a series of ISO standards 
based on the work of the ICC, including the ICC Profile Specification. 
The initial version of the standard developed by the consortium has undergone various revisions and it was 
agreed by the ICC that ICC.1:2004-08, should be the first to be proposed as an International 
Standard under the Cooperative Agreement. This version, ICC.1:2010 
anagement —  
Architecture, profile format, and data structure — Part 1: Based on ICC.1:20
.
is an update to that document.  
ICC.1:2010 is technically identical to ISO 15076-1:2010, Image technology colour m

Profiles created in compliance with this specification are identified as Version 4.3.0.0 profiles.

vi 
 
Introduction 
0.1 General 
®
intent of this format is to provide a cross-platform profile format for the creation and interpretation of colour 
data. Such profiles can be used to translate between different colour encodings, and to transform colour data 
created using one device into another device’s native colour encoding. The acceptance of this format by 
application and operating system vendors allows end users to transparently move profiles, and images with 
embedded profiles, between different systems. For example, this allows a printer manufacturer to create a 
single profile for multiple applications and operating systems. 
ICC.1:2010 specifies the profile format defined by the International Color Consortium  (ICC). The 
It is assumed that the reader of this 
 has a good understanding of colour science and 
imaging, such as familiarity with CIE, ISO and IEC colour standards, general knowledge of device 
measurement and characterization, and familiarity with at least one operating system level colour 
management system. 
ICC Specification
0.2 International Color Consortium 
The International Color Consortium was formed with the primary intent of developing and administering a 
colour profile format standard, and for the registration of the associated tag signatures and descriptions. The 
founding members of this consortium were Adobe Systems Inc., Agfa-Gevaert N.V., Apple Computer, Inc., 
Eastman Kodak Company, FOGRA (Honorary), Microsoft Corporation, Silicon Graphics, Inc., Sun 
Microsystems, Inc., and Taligent, Inc. These companies committed to fully support the standard in their 
operating systems, platforms and applications. The consortium has since been expanded and now has over 
60 members. 
The initial version of the standard developed by the ICC has undergone various revisions, and it was agreed 
by the ICC that its revision 4.2 first be proposed as an International Standard. It is that revision which formed 
the basis of first edition of ISO 15076 (ISO 15076-1:2005). The second edition of ISO 15076-1 is based on ICC 
revision 4.3, which is a minor ICC revision and is therefore fully backward compatible with 4.2. All the 
technical specifications contained in the first edition (ISO 15076-1:2005) are also given in 
second edition, 
and new specifications exclusive to this second edition are clearly identified. Informative material has also 
been updated and clarified. The ICC will continue to administer its own version of ICC.1 and, if 
enhancements are made, will be seriously considered for future revisions of ISO 15076
. 
ISO/TC 130 will work to ensure that there are no significant differences between the ICC and ISO versions of 
ISO 15076
. 
the 
-1
-1/ICC.1
The ICC web site (www.color.org) provides supplementary information relevant to ISO 15076-1 and ICC.1 and
additional resources for developers and users. It also provides information on how to become a member of 
ICC. 
0.3 Colour management architecture and profile connection space 
The underlying architecture assumed in this 
 is based around a reference colour space that 
is unambiguously defined. The colour specification method selected was that defined by CIE which is 
internationally accepted. The CIE system enables a set of tristimulus values (CIEXYZ) to be specified for a 
coloured stimulus. These tristimulus values enable a user to determine whether colours match in appearance 
when viewed by a typical observer in a specific viewing environment. It follows that it is possible to define the 
colour appearance of a sample by these tristimulus values (or some defined transformation of them) for a 
specified state of viewer adaptation. The colour appearance is simply the appearance of the colour to a typical 
human observer, as opposed to the physical characteristics of the colour stimulus, which is not fully specified 
using tristimulus values. 
ICC specification

vii
 
Calculation of the CIEXYZ values for transmitting or reflecting media is achieved from the spectral sum-
product of the reflectance or transmittance of the sample, the relative spectral power distribution of the 
illumination source used to view it and the spectral 'sensitivity' of the standard observer. However, as CIE 
defines two standard observers, two measurement geometries (for reflecting media) and a large number of 
standard illuminants, it is necessary to restrict these options in order to have a colour specification system that 
is not ambiguous for a particular application. For this 
, the ICC has defined such a restriction, 
based on ISO 13655, and the resultant colour spaces are known as PCSXYZ and PCSLAB. Furthermore, the 
simple CIE system (whether CIEXYZ or the CIELAB values derived from them) does not accommodate the 
effect of surrounding stimuli to the sample being measured (which can be different for various types of media) 
or the illumination. Both of these affect appearance so the PCS values do not by themselves specify 
appearance. To overcome this problem, the PCS is used in two different ways. The first accounts only for the 
assumed state of chromatic adaptation of the viewer, and describes the colorimetry of actual originals and 
their reproductions, chromatically adapted to the PCS adopted white chromaticity, through the colorimetric 
rendering intents. The second, which describes the colorimetry of an image colour rendered to a standard 
reference medium under a specified viewing condition, is employed for the perceptual rendering intent and 
optionally for the saturation rendering intent. Thus, it can incorporate corrections for different states of viewer 
adaptation and other desired rendering effects, as well as accommodating differences between actual colour 
encoding and device dynamic ranges and colour gamuts, and those of the perceptual intent reference medium. 
When required, the viewing conditions can be specified to allow colour appearance to be determined for the 
colorimetric rendering intents. 
ICC specification
So, in summary, the PCS is based on CIEXYZ (or CIELAB) determined for a specific observer (CIE Standard 
1931 Colorimetric Observer, often known colloquially as the 2 degree observer), relative to a specific 
illuminant chromaticity (that of CIE D50), and measured with a specified measurement geometry (0°:45° or 
45°:0°), for reflecting media. Measurement procedures are also defined for transmitting and self-luminous 
media. Since the conversion from CIEXYZ to CIELAB is quite unambiguous, profile builders can use either 
colour space for the PCS; the colour management system is able to determine which has been used from a 
tag in the header. 
For colorimetric renderings where the measured data were not obtained relative to a D50 adopted white 
chromaticity, the profile builder is expected to adapt the data to achieve this. Therefore, a mechanism for 
identifying the chromatic adaptation used in such situations is provided. For the perceptual rendering intent 
the viewing conditions and reference medium are specified in order to provide a clear target for colour 
rendering and re-rendering (including gamut mapping). In the following paragraphs, the reference colour 
space, to which reference is made, needs to include the viewing conditions and reference medium when the 
perceptual intent is being considered. For the perceptual rendering intent, profile builders are expected to 
undertake any corrections for appearance effects if the viewing conditions used for monitors and transmitting 
media (such as dark surrounds) differ from those typical for reflecting media, and to account for differences 
between actual media and the reference medium. 
Figure 1 shows how a reference colour space can be used to provide the common interface for 
transformations between different colour encodings, as used by different devices, or even different operational 
modes of the same device. Without it, a separate transformation would be required for each pair of device 
modes. If there are n device modes to be supported in a system, and it is necessary to provide a 
transformation between each pair of device modes, n2 transforms would need to be defined and n new 
transforms would need to be defined every time a new device mode was added. As a new printer device 
mode can consist simply of a new paper type, this is not a practical solution. By using a reference colour 
space, only n transforms need be defined and only one new transform needs to be defined each time a new 
device mode is added; whatever device-to-device transforms are needed can be constructed by linking the 
source and destination profiles using the reference colour space as the interface.

viii 
 
Reference
colour space
T
T
T
T
T
T
T
RGB
printer
Digital
camera
Scanner
LCD
monitor
Printing
press
CMYK
printer
CRT
monitor
 
Key 
T 
colour management transform 
Figure 1 — Use of a reference colour space 
While images can be encoded directly in PCSXYZ or PCSLAB, this will not generally be the case. A number 
of colour encodings for open exchange have been standardized to meet a variety of needs. Depending on the 
use case, different bit depths, image states, reference media and colour gamuts are needed. Devices also 
have different characteristics resulting in different native encodings. Except for a few cases where default 
encodings for key system devices are used for exchange (like the sRGB encoding), it is not practical or 
productive to attempt to restrict system colour encoding support. 
For reasons of precision, it is usually desirable to define the transformation between the colour data encoding 
and the profile connection space (PCS) at a high precision. If the transformation between a colour data 
encoding and the PCS is provided with an image file, it can be utilized when images are reproduced. In order 
that the transformation between the colour data encoding and the PCS can be interpreted by all applications it 
is important that it be defined in an open specification. The profile format defined in ICC.1 provides that 
specification. 
0.4 Rendering intents 
In general, actual device colour gamuts will fail to match each other, and that of the perceptual intent 
reference medium, to varying degrees. Because of this mismatch, and because of the needs of different 
applications, four rendering intents (colour rendering styles) are defined in this ICC specification. Each one 
represents a different colour reproduction objective. The colorimetric rendering intents operate directly on

ix
 
measured colorimetric values, with correction for chromatic adaptation when the measured values were not 
obtained relative to the PCS adopted white chromaticity. The other rendering intents (perceptual and 
saturation) operate on colorimetric values which are adjusted in an as-needed fashion to account for any 
differences between devices, media, and viewing conditions. 
Two colorimetric rendering intents are specified in this 
, though only one is included fully 
constructed in the profile. The included media relative colorimetric intent is based on media-relative 
colorimetry, which is normalized relative to the unprinted media white for reflecting, transmitting, and self 
luminous media, or, in the case of colour encodings and capture, to the colour encoding values that 
correspond to the highest perceived brightness. Thus the media white will have the values of 100, 0, 0 in 
PCSLAB. This ensures that highlight clipping will not occur when the media-relative colorimetric intent is used. 
The use of media-relative colorimetry enables colour reproductions to be defined which maintain highlight 
detail, while keeping the medium ‘white’, even when the original and reproduction media differ in colour. 
However, this rendering intent introduces some change in all colours in the reproduction when the media 
whites of the source and destination do not match. 
ICC specification
The PCS adopted white is defined to be the radiance of a perfect reflecting diffuser illuminated by a source 
with a spectral power distribution matching that of CIE Illuminant D50. ICC profiles contain the values of the 
media white, adapted to be relative to the chromaticity of the PCS adopted white. For the ICC-absolute 
colorimetric rendering intent, all of the colorimetric values are re-calculated to be relative to the tristimulus 
values of the PCS adopted white. When source and destination viewing conditions are identical and an exact 
colour match is required for all within-gamut colours (including the source medium colour), the ICC-absolute 
colorimetric rendering intent should be used. This rendering intent can also be useful in other situations. 
The colour rendering of the perceptual and saturation rendering intents is vendor specific. The former, which 
is useful for general reproduction of pictorial images, typically includes tone scale adjustments to map the 
dynamic range of one medium to that of another, and gamut reshaping and mapping to deal with gamut 
mismatches. The latter has historically been useful for images which contain objects such as charts or 
diagrams, and usually involves compromises such as trading off preservation of hue in order to preserve the 
vividness of pure colours. As the saturation rendering intent is neither required to contain colorimetric 
characterization information or to use the perceptual intent reference medium, it is the only option, in 
proprietary systems, for providing colour rendering and re-rendering transforms to and from custom reference 
media represented in the PCS. For broader interoperability when using the saturation rendering intent, the 
perceptual reference medium can be used, and its use indicated. 
For perceptual transforms it is necessary, in order to optimize colour rendering, to provide a realistic target for 
the colour rendering. For this reason, a reference medium and reference viewing condition have been defined 
which apply only to the perceptual rendering. The reference medium is defined as a hypothetical reflection 
print on a substrate with a white having a neutral reflectance of 89 %, and a density range of 2,459 3. The 
reference viewing condition is the P2 condition specified in ISO 3664, i.e. D50 at 500 lx for viewing reflecting 
media. A neutral surround of 20 % reflectance is assumed. The colour gamut of the reference medium is 
qualitatively specified as that of a reflection print, and whatever colour gamut is used in the PCS is required to 
be consistent with the specified dynamic range of the perceptual reference medium. It is recommended that 
the reference gamut specified in ISO 12640-3 be used as a more explicit target gamut for improved 
interoperability. Profile creators should consider this gamut to be the target for perceptual intent colour 
rendering and re-rendering to the PCS. Likewise, the perceptual intent colour re-rendering from the PCS 
needs to assume this gamut as the starting gamut for colour re-rendering to the destination medium. However, 
even when the use of this gamut is indicated, perceptual intent transforms need to be designed to produce the 
best visual results, and need not conform exactly to this gamut in the PCS. 
The choice of a reference medium with a realistic black point for the perceptual intent provides a well-defined 
aim when colour rendering or re-rendering are required. Inputs with a dynamic range greater than a reflection 
print (e.g. a slide film image, or the colorimetry of high-range scenes) can have their highlights and shadows 
smoothly compressed to the range of the reference medium in such a way that these regions can be 
expanded again without undue loss of detail on output to wide-range media. Likewise, images from original 
media with limited dynamic range can be colour re-rendered to the expanded dynamic range of the reference 
medium, in order to produce better quality in subsequent reproductions. Bi-directional transform pairs (e.g. 
data-to-PCS and PCS-to-data for each rendering intent) in the profiles can be used to undo prior PCS-to-data 
colour re-rendering so that a differently optimized reproduction can be produced for a different reproduction 
medium.

x 
 
Profiles generally offer different transformations for different rendering intents. When the rendering intent is 
selected the corresponding transformation is selected by the colour management system. The choice of 
rendering intent is highly dependent upon the intended use. In general, the perceptual rendering intent is most 
applicable for the colour re-rendering of natural images, to make pleasing and aesthetically similar, but not 
exactly matching, reproductions on different media. The ICC-absolute colorimetric rendering intent is most 
appropriate for a proofing environment, where the colour reproduction obtained on one device is simulated on 
another. The media-relative colorimetric rendering intent is appropriate when mapping of the source medium 
white to the destination medium white is desired, but a full colour re-rendering is not. 
For those requiring further information, an extended discussion of many of the issues described above is 
provided in Annex D. 
0.5 Colour profiles 
Colour profiles provide colour management systems with the information necessary to convert colour data 
between different colour encodings, including device encodings. This 
 divides colour devices 
into three broad classifications, i.e. input devices, display devices and output devices. For each device class, 
a series of base algorithmic models are described which perform the transformation between colour 
encodings. Figures 2 and 3 show examples of these models, which provide different trade-offs in memory 
footprint, colour quality and performance results. The matrix tone reproduction curve (TRC) model is explained 
in detail in 8.3.3 and 8.4.3, the lutAToBType and lutBToAType in 10.10 and 10.11, and the 
multiProccessElementsType in 10.14. The necessary parameter data to implement these models is described 
in the appropriate tag type descriptions in Clause 10. This required data provides the information for the colour 
management framework default colour management module (CMM) to transform colour information between 
colour encodings. A representative architecture using these components is illustrated in Figure 4. 
ICC specification
NOTE 
Only the models shown in Figures 2d), 2e), 2f), 3d), 3e) and 3f) can be used if the device space has more 
than three components/colours. 
 
a) Using a matrix/TRC model 
 
b) Using a lutBToAType model 
 
c) Using a lutBToAType model

xi
 
 
d) Using a lutBToAType model 
 
e) Using a lutBToAType model 
 
f) Using a multiProcessElementsType tag 
Figure 2 — Examples of different ways of converting a colour from PCS to device space 
 
 
a) Using a matrix/TRC model 
 
b) Using a lutAToBType model

xii 
 
 
c) Using a lutBToAType model 
 
d) Using a lutBToAType model 
 
e) Using a lutBToAType model 
 
f) Using a multiProccessElementsType tag 
Figure 3 — Examples of different ways of converting a colour from device to PCS

xiii
 
 
Figure 4 — Colour management architecture 
0.6 Profile element structure 
The profile structure is defined as a header followed by a tag table followed by a series of tagged elements 
that can be accessed randomly and individually. This collection of tagged elements provides three levels of 
information for developers: required data, optional data and private data. An element tag table provides a 
table of contents for the tagging information in each individual profile. This table includes a tag signature, the 
beginning address offset and size of the data for each individual tagged element. Signatures in this ICC 
the element tag table and then randomly access and load into memory only the information necessary to their 
particular software application. Since some instances of profiles can be quite large, this provides significant 
savings in performance and memory. The detailed descriptions of the tags, along with their intent, are 
included later in this ICC specification. 
specification are defined as a 4-byte hexadecimal number. This tagging scheme allows developers to read in 
The required tags provide the complete set of information necessary for the CMM to translate colour 
information between the PCS and the data colour encoding. Each profile class determines which combination 
of tags is required. 
In addition to the required tags for each colour profile, a number of optional tags are defined that can be used 
for enhanced capabilities. In the case of required and optional tags, all of the signatures, an algorithmic 
description (where appropriate), and intent are registered with the International Color Consortium. Private data 
tags allow CMM developers to add proprietary value to their profiles. By registering just the tag signature and 
tag type signature, developers are assured of maintaining their proprietary advantages while maintaining 
compatibility with this ICC specification. However, since the overall philosophy of this format is to maintain an 
open, cross-platform standard, developers are encouraged to keep the use of private tags to an absolute 
minimum. 
0.7 Embedded profiles 
In addition to providing a cross-platform standard for the colour profile format, this 
 also 
describes the convention for embedding these profiles within graphics documents and images. Embedded 
profiles allow users to transparently move colour data between different computers, networks and even 
operating systems without having to worry if the necessary profiles are present on the destination systems. 
The intention of embedded profiles is to allow the interpretation of the associated colour data. Embedding 
profiles are described in Annex B of this 
. 
ICC specification
ICC specification

xiv 
 
0.8 
Other profiles 
Four profile types, in addition to the device profile types described above, are defined in this 
. 
DeviceLink profiles provide a dedicated transformation from one device encoding to another, which can be 
useful in situations where such a transformation is used frequently or has required optimisation to achieve 
specific objectives. (Figure 5 shows the various algorithmic models which can be used to construct a 
DeviceLink profile.) 
ICC specification
 
a) Using a TRC model 
 
b) Using a matrix and TRC model 
 
c) Using a colour lookup table (CLUT), and a TRC model 
 
d) Using a CLUT, a matrix, and a TRC model

xv
 
 
e) Using a multiProccessElementsType tag 
Figure 5 — Examples of converting a colour from device to device using a DeviceLink profile 
ColorSpace profiles provide transformations between standard colour encodings and the PCS, providing a 
means for supporting existing and future colour encodings with backward compatibility. Abstract profiles are 
defined from PCS to PCS and enable colour transformations to be defined that provide some specific colour 
effects. NamedColor profiles provide a mechanism for specifying the relationship between device values and 
the PCS for specific colours, rather than for general images. 
0.9 Organizational description of this ICC specification 
This ICC specification addresses a very complex set of issues and it has been organized to provide a clear, 
clean, and unambiguous explanation of the entire format. To accomplish this, the overall presentation is from 
a top-down perspective, beginning with the summary overview presented above, followed by the necessary 
background information and definitions needed for unambiguous interpretation of the text. A description of the 
PCS and rendering intents is then provided before continuing down at increasing levels of detail into a byte 
stream description of the format. Clause 6 describes the PCS and rendering intents; Clause 7 describes the 
structure of the various fields required in a profile; and Clause 8 describes the content of the required tags for 
each profile class. Clause 9 lists the various tags (optional and required) and briefly summarizes the function 
of the tags as well as listing the signature and permitted tag types for each. The tag types are defined in 
Clause 10. Annex A provides additional information pertaining to the data colour encodings and rendering 
intents used in this 
 while Annex B provides details for embedding profiles into EPS, TIFF, 
and JPEG files. Annex C provides a general description of the PostScript Level 2 tags used in this ICC 
information pertaining to chromatic adaptation and the chromaticAdaptationTag while Annex F describes 
some computational models assumed in this 
. Annex G summarizes in tabular form the 
required tags for each profile class as specified in Clause 8. 
ICC specification
specification while Annex D provides some background material on the PCS. Annex E provides additional 
ICC specification
0.10 Patent statement 
The International Color fConsortium (ICC) draws attention to the fact that it is claimed that 
compliance with this ICC specification can involve the use of a patent concerning the outputResponseTag, 
(support of the outputResponseTag is optional), given in 9.2.36. 
right has assured the ICC that he is willing to negotiate licences under reasonable and non-discriminatory 
terms and conditions with applicants throughout the world. In this respect, the statement of the holder of this 
patent right is registered with ICC. Information may be obtained from: 
ICC takes no position concerning the evidence, validity and scope of this patent right. The holder of this patent 
Intellectual Property Standards and Transactions 
Eastman Kodak Company 
343 State Street,  
Rochester, NY 14650 
USA 
Attention is drawn to the possibility that some of the elements of this ICC specification may be the subject of 
patent rights other than those identified above. I
 shall not be held responsible for identifying any or all such 
patent rights. 
CC



ICC SPECIFICATION  
 
 

Image technology colour management — Architecture, profile 
format and data structure  

Scope 
operate. This architecture supports the exchange of information which specifies the intended colour image 
processing of digital data. The required reference colour spaces and the data structures (tags) are also 
specified. 
ICC.1 specifies a colour profile format and describes the architecture within which it can 
NOTE 
The technical content of 
is identical to that of 
:2010. 

ISO 5076-1

Normative references 
The following referenced documents are indispensable for the application of this document. For dated 
references, only the edition cited applies. For undated references, the latest edition of the referenced 
document (including any amendments) applies. 
ISO 5-3, Photography and graphic technology — Density measurements — Part 3: Spectral conditions 
ISO 639-1, Codes for the representation of names of languages — Part 1: Alpha-2 code 
ISO/IEC 646, Information technology — ISO 7-bit coded character set for information interchange 
ISO 3166-1, Codes for the representation of names of countries and their subdivisions — Part 1: Country 
codes 
ISO 3664, Graphic technology and photography — Viewing conditions 
ISO 13655, Graphic technology — Spectral measurement and colorimetric computation for graphic arts 
images 
DIN 16536-2, Testing of prints and printing inks in graphic technology — Colour density measurements on on-
press or off-press prints — Part 2: Instrument specifications for reflection densitometers and their calibration 
EBU Tech. 3213-E, EBU standard for chromaticity tolerances for studio monitors 
ITU-R BT.709-2, Parameter values for the HDTV standards for production and international programme 
exchange 
SMPTE RP 145, SMPTE C Color Monitor Colorimetry. Available from: <http://store.smpte.org/category-
s/22.htm> 
Internet RFC 1321, The MD5 Message-Digest Algorithm, R. Rivest, April 1992, Available from Internet  
<ftp://www.ietf.org/rfc/rfc1321.txt> 
IEEE 754, Standard for Binary Floating-Point Arithmetic. Available from: <http://ieeexplore.ieee.org>