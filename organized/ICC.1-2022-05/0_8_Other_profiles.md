# 0.8 Other profiles

Four profile types, in addition to the device profile types described above, are defined in this document. 
DeviceLink profiles provide a dedicated transformation from one device encoding to another, which can be

xiii 
useful in situations where such a transformation is used frequently or has required optimisation to achieve 
specific objectives. (Figure 5 shows the various algorithmic models which can be used to construct a DeviceLink 
profile.) 
 
a) Using a TRC model 
 
b) Using a matrix and TRC model 
 
 
c) Using a colour lookup table (CLUT), and a TRC model 
 
d) Using a CLUT, a matrix, and a TRC model

xiv  
e) Using a multiProcessElementsType tag 
Figure 5 — Examples of converting a colour from device to device using a DeviceLink profile 
ColorSpace profiles provide transformations between standard colour encodings and the PCS, providing a 
means for supporting existing and future colour encodings with backward compatibility. Abstract profiles are 
defined from PCS to PCS and enable colour transformations to be defined that provide some specific colour 
effects. NamedColor profiles provide a mechanism for specifying the relationship between device values and 
the PCS for specific colours, rather than for general images.