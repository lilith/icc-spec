# 0.23  Profile connection space, rendering intents and device encoding

4.14 XYZNumber 
An XYZNumber is a set of three fixed signed 4-byte (32-bit) quantities used to encode CIEXYZ, nCIEXYZ, and 
PCSXYZ tristimulus values where byte usage is assigned as specified in Table 8. Although the CIE specifies 
that for reflecting and transmitting media Y should be normalized such that it has the value 100,0 for the 
perfect diffusing reflector or transmitter, in this 
, for reasons of coding efficiency, Y is 
specified such that it has the value 1,0 for the perfect diffusing reflector or transmitter for nCIEXYZ. 
ICC specification
NOTE 1 
Signed numbers are employed for this type to accommodate negative values arising during calculations. 
Table 8 — XYZNumber 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

CIEXYZ X, nCIEXYZ X, or PCSXYZ X 
s15Fixed16Number 
4 to 7 

CIEXYZ Y, nCIEXYZ Y, or PCSXYZ Y 
s15Fixed16Number 
8 to 11 

CIEXYZ Z, nCIEXYZ Z, or PCSXYZ Z 
s15Fixed16Number 
 
4.15 Seven-bit ASCII 
Alpha-numeric values, and other input and output codes, shall conform to the American Standard Code for 
Information Interchange (ASCII) specified in ISO/IEC 646. 

Conformance 
Any colour management system, application, utility or device driver that claims conformance with this ICC 
profile-generating software and/or hardware that claims conformance with this ICC specification shall have 
the ability to create profiles as they are defined in this ICC specification. ICC conforming software shall use 
the ICC profiles in an appropriate manner. 
specification shall have the ability to read the profiles as they are defined in this ICC specification. Any  
This 
 requires that signatures for CMM type, device manufacturer, device model, profile tags 
and profile tag types shall be registered to ensure that all profile data is uniquely defined. The registration 
authority for these data is the ICC Technical Secretary. 
ICC specification
NOTE 
See the ICC Web Site (www.color.org) for contact information. 

Profile connection space, rendering intents, and device encoding 
6.1 General considerations 
The PCS is the reference colour space in which colours are encoded in order to provide an interface for 
connecting source and destination transforms. The PCS values constitute an encoding of a CIE colorimetric 
specification. 
Four rendering intents are specified in this ICC specification: 
a) 
ICC-absolute colorimetric; 
b) 
media-relative colorimetric; 
c) 
perceptual; 
d) 
saturation.