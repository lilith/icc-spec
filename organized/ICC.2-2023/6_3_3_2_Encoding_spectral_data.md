# 6.3.3.2 Encoding spectral data

To define the use of a spectrally‐based PCS, one of the spectral colour space signatures in Table 10 shall 
be used to encode the colour space implied by the spectralPCS field of the profile header. These colour 
space signatures define both the colour space type and the number of channels associated with the colour 
space. Therefore, the number of signature channels associated with the spectralPCS colour space 
signature shall match the number of channels indicated by the steps field(s) of the corresponding 
spectralRange structures in the profile header. 
Table 10— Spectral colour space signatures 
Spectral colour space type 
Signature 
identifier 
Signature 
channels 
Combined 
hex encoding 
Signature 
representation 
None (PCS defined by PCS header field) 

00000000h 

Reflectance spectra with N channels 
’rs’ 
(7273h) 
1 … 65 

(0001h … 
FFFFh) 
72730001h … 
7273FFFFh 
“rs0001” … 
“rsFFFF” 
Transmission spectra with N channels 
’ts’ 
(7473h) 
1 … 65 

(0001h … 
FFFFh) 
74730001h … 
7473FFFFh 
“ts0001” … 
“tsFFFF” 
Table 10 (continued) 
Radiant (emission) spectra with N 
channels 
’es’ 
(6573h) 
1 … 65 

(0001h … 
FFFFh) 
65730001h … 
6573FFFFh 
“es0001” … 
“esFFFF” 
Bi‐spectral reflectance spectra with N 
total channels 
‘bs’ 
(6273h) 
1 to 65 

(0001h … 
FFFFh) 
62730001h … 
6273FFFFh 
“bs0001” … 
“bsFFFF”

Bi‐spectral reflectance using sparse 
matrix with N equivalent output channels 
’sm’ 
(736d) 
1 to 65 

(0001h … 
FFFFh) 
736D0001h … 
736DFFFFh 
“sm0001” … 
“smFFFF” 
NOTE 
Spectral colour space signatures use the same 32‐bit binary encoding mechanism as N colour device data 
signatures (see 6.2.1), with each having a six‐character signature representation. 
Spectra are normally represented according to their canonical basis, i.e. the spectrum is sampled 
uniformly along the wavelength axis. The wavelength range is represented by a start wavelength (S), end 
wavelength (E) and number of steps (n). The wavelength interval between steps (I) is then given by 
Formula (3). 
I = (E − S)/(n − 1) 
(3)