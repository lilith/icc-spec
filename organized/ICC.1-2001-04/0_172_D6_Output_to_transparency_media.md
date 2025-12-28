# 0.172 D.6 Output to transparency media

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

File Format for Color Profiles
© 2001 ICC
– 83 –
Spec ICC.1:2001-04
those encoded in the PCS, but will appear the same when the transparency is viewed in its intended envi-
ronment as the PCS colors would if rendered on the reference medium and viewed in reflection.
Note that the lightest neutral, (XYZ)D50,will be rendered at or near Dmin of the transparency in the default
(media-relative) colorimetric transform. An ICC-absolute colorimetric rendering can be generated in soft-
ware, as described above for reflection-print media.
Explicit gamut compression can be provided as an option; it normally would not be needed for images
input from photographic media, but it may be useful for input from computer graphics, since some of the
highly saturated colors available on a computer color monitor fall outside the gamut of transparency media.
D.7  Negative media
Here the target colors are those of a reflection print to be made from the negative. No adaptive corrections
are required, unless the print is intended to be viewed under an illuminant other than D50. Explicit gamut
compression is a useful option, and both media-relative and ICC-absolute colorimetric matches can be
provided as in the case of direct-print media.
D.8  Monitor display
The viewing conditions of a CRT monitor may require some corrections to the colorimetry, due to the
effects of surround and flare. Also, if the monitor’s white point is other than D50, chromatic adaptation must
be accounted for. When corrections for these effects are applied, the colors in the display should match
the appearance of those in the PCS and should provide accurate and useful feedback to the operator. 
In most cases, the rendering should be “colorimetric” (possibly including adaptive corrections), in order to
achieve this result. (As for reflection print media, this would be “ media-relative” by default, but “ICC-abso-
lute” colorimetry is also supported.) In other cases (video production, perhaps), it may be more important
to the user to create a pleasing image on the monitor (without having out-of-gamut colors block up, for
instance) than to preserve an appearance match to the PCS; for that purpose, explicit gamut compression
would be a useful option.
In many scenarios, the monitor display is not the end product, but rather a tool for an operator to use in
controlling the processing of images for other renderings. For this purpose, it will be possible to simulate on
the monitor the colors that would be obtained on various other output media. The PCS colors are first
transformed into the output-device coordinates, using any preferred style of gamut compression. Then
they are transformed back to the PCS by using the (colorimetric) inverse output transform. (These two
steps can be replaced by an equivalent “preview” transform.) Finally they are transformed (colorimetrically)
into monitor coordinates for previewing. The result of compression to the output gamut should then be vis-
ible in the displayed image.
D.9  Colorimetry corrections and adjustments in Input Profiles
The purpose of an input profile is to transform an image into the PCS—i.e., to specify the colors that are
desired in the output. Since there are many possible intentions that a user might have for these colors, we
cannot impose many restrictions on the nature of the transforms involved. Bearing in mind the capabilities
of the output profiles, as just outlined, we can suggest the possibilities available to various classes of input
profiles.
D.10  Scanned reflection prints
Here the intended viewing environment may be identical to the reference, but, if not, adaptive corrections
should be applied to the colorimetry. In the simplest case, the profile may consist of a transformation from