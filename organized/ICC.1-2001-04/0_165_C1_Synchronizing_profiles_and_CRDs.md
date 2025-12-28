# 0.165 C.1 Synchronizing profiles and CRDs

File Format for Color Profiles
© 2001 ICC
– 75 –
Spec ICC.1:2001-04
Annex C
PostScript Level 2 Tags
The PostScript Level 2 tags are provided in order to control exactly the PostScript Level 2 operations that
should occur for a given profile. These tags are only valid for PostScript Level 2 (and conceivably future
versions of PostScript) devices, and are not generally supported in PostScript Level 1 devices. In addition,
some of the tags may correspond to PostScript operations that are not supported in all PostScript Level 2
devices. Using such tags requires first checking for the available operators. All operators described in the
PostScript Language Reference Manual, second edition, are available on all PostScript Level 2 devices.
Documentation for extensions to PostScript Level 2 are available through Adobe’s Developer Support
Organization. In addition, guidelines for PostScript compatibility with this profile format are available. For
details of such operator support, compatibility guidelines, the PostScript Level 2 device independent color
model, or other PostScript-related issues contact Adobe’s Developer Support Organization.
In general, there is a straightforward relationship between the profile’s header fields and tags, and these
PostScript tags. It is anticipated that the various CMSs that support this profile format will also provide sup-
port for these optional PostScript tags. To verify such support contact the CMS vendors directly. In cases
where such support is provided, and the desired model of operations is the same for PostScript processing
as it is for CMS processing, these tags can be omitted, since all necessary information is in the profile
itself. In the case where such CMS support is in question or processing different than that provided by an
arbitrary CMS is desired, these tags can be populated to provide exact control over the PostScript pro-
cessing. For example, if private tags are used in the profile to achieve a non-public type of processing on
certain CMSs, such processing can be achieved on a PostScript device by populating the appropriate
PostScript tags.
Some of the PostScript tags have a tag type of textType or uInt8Type. This choice is provided in order to
match the properties of the communications channel to the data in these tags. Encoding the data in
uInt8Type form is recommended to save memory and/or reduce transmission times. Applications and driv-
ers may convert it to ASCII Coded PostScript, Binary Coded PostScript, or Token Binary Coded PostScript
or leave it in binary format to match the requirements of the communications channel. Applications and
drivers are responsible for this potential conversion from binary data to channel compatible data. The data
should be encoded in textType in those cases where the amount of data is relatively small or where the
conversion from binary to channel compatible data is not available.
The PostScript contained in these tags is not self evaluating - it simply provides operands. These operands
must be followed by operators like setcolorspace, setcolorrendering, and findcolorrendering.
C.1  Synchronizing profiles and CRDs
ICC profiles (profiles) on the host and PostScript color rendering dictionaries (CRDs) in the printer can con-
tain identical information for color transformations.  In order to reduce printer memory requirements and
PostScript transmission times it is advantageous to synchronize profiles and CRDs.
CRDs should be created with an optional CreationDate field indicating the date/time of CRD creation or
most recent modification.  This should correspond to the date/time field of any companion profiles.  This
profile information is available in the profile’s header and the calibrationDateTimeTag.  Even if no compan-
ion profile is constructed, this field should still be supplied in CRDs.  Companion means embodying the
same transformation, but in a different format -- profile vs. CRD.
CreationDate is a PostScript string whose format closely follows the format defined by the International
Standard ASN.1 (Abstract Syntax Notation One, defined in CCITT X.208 or ISO/IEC 8824). This string is of
the form:
(YYYYMMDDHHmmSSOHH'mm')

File Format for Color Profiles
© 2001 ICC
– 76 –
Spec ICC.1:2001-04
where
YYYY is the year
MM is the month (01-12)
DD is the day (01-31)
HH is the hour (00-23)
mm are the minutes (00-59)
SS are the seconds (00-59)
O is the relation of local time to GMT where + indicates that local time is later than GMT,
 - indicates that local time is earlier than GMT, and Z indicates that local time is GMT
HH' is the absolute value of the offset from GMT in hours
mm' is the absolute value of the offset from GMT in minutes
Trailing fields other than the year are optional. The default value for day and month is 1; all other numerical
fields default to 0. If no GMT information is specified, the relationship of the specified time to GMT is con-
sidered unknown. Whether the time zone is known or not, the rest of the date should be specified in local
time.
Profiles should be extended with the optional tag crdInfoTag.  This tag contains the PostScript product
name to which this profile corresponds and the names of the companion CRDs.  See 6.5.2 for the format.
CreationDate and crdInfoTag can be synchronized in different ways depending on the availability of
bidirectional communications between the host and printer, as well as whether the CRD came with the
printer or was downloaded from the host in the field.
When bidirectional communications are available one can query the printer and determine the availability
of a given CRD and its associated CreationDate. When such communications are not available, the list of
printer resident CRDs and their CreationDate entries are available through the printer’s PPD and the host
profile registry.
PPDs currently contain the names of the CRDs that ship with a printer. The PPD format will be extended to
also contain the CreationDate entry for each CRD. For those CRDs downloaded (or deleted) in the field,
the registry should be updated accordingly. The existence and form of this registry may differ from platform
to platform.
There are 3 cases to consider.
1) CRDs and profiles made together.
If one wants to know whether it is necessary to construct and download a CRD for a given profile one can:
a)
Optionally check to see if the profile corresponds to the printer by comparing the PostScript product
name field in the crdInfoTag and the printer’s product name. The product name for the printer is deter-
mined using the PostScript product operator or from the PPD. One may want to perform this step to
limit the user’s selection of profiles to only those appropriate for the printer.

File Format for Color Profiles
© 2001 ICC
– 77 –
Spec ICC.1:2001-04
b)
Based on the desired rendering intent, check to see if the printer has a CRD of the appropriate name
as found in crdInfoTag.
c)
If b) is successful, compare the profile’s date/time field to the CRD’s CreationDate.  If a match, then the
profile doesn’t need to be downloaded -- the companion CRD already exists and is used for the job.  If
not successful in a), b) or c) see 2) below.
2) CRDs generated from ICC profiles and then downloaded.
One can download a CRD for just a job in which case future synchronization is not an issue.  Or one can
make the CRD persistent in the printer.  In this case one fills in the CRD CreationDate field, updates the
registry, and updates the profile to have the appropriate crdInfoTag tag.
3) CRD in printer for which no profiles exist.
This is mainly a problem for CRDs that exist today without companion profiles.  If one wants to make a
companion profile and have synchronization with CRDs one can:
a)
Use the CRD’s CreationDate field if available for the date/time field of the profile.
b)
Update the CRD in the printer, and the registry, with the CreationDate corresponding to the new pro-
file’s date/time field.
In both cases the profile’s crdInfoTag should be filled in appropriately.
This works like 1) with the exception that the CRD updates may be volatile to power cycles of the printer.
Such power cycles should result in the registry being updated.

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