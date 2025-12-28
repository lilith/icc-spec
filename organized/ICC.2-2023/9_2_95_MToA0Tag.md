# 9.2.95 MToA0Tag

Tag signature: ‘M2A0’ (4d324130h). 
Permitted tag type: multiProcessElementsType. 
This tag provides a transformation using a multiProcessElementsType (see 10.2.16) tag that converts 
from multiplex channel values to device channel values. 
The number of data channels provided to the transform shall match the number of channels associated 
with the MCS field in the Profile header. MCS connection shall result in multiplex channel values for 
channels with matching multiplex type identifications (see 9.2.85). Channels that have no multiplex type 
identification match with the source MCS shall be processed so the output has the same value as the input 
from the associated channel in the multiplexDefaultValuesTag (see 9.2.84) or a value of zero multiplex 
channel value if this tag is not present. 
The number of data channels resulting from the transform shall match the number of channels defined 
by the deviceColor field in the Profile header.