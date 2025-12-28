# 6.3.2.1 General

The measurement parameters for the PCS, and all other colour spaces defined in this ICC specification, shall 
be based on ISO 13655. The colorimetry shall be assumed not to contain any flare or other defect caused by 
inadequacies in the optical system of the instrument and illumination used to make the measurements, but shall 
be assumed to include the surface reflection component normally associated with the prescribed measurement 
geometry. 
The PCS colour space encodings shall be based on media-relative colorimetry in which tristimulus values are 
relative to the values in the mediaWhitePointTag. For the perceptual rendering intent the medium for calculation 
of the media-relative colorimetry shall be the reference medium defined in 6.3.3. 
6.3.2.2 
Translation between media-relative colorimetric data and ICC-absolute colorimetric data  
The translation from ICC-absolute colorimetric data to media-relative colorimetry data is given by Equations (1) 
to (3). 
i
r
a
mw
X
X
X
X






 
(1)

i
r
a
mw
Y
Y
Y
Y






 
(2) 
i
r
a
mw
Z
Z
Z
Z






 
(3) 
where 
Xr, Yr, Zr 
are the media-relative colorimetric data (i.e. PCSXYZ); 
Xa, Ya, Za 
are the ICC-absolute colorimetric data (i.e. nCIEXYZ); 
Xmw, Ymw, Zmw 
are the nCIEXYZ values of the media white point as specified in the mediaWhitePointTag; 
Xi, Yi, Zi 
are the PCSXYZ values of the PCS white point defined in 6.3.4.3. 
The translation from media-relative colorimetry data to ICC-absolute colorimetric data is given by Equations (4) 
to (6): 
mw
a
r
i
X
X
X
X






 
(4) 
mw
a
r
i
Y
Y
Y
Y






 
(5) 
mw
a
r
i
Z
Z
Z
Z






 
(6)