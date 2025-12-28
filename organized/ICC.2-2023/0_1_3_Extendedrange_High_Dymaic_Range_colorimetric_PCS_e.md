# 0.1.3 Extended‐range High Dymaic Range colorimetric PCS encoding

Relative colormetric interoperability is better enabled for High Dynamic Range (HDR)workflows when 
the media white point refers to a graphics white rather than the device peak white point.  In such cases, 
colorimetic PCS values used by the profile transforms above the media white point represent extended 
HDR luminance levels and therefore the profile is considered to be using an extended‐range (HDR) PCS. 
When a profile that connects into a colorimetric PCS uses an extended encoding range (for High Dynamic 
Range HDR image content) and this profile is connected to another colorimetric PCS profile transform 
without using an extended‐range (thus having a Standard Dynamic Range or SDR) then the extended 
range colorimetry is likely to be clipped resulting in unexpected and/or undesirable results.

xv 
A flag in the profile header provides a mechanism for easily detecting when an extended‐range 
colorimetric PCS is being connected to a non‐extended‐range PCS and injecting an HDR to SDR transform 
encoded in a rendering intent specific tag from the source profile immediately after the source transform 
to perform a PCS range conversion.  No range conversion transform is applied if the profiles have the 
same PCS range type.  This allows for HDR profiles to connect without additional PCS conversion as well 
as providing a suitable PCS conversion when mixed dynamic range profiles are connected.  As the PCS 
range conversions are encoded in profile tags, the CMM is not responsible for defining the HDR to SDR 
transform – the CMM merely selects it and applies it.   
Use of alternate HDR to SDR conversions can be complished using an abstract profile containing a 
passthrough (identity) colorimetric transform, an HDR to SDR tag transform, and the use of extended‐
range PCS is flagged in the abstract profile header.  The abstract profile’s HDR to SDR transform will be 
applied when it is placed between an extended‐range PCS source profile and a non‐extended range PCS 
profile – thus allowing overrides of HDR to SDR transforms to be performed.