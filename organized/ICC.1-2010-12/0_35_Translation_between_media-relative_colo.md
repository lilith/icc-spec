# 0.35  Translation between media-relative colo

The PCS colour space encodings shall be based on media-relative colorimetry in which tristimulus values are 
relative to the values in the mediaWhitePointTag. For the perceptual rendering intent the medium for 
calculation of the media-relative colorimetry shall be the reference medium defined in 6.3.3. 
6.3.2.2 
Translation between media-relative colorimetric data and ICC-absolute colorimetric data  
The translation from ICC-absolute colorimetric data to media-relative colorimetry data is given by 
Equations (1) to (3). 
i
r
a
mw
X
X
X
X
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(1) 
i
r
a
mw
Y
Y
Y
Y
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(2) 
i
r
a
mw
Z
Z
Z
Z
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(3) 
where 
Xr, Yr, Zr 
are the media-relative colorimetric data (i.e. PCSXYZ); 
Xa, Ya, Za 
are the ICC-absolute colorimetric data (i.e. nCIEXYZ); 
Xmw, Ymw, Zmw 
are the nCIEXYZ values of the media white point as specified in the 
mediaWhitePointTag; 
Xi, Yi, Zi 
are the PCSXYZ values of the PCS white point defined in 6.3.4.3. 
The translation from media-relative colorimetry data to ICC-absolute colorimetric data is given by 
Equations (4) to (6): 
mw
a
r
i
X
X
X
X
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(4) 
mw
a
r
i
Y
Y
Y
Y
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(5) 
mw
a
r
i
Z
Z
Z
Z
⎡
⎤
= ⎢
⎥
⎣
⎦
 
(6) 
where 
X, Y, Z 
are the CIE tristimulus values; 
Xn, Yn, Zn 
are the CIE values of the illuminant white point. 
6.3.2.3 
Computation of PCSLAB 
When values are encoded as PCSLAB, these shall be computed from the PCSXYZ tristimulus values as 
specified in Annex A, noting that: 
n
X
X
 is replaced by 
r
i
X
X  (or 
a
mw
X
X
) 
(7)