# 7.2.5 Profile/device class field (bytes 12 to15)

This field shall contain one of the profile class signatures shown in Table 18. 
There are three basic classes of device profiles, which are Input, Display and Output. In addition to the three 
basic device profile classes, four additional colour processing profiles are defined. These profiles provide a 
standard implementation for use by the CMM in general colour processing, or for the convenience of CMMs 
which may use these types to store calculated transforms. These four additional profile classes are DeviceLink, 
ColorSpace, Abstract and NamedColor. 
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