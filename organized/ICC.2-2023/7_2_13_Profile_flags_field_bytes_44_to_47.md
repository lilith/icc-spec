# 7.2.13 Profile flags field (bytes 44 to 47)

The profile flags field shall contain flags to indicate various hints for the CMM such as distributed 
processing and caching options. The least‐significant 16 bits are reserved for the ICC. Flags in bit positions 
0, 1, 2 and 4 shall be used as indicated in Table 18.

Table 18 — Profile flags 
Bit 
position 
Field 
length 
(bits) 
Field contents 

Embedded profile (0 if not embedded, 1 if embedded in file) 

Profile cannot be used independently of the embedded colour 
data (set to 1 if true, 0 if false) 

MCS channels in this profile shall be a subset of the MCS 
channels in the profile it is connected to (set to 1 if true, 0 if 
false) 

Indicates that the colorimetric PCS uses an extended (HDR) 
encoding range (with media relative Y values larger than 1.0) 
Bit 2 shall define MCS subset requirements for connecting profiles. When bit 2 is set the CMM shall be 
instructed to fail the linking of the profile containing this bit (containing profile) to another profile 
(second profile) using an MCS based connection if the second profile does not contain all the channels in 
its MCS (defined in second profile’s multiplexTypeArrayTag, see 9.2.85) that the containing profile has in 
its MCS (defined in the containing profile’s multiplexTypeArrayTag, see 9.2.85). 
Bit 3 shall define that the PCS uses an extended (HDR) encoding range.  When connecting profiles using 
a colorimetric PCS, the CMM shall use this bit field from the source and destination profiles to determine 
whether the connection represents an extended range to non‐extended range connection.  This shall be 
indicated when bit 3 is set in the source profile header and bit 3 is not set in destination profile header.  
When extended range to non‐extended range connection is indicated and the CMM is configured to 
perform extended range to non‐extended range PCS conversion then the transform from the rendering 
intent appropriate HdrToSdrXTag of the source profile (if it exists) shall be applied immediately after the 
colorimetric transform of the source profile before additional PCS processing is performed.