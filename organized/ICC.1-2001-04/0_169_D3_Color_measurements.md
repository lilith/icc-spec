# 0.169 D.3 Color measurements

File Format for Color Profiles
© 2001 ICC
– 80 –
Spec ICC.1:2001-04
responsibility of the output device profiles to clip or compress these colors into the gamut of the actual out-
put media. And, of course, “desired” also implies the expression of artistic intent.
The term color appearance is used to imply that adaptive effects are taken into account. Associated with
the reference reproduction medium is a “reference viewing environment”. More precisely, therefore, the
PCS represents the “desired color appearances” in terms of the CIE colorimetry of the colors to be ren-
dered on the reference medium and viewed in the reference environment. Output profiles for media that
are viewed in different environments are responsible for modifying the colorimetry to account for the differ-
ences in the observer’s state of adaptation (and any substantial differences in flare light present in these
environments), so that color appearance is preserved. Similarly, input profiles are responsible for modify-
ing the colorimetry of the input media to account for adaptation and flare; they also have the responsibility
to account for the artistic intent implicit in the word “desired”.
We define the reference reproduction medium as an idealized print, to be viewed in reflection, on a “paper”
that is a perfect, non-selective diffuser (i.e., Dmin = 0), with colorants having a large dynamic range and
color gamut. We define the reference viewing environment to be the standard viewing booth (ANSI
PH-2.30); in particular, it is characterized by a “normal” surround—i.e., where the illumination of the image
is similar to the illumination of the rest of the environment—, and the adapting illuminant is specified to
have the chromaticity of D50 (a particular daylight illuminant). 
D.3  Color measurements
The PCS, so interpreted, represents colors for a hypothetical reference medium; device profiles must
relate these colors to those that can be measured on real media. For consistency of results, these mea-
surements must be made in accordance with the principles of CIE colorimetry.
For one particular class of media (namely, those intended for the graphic-arts), the colorimetry should con-
form to graphic-arts standards for color measurement. 1) Here, the illuminant is specified to be D50, so that
no corrections need to be applied for chromatic adaptation. The colorimetry standard is based on a theo-
retical D50 illuminant, as defined by the CIE in the form of a tabulated spectral distribution. However, the
fluorescent D50 simulators found in typical professional viewing booths have rather different spectral distri-
butions, and the color stimuli produced can be noticeably different.2) Often, better results can be obtained
by basing the colorimetry on the actual, rather than the theoretical, illumination source; unfortunately, there
is no standardized, practically realizable source.
For other, non-graphic-arts media, the illuminant may be different from D50. In general, for best results, the
actual illumination spectrum should be used in the color measurements. And if the chromaticity of the illu-
minant is different from that of D50, corrections for chromatic adaptation will be needed and will be incor-
porated into the device-profile transforms. This aspect of the PCS interpretation provides flexibility to the
color-management system. For example, it will be possible to transform data from a medium intended for
tungsten illumination to a medium intended for cool-white-fluorescent: the input profile handles the adapta-
tion from tungsten to D50, and the output profile handles the adaptation from D50 to cool-white.
Since substantial flare (perhaps 2–3%) may be present in an actual viewing environment, 3) the colorimetry
is defined in an ideal, flareless measurement environment; in this way, difficult telescopic color measure-
1)  IT8.7/3, “Graphic technology—Input data for characterization of 4-color process printing”, draft standard of Sub-
committee 4 (Color) of ANSI Committee IT8 (Digital Data Exchange Standards), 14 December 1992, Paragraph
4.2.
2)  D. Walker, “The Effects of Illuminant Spectra on Desktop Color Reproduction”, in Device-Independent Color Im-
aging, R. Motta and H. Berberian, ed., Proc. SPIE, 1909, 1993, pp. 236–246.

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