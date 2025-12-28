# 7.2.7 Profile/device class field (bytes 12 to15)

This field shall contain one of the profile class signatures shown in Table 14. 
There are three basic classes of device profiles: Input, Display and Output profiles. In addition to the three 
basic device profile classes, eight additional colour processing profiles are defined. These profiles provide 
a standard implementation for use by the CMM in general colour processing, or for the convenience of 
CMMs which may use these types to store calculated transforms. These eight additional profile classes 
are DeviceLink, ColorSpace, ColorEncodingSpace, Abstract, NamedColor, MultiplexIdentification, 
MultiplexLink and MultiplexVisualization. 
Table 14 — Profile classes 
Profile class 
Signature 
Hexadecimal 
encoding 
Input Device profile 
‘scnr’ 
73636E72h 
Display Device profile 
‘mntr’ 
6D6E7472h 
Output Device profile 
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
ColorEncodingSpace profile 
‘cenc‘ 
63656E63h 
MultiplexIdentification profile 
‘mid ’ 
6D696420h 
MultiplexLink profile 
‘mlnk’ 
6d6c6e6bh 
MultiplexVisualization profile 
‘mvis’ 
6d766973h