# 7.2.4 Profile version field (bytes 8 to 11)

The profile version with which the profile is compliant shall be encoded as binary-coded decimal in the profile 
version field. The first byte (byte 8) shall identify the major version and byte 9 shall identify the minor version 
and bug fix version in each 4-bit half of the byte. Bytes 10 and 11 are reserved and shall be set to zero. The 
major and minor versions are set by the International Color Consortium. The profile version number consistent 
with this ICC specification is “4.4.0.0” (encoded as 04400000h). 
NOTE 
A major version number change occurs only when changes made to the specification require that both CMMs 
and profile generating software be upgraded in order to correctly use or produce profiles conforming to the revised 
specification. A minor version number change will occur when profiles conforming to the revised specification can be 
processed by existing CMMs. For example, adding a required tag would require a major revision to the specification, whereas 
adding an optional tag would only require a minor revision.