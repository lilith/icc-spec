# 9.2.97 MToB1Tag

Tag signature: ‘M2B1’ (4d324231h). 
Permitted tag type: multiProcessElementsType. 
This tag provides a transformation using a multiProcessElementsType (see 10.2.16) tag that converts 
from multiplex channel values to colorimetric PCS values for the media‐relative rendering intent. 
The number of data channels provided to the transform shall match the number of channels associated 
with the MCS field in the Profile header. MCS connection shall result in multiplex channel values for 
channels with matching multiplex type identifications (see 9.2.85). Channels that have no multiplex type 
identification match with the source MCS shall be processed with the value as input from the associated 
channel in the multiplexDefaultValuesTag (see 9.2.84) or a zero multiplex channel value if this tag is not 
present. 
The number of data channels resulting from the transform shall match the number of channels defined 
by the PCS field in the Profile header.

If this tag is not present then relative colorimetric processing shall be performed by using the absolute 
MToB3Tag and then adjusting the PCS values by the media white point.