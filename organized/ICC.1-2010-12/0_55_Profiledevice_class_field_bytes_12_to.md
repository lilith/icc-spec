# 0.55  Profile/device class field (bytes 12 to

7.2.2 Profile size field (bytes 0 to 3) 
The value in the profile size field shall be the exact size obtained by combining the profile header, the tag 
table, and the tagged element data, including the pad bytes for the last tag. It shall be encoded as a 
ulnt32Number. 
7.2.3 Preferred CMM type field (bytes 4 to 7) 
This field may be used to identify the preferred CMM to be used. If used, it shall match a CMM type signature 
registered in the ICC registry (see Clause 5). If no preferred CMM is identified, this field shall be set to zero 
(00000000h). 
7.2.4 Profile version field (bytes 8 to 11) 
The profile version with which the profile is compliant shall be encoded as binary-coded decimal in the profile 
version field. The first byte (byte 8) shall identify the major version and byte 9 shall identify the minor version 
and bug fix version in each 4-bit half of the byte. Bytes 10 and 11 are reserved and shall be set to zero. The 
major and minor versions are set by the International Color Consortium. The profile version number consistent 
with this 
 is “4.3.0.0” (encoded as 04300000h). 
ICC specification
NOTE 
A major version number change occurs only when changes made to the specification require that both CMMs 
and profile generating software be upgraded in order to correctly use or produce profiles conforming to the revised 
specification. A minor version number change will occur when profiles conforming to the revised specification can be 
processed by existing CMMs. For example, adding a required tag would require a major revision to the specification, 
whereas adding an optional tag would only require a minor revision. 
7.2.5 Profile/device class field (bytes 12 to15) 
This field shall contain one of the profile class signatures shown in Table 18. 
There are three basic classes of device profiles, which are Input, Display and Output. In addition to the three 
basic device profile classes, four additional colour processing profiles are defined. These profiles provide a 
standard implementation for use by the CMM in general colour processing, or for the convenience of CMMs 
which may use these types to store calculated transforms. These four additional profile classes are 
DeviceLink, ColorSpace, Abstract and NamedColor. 
Table 18 — Profile classes 
Profile class 
Signature 
Hex encoding 
Input device profile 
‘scnr’ 
73636E72h 
Display device profile 
‘mntr’ 
6D6E7472h 
Output device profile 
‘prtr’ 
70727472h 
DeviceLink profile 
‘link’ 
6C696E6Bh 
ColorSpace profile 
‘spac’ 
73706163h 
Abstract profile 
‘abst’ 
61627374h 
NamedColor profile 
‘nmcl’ 
6E6D636Ch 
 
7.2.6 Data colour space field (bytes 16 to 20) 
This field shall contain the signature of the data colour space expected on the A side (device side) of the 
profile transforms. The names and signatures of the permitted data colour spaces are shown in Table 19. 
Signatures are left justified.