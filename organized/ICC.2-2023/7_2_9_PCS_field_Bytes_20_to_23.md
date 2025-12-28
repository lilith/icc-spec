# 7.2.9 PCS field (Bytes 20 to 23)

For all profile classes (see Table 14), other than a DeviceLink or MultiplexLink profile, the PCS encoding 
shall be one of the signatures as defined in Table 16. When the profile/device class is a DeviceLink profile 
or MultiplexLink, the value of the PCS shall be the appropriate data colour space from Table 15. The field 
represents the colour space on the B‐side of the transform.

When the profile/device class is an Abstract profile and the value of the PCS field is zero, the data field is 
non‐zero, and the spectral PCS signature is non‐zero then the abstract transform shall be defined by the 
DToB0 tag with the D side of the transform defined by the colorimetric colour space defined by the data 
field (see 7.2.8) and the B side of the transform defined by the spectral PCS signature and spectral range 
fields.  Thus, the transform in the DToB0 tag shall define a conversion from the source colorimetric PCS 
to the destination spectral PCS. 
The PCS for AToBx/BToAx tags shall always be defined by the PCS field. 
To define the use of a colorimetric‐based PCS one of the non‐spectral colour space signatures in Table 16 
shall be used to encode the colour space implied by the PCS field of the profile header. These colour space 
signatures define both the colour space type and the number of channels associated with the colour space. 
Table 16 — Non‐spectral PCS colour space signatures 
Colour space type 
Signature 
Hexadecimal 
encoding 
nCIEXYZ or PCSXYZa 
‘XYZ ’ 
58595A20h 
CIELAB or PCSLABb 
‘Lab ’ 
4C616220h 
None (spectral PCS defined by spectral PCS 
header field) 

00000000h 
a The signature 'XYZ ' refers to nCIEXYZ or PCSXYZ, depending upon the context. 
b The signature 'Lab' refers to CIELAB or PCSLAB, depending upon the context. 
Channel encoding order shall be associated with the order that channel names are identified in the 
signature.