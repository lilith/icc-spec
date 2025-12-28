# 0.4.2 Multiplex connection space encoding

This document defines an additional profile connection mechanism that allows multiplex connection 
space (MCS) channels to be connected. MCS connection provides a means of defining flexible connection 
between “device like” channels of profiles that are identified by name. Order and existence of channels is 
flexible with the ability for a profile to specify subset requirements on the MCS channels in the connected 
profile and default values specified for missing channels. The input profile class has been extended to 
have an optional tag that connects to an MCS. Additionally, MultiplexLink and MultiplexVisualization 
profile classes have been defined for MCS processing.

xvii 
0.5 Bidirectional reflection distribution function (BRDF) and directional emission profiles