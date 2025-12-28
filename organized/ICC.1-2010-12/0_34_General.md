# 0.34  General 

The DToB3 and BToD3 tags contain separate transforms for the ICC-absolute colorimetric intent. This allows 
for an absolute expression of colorimetric data, limited only by the range of float32Number values. The 
mediaWhitePointTag is not used in processing DToB3 and BToD3 tags. 
When DToB3 and BToD3 tags are not present (or not used), profiles do not contain a separate transform for 
the ICC-absolute colorimetric intent. When this intent is needed, it shall be generated, as described in 6.3.2, 
using the mediaWhitePointTag, which specifies the CIE 1931 XYZ tristimulus values of the white point of the 
actual medium, as represented in the PCS. In this way, ICC-absolute colorimetric rendering may be obtained 
by using the media-relative colorimetric intent transformations (AToB1, BToA1) for the source and destination 
profiles and scaling the PCS values by the ratio of the destination profile mediaWhitePointTag to the source 
profile mediaWhitePointTag (see Annex D for more information). As specified in 9.2.34, for monitor profiles the 
mediaWhitePointTag shall be set to the PCS white point (defined in 6.3.4.3). Likewise, if the viewer is 
assumed to completely adapt to the white point of the medium for any other media (i.e. the media white looks 
like a perfect reflecting diffuser) the mediaWhitePointTag should be set to the PCS white point. 
NOTE 1 
Transforms for the ICC-absolute colorimetric intent represent measurements of the captured original relative 
to a hypothetical perfectly reflecting or transmitting diffuser (for Input profiles), or colour reproductions produced by the 
output device relative to a hypothetical perfectly reflecting or transmitting diffuser (for Output profiles), unless otherwise 
indicated in the in the colorimetricIntentImageStateTag. 
NOTE 2 
This definition of ICC-absolute colorimetry is sometimes called “relative colorimetry” in CIE terminology, since 
the data has been normalized relative to the perfect diffuser viewed under the same illumination source as the sample. 
6.2.4 Perceptual intent 
In perceptual transforms the PCS values represent hypothetical measurements of a colour reproduction on 
the reference reflective medium. By extension, for the perceptual intent, the PCS represents the appearance 
of that reproduction as viewed in the reference viewing environment by a human observer adapted to that 
environment. The exact colour rendering of the perceptual intent is vendor specific. 
NOTE 1 
The reference medium and viewing environment are defined in 6.3.3. 
NOTE 2 
The perceptual intent is useful when it is not required to exactly maintain image colorimetry (such as with 
natural images), with input and output media that are substantially different. 
NOTE 3 
When using the perceptual intent, the colour rendering to the reference medium serves to ensure that Input 
and Output profiles from different manufacturers will work reasonably well together, although the results from different 
combinations of profiles will likely be different due to the proprietary nature of the colour rendering contained in this intent. 
6.2.5 Saturation intent 
The exact colour rendering of the saturation intent is vendor specific and involves compromises such as 
trading off preservation of hue in order to preserve the vividness of pure colours. 
6.3 Profile connection space 
6.3.1 Chromatic adaptation 
The PCS adopted white chromaticity shall be the chromaticity of the D50 illuminant defined in ISO 3664. 
6.3.2 Colorimetric specification 
6.3.2.1 
General 
The measurement parameters for the PCS, and all other colour spaces defined in this 
, shall 
be based on ISO 13655. The colorimetry shall be assumed not to contain any flare or other defect caused by 
inadequacies in the optical system of the instrument and illumination used to make the measurements, but 
shall be assumed to include the surface reflection component normally associated with the prescribed 
measurement geometry. 
ICC specification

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