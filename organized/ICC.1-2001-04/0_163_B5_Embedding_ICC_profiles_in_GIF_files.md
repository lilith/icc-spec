# 0.163 B.5 Embedding ICC profiles in GIF files

File Format for Color Profiles
© 2001 ICC
– 74 –
Spec ICC.1:2001-04
B.5  Embedding ICC profiles in GIF files
The GIF89a image file format supports Application Extension blocks, which are used for "application spe-
cific” information.  These blocks may be used for tagging images with ICC profiles.
The Application Identifier for an embedded profile shall be the following 8 bytes: "ICCRGBG1". The
Authentication Code shall be "012".  The entire profile shall be embedded as application data, using the
conventional technique of breaking the data into chunks of at most 255 bytes of data.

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