# 0.171 D.5 Output to reflection print media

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

File Format for Color Profiles
© 2001 ICC
– 82 –
Spec ICC.1:2001-04
In other cases, the preference may be for ICC-absolute colorimetry. This means that, within the limitations
of the output medium, the CIE colorimetry of the output image should agree with values represented in the
PCS. I.e., Xa = X, Ya = Y, and Za = Z. One way of achieving this result is to apply a separate transforma-
tion to the PCS values, outside of the device profile (e.g., in application or system software):
X’ = (Xi / Xmw) X
(D.4)
Y’ = (Yi / Ymw) Y
(D.5)
Z’ = (Zi / Zmw) Z
(D.6)
The relative values, X’ Y’ Z’, can then be processed through the default colorimetric transform (i.e., they
are effectively substituted for (XYZ)r in Equations 1–3) to achieve the desired result. 
This capability depends on the availability to the color-management software of the colorimetry of the
paper. The mediaWhitePointTag in the profile can be used for this purpose and should represent the
adapted, ICC-absolute colorimetry of the lightest neutral that the device and/or medium can render (usu-
ally the blank substrate).
In either case, it may happen that the dynamic range and/or color gamut of the output medium is not suffi-
cient to encompass all the colors encoded in the PCS. Some form of clipping will then occur—in the high-
lights, in the shadows, or in the most saturated colors. While an appearance match may be achieved over
much of a color space, there will be a loss of detail in some regions. If this is objectionable, the operator
should have an option for selecting a more explicit form of gamut compression to be applied to the colors
as part of the output profile. ICC supports two styles of controlled gamut compression—“perceptual” and
“saturation”—in addition to the “colorimetric” option, which clips abruptly at the gamut boundary. (An impor-
tant case requiring explicit gamut compression is that of input from a transparency, where the dynamic
range, even of the corrected colors, may exceed that of any reflection print medium.) Note that an explicit
compression maps colors from the dynamic range and gamut of the reference medium to the range and
gamut of the actual medium, so that only (XYZ)D50—i.e., the lightest PCS neutral—will be rendered as
blank paper, just as in the media-relative-colorimetric case. This time, however, the entire tone scale may
be readjusted, to keep the shadows from blocking up and to maintain proper midtones, and some in-gamut
colors may be adjusted to make room for out-of-gamut colors.
D.6  Output to transparency media
This category might include overhead transparencies and large-format color-reversal media, as well as
slide-production systems. Transparency materials are normally intended to be viewed by projection (using
a tungsten lamp) in a dim or darkened room; in some cases, however, they are placed on a back-lit viewer
for display, and in others they are used as a graphic-arts input medium, in which case they are examined
on a light box or light table with the aid of a loupe. Accordingly, there are several possible viewing condi-
tions for transparencies, requiring somewhat different corrections. 
Typical color-reversal films have a much larger dynamic range than reflection media and higher midscale
contrast. Their tone-reproduction characteristics have evolved empirically, but it may be plausible to
explain them as partially compensating for dark-surround adaptation and the flare conditions typical in a
projection room. The state of brightness adaptation in a projection room is also different from that in a
reflection environment. To the extent that these explanations are valid, the colorimetry should be corrected
for these effects. Furthermore, in some of these environments the visual system is partially adapted to a
tungsten source, and chromatic corrections should be applied for the difference between tungsten and
D50.
A “colorimetric” rendering, in this case, will actually produce an appearance match to the colors in the PCS,
rather than a colorimetric match—i.e., the colors measured on the resulting transparency will differ from