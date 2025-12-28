# 9.2.85 HdrToSdr0Tag

Tag signature: ‘H2S0’ (48325330h) 
Permitted tag type: multiProcessElementsType. 
This tag defines a transform that converts extended (HDR) PCS encoding to non‐extended (SDR) PCS 
encoding (which may involve tone mapping). For most profile classes it defines a transform associated 
with 
the 
perceptual 
rendering 
intent. 
The 
processing 
mechanisms 
are 
described 
in 
multiProcessElementsType (see 10.2.16). 
This tag represents an optional extension to the associated colorimetric rendering intent transform 
AToBxTag (see 8.14.2) or MToBxTag (see 8.14.7) in a profile for conversion from HDR to SDR when 
needed.  The use of this tag shall be indicated when bit 3 is set in the profile flags field (bytes 44 to 47) of 
the profile header (see 7.2.13) and the same bit is NOT set in the immediately succeeding profile. 
When this tag is used it shall be applied immediately after the associated A2BxTag or M2BxTag is applied 
and before PCS processing is performed going into any transform application of the succeeding connected 
profile.