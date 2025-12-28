# 6.4.1 General

This document allows for a connection space defined by multiplex channel identification for 
AToM0/MToA0/MToB0/MToS0 tags using a multiplex connection space (MCS) signature field in the 
profile header. If this field is zero, then multiplex connection is not defined. 
MCS connection is performed by passing values for multiplex channels between profiles that have 
identical multiplex channel type values (defined in the multiplexTypeArrayTag of both profiles). The MCS 
subset requirements shall be met before profiles can be linked (see 7.2.13). Once these requirements are 
met the channels with a multiplex channel type in the source profile that are not in the destination profile 
are ignored, and channels with multiplex channel types in the destination profile that are not in the source 
profile are processed with the multiplex channel value defined for the channel in the  
 
multiplexDefaultValuesTag or zero if this tag is not present. Figures 3 and 4 show examples of MCS profile 
connection. 
 
Figure 3 — Workflow connecting a MultiplexIdentification (MID)/input profile, a 
MultiplexVisualization (MVIS) profile and an output profile

Figure 4 — Workflow connecting a MultiplexIdentification (MID)/input profile with a 
MultiplexLink (MLNK) profile 
Examples of MCS workflows and connection scenarios can be found in Annex I.