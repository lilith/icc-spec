# 12.2.4.1 General

Structure Type Identifier: 'meas' (6d656173h). 
The measurementInfoStructure is used by the measurementInfoTag (see 9.2.86) and the 
measurementInputInfoTag (see 9.2.87) which define aspects of the measurement data in the PCS and 
input side of abstract profiles, respectively. Publically defined element sub‐tag members of a 
measurementInfoStructure are shown in Table 133. Descriptions for each sub‐tag member can be found 
in 12.2.4.2. 
Table 133 — measurementInfoStructure element tags 
Id 
Signature 
Description 
Sub‐tag type 
Use 
measBackingMbr 
‘mbak’ 
(6d62616bh) 
Measurement backing 
(see 12.2.4.2.1) 
uInt32Number 
May be 
present 
measFlareMbr 
‘mflr’ 
(6d666c72h) 
Measurement flare (see 
12.2.4.2.2) 
float32Number 
May be 
present 
measGeometryMbr 
‘mgeo’ 
(6d67656fh) 
Measurement geometry 
(see 12.2.4.2.3) 
uInt32Number 
May be 
present 
measIlluminantMbr 
‘mill’ 
(6d696c6ch) 
Measurement illuminant 
spectral power 
distribution (SPD) (see 
12.2.4.2.4) 
array of 
float16Number, 
array of 
float32Number 
May be 
present 
measIlluminantRangeMbr 
‘miwr’ 
(6d697772h) 
Spectral range of 
measurement illuminant 
spectral power 
distribution (SPD) 
functionally based 
spectral BRDF (see 
12.2.4.2.5) 
spectralRange 
May be 
present 
measModeMbr 
‘mmod’ 
(6d6d6f64h) 
Measurement mode (see 
12.2.4.2.6) 
uInt32Number 
May be 
present

12.2.4.2 measurementInfoStructure sub‐tag member elements 
12.2.4.2.1 measBackingMbr 
Tag signature: ‘mbak’ (6d62616bh). 
Permitted tag types: uInt32Number. 
The measurementInfoStructure measBackingMbr element defines the backing used for reflectance‐based 
measurements. If the element is not present the backing shall be assumed to be white. The encoding for 
the measurement backing is shown in Table 134. 
Table 134 — measBackingMbr encoding 
Geometry 
Hexadecimal encoding 
Undefined 
00000000h 
White backing 
00000001h 
Black backing 
00000002h 
Media (self) backing 
00000003h 
12.2.4.2.2 measFlareMbr 
Tag signature: ‘mflr’ (6d666c72h). 
Permitted tag types: float32Number. 
The measurementInfoStructure measFlareMbr element defines the level of flare involved to make a 
measurement. If the element is not present, the flare shall be assumed to be zero. The encoded value for 
the measFlareMbr variable shall range from 0,0 to 1,0. 
12.2.4.2.3 measGeometryMbr 
Tag signature: ‘mgeo’ (6d67656fh). 
Permitted tag types: uInt32Number. 
The measurementInfoStructure measGeometryMbr element defines the geometry used to make a 
measurement. If the element is not present the geometry shall be assumed to be 0°:45°. The encoding for 
the measurement geometry is shown in Table 135. 
Table 135 — measGeometryMbr encoding 
Geometry 
Hexadecimal encoding 
Unknown 
00000000h 
0°:45° or 45°:0° 
00000001h 
0°:d or d:0° 
00000002h 
12.2.4.2.4 measIlluminantMbr 
Tag signature: ‘mill’ (6d696c6ch). 
Permitted tag types: uInt32Number. 
The measurementInfoStructure measIlluminantMbr element defines the actual spectral power 
distribution (SPD) of the illuminant used to make measurements. It contains an array of values that 
defines the spectral output for each of the wavelengths defined by the measIlluminantRangeMbr  sub‐
tag. The measureIlluminantMbr element shall contain the same number of elements as are defined by the

steps value of the measIlluminantRangeMbr sub‐tag. If the element is not present the exact SPD of the 
measurement illuminant shall be assumed to be unknown. 
12.2.4.2.5 measIlluminantRangeMbr 
Tag signature: ‘miwr’ (6d697772h). 
Permitted tag types: spectralRange. 
The measurementInfoStructure measIlluminantRangeMbr element defines the starting wavelength, 
ending wavelength and number of steps for the actual spectral power distribution (SPD) of the illuminant 
(defined 
in 
a 
measIlluminantMbr 
sub‐tag 
element) 
used 
to 
make 
measurements. 
The 
measIlluminantRangeMbr tag shall be present when a measIlluminantMbr sub‐tag is present. The value 
of wavelength steps in the measIlluminantRangeMbr shall be the same as the number of elements in the 
measIlluminantMbr sub‐tag. 
12.2.4.2.6 measModeMbr 
Tag signature: ‘mmod’ (6d6d6f64h). 
Permitted tag types: uInt32Number. 
The measurementInfoStructure measModeMbr element defines the measurement mode used to make a 
measurement (as defined by ISO 13655‐2009). If the element is not present the measurement mode shall 
be assumed to be M1. The encoding for the measurement geometry is shown in Table 136. 
Table 136 — measModeMbr Encoding 
Measurement Mode 
Hexadecimal encoding 
Undefined 
00000000h 
M0 – Default (tungsten) 
00000001h 
M1 – D50 
00000002h 
M2 – UV‐Cut 
00000003h 
M3 – Polarizing filter 
00000004h 
12.2.5 namedColorStructure