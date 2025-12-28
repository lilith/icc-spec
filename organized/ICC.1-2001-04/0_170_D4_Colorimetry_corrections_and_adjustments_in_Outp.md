# 0.170 D.4 Colorimetry corrections and adjustments in Output Profiles

File Format for Color Profiles
© 2001 ICC
– 81 –
Spec ICC.1:2001-04
ments in the viewing environment can be avoided, and simple contact instruments and/or controlled labo-
ratory conditions can be used instead. (Corrections should be applied to the data for any appreciable flare
in the actual measurement environment and instruments.) 
D.4  Colorimetry corrections and adjustments in Output Profiles
The implications of this interpretation should be emphasized: the creator of a profile is obliged to correct
and adjust the PCS data for various effects. Since the PCS is interpreted with an output orientation, we will
first examine the nature of these corrections and adjustments for output profiles. Then, in the next section,
we will discuss the consequences for input profiles.
Let us look at a number of possible output paths:
D.5  Output to reflection print media
Included here are computer-driven printers, off-press proofing systems, offset presses, gravure printing,
photographic prints, etc. These are generally intended for “normal” viewing environments; but corrections
may be needed—e.g., for chromatic adaptation, if the illuminant’s chromaticity is other than that of D50. 
In the simplest scenario, the user desires to reproduce colors colorimetrically (aside from adaptive correc-
tions) so as to attain an appearance match. A distinction can be made between “ICC-absolute” and
“media-relative” colorimetry in this context. ICC-absolute colorimetry coincides with the CIE system: color
stimuli are referenced to a perfectly reflecting diffuser. All reflection print media have a reflectance less
than 1.0 and cannot reproduce densities less than their particular Dmin. In a cross-rendering task, the
choice of ICC-absolute colorimetry leads to a close appearance match over most of the tonal range, but, if
the Dmin of the input medium is different from that of the output medium, the areas of the image that are
left blank will be different. This circumstance has led to the use of media-relative colorimetry, in which the
color stimuli are referenced to the paper (or other substrate). This choice leads to a cross-rendering style in
which the output image may be lighter or darker overall than the input image, but the blank areas will coin-
cide. Both capabilities must be supported, since there are users in both camps. However, the default cho-
sen for ICC is media-relative colorimetry.
This can be made more precise: the default “colorimetric” transform will effectively apply a scaling opera-
tion in the CIE 1931 XYZ color space:
Xa = (Xmw / Xi) Xr
(D.1)
Ya = (Ymw / Yi) Yr
(D.2)
Za = (Zmw / Zi) Zr
(D.3)
where (XYZ)r are the coordinates of a color in the PCS, (XYZ)a are the coordinates of the corresponding
color to be produced on the output medium, (XYZ)i are the coordinates of the lightest neutral represented
in the PCS (namely, one with the chromaticity of D50 and a luminance of 1.0), and (XYZ)mw are the coor-
dinates of the output paper (or other substrate) adapted to the PCS illuminant (D50). Thus, the lightest
neutral in the PCS will be rendered as blank paper—regardless of the reflectance or color cast of the
paper—; other neutrals and colors will be rescaled proportionately and will be rendered darker than the
paper. Output on different reflection print media will then agree with the PCS and with each other in media-
relative colorimetry and, therefore, in relative appearance.
3)  R.W.G. Hunt, The Reproduction of Colour, Fourth Edition, Fountain Press, 1987, pp. 52–53.