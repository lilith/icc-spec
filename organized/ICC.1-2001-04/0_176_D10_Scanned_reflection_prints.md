# 0.176 D.10 Scanned reflection prints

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

File Format for Color Profiles
© 2001 ICC
– 84 –
Spec ICC.1:2001-04
scanner signals to the colorimetry of the medium. In this case, the personality of the input medium has
been preserved. If the output rendering is also “colorimetric”, the result will be an appearance match to the
original. Indeed, if the output medium is the same as the input medium, the result should be a close facsi-
mile or duplicate of the original.
By default, the rendering is based on media-relative colorimetry, as discussed above. Therefore, it should
be remembered, when creating an input profile, that the (XYZ)D50 point of the PCS will be mapped to the
Dmin of the output medium. This implies that the Dmin of the input medium must be mapped to the
(XYZ)D50 point of the PCS, in order to facilitate the duplication of an original and a media-relative colorim-
etry match when cross-rendering.
In order to enable the alternative of ICC-absolute colorimetry, the mediaWhitePointTag of the input profile
should be used to specify the colorimetry of the paper. This allows the ICC-absolute colorimetry of the orig-
inal to be computed from media-relative colorimetry represented in the PCS, by analogy to Equations 1–3
above. These ICC-absolute color stimuli can then be converted to media-relative colorimetry for output by
using the “white point” field of the output profile in Equations 4–6.
There are other possibilities, however. The input profile could be designed to remove some or all of the
personality of the input medium, so that the PCS encoding makes use of more of the gamut and dynamic
range of the reference medium. In these cases, it will probably be best to choose some form of explicit
gamut compression in the output profile. The result may differ in appearance considerably from the original
and will constitute a fresh rendering tuned to the capabilities and limitations of the output medium.
In any case, a calibrated color monitor, if available, can be used to display an accurate preview of the
result.
D.11  Scanned transparencies
Since transparencies are intended for viewing in a variety of environments, different kinds of adaptive cor-
rections may be applied to the colorimetry of the input medium to obtain colors in the PCS. For instance,
the device profile might transform scanner signals into the colorimetry of a reference print that would have
the same appearance in the reference environment as the transparency produces in a projection environ-
ment. (Note that there may be no actual reflection print medium that has sufficient dynamic range to repro-
duce all of these color appearances). In this scenario, the personality of the color-reversal film or other
transparency material is retained, even though the colorimetry has been modified for the PCS; still, this
may be loosely termed a “colorimetric” transform, since the only corrections are for flare and adaptation.
As in the case of input prints, there are other possibilities: some or all of the personality of the input
medium can be removed, according to artistic intent, yielding different results, which also depend on the
style of gamut compression selected for output.
Normally, the Dmin of the input medium should be mapped to (XYZ)D50 in the PCS. The absolute,
adapted XYZ of the Dmin color is recorded in the “medium white point” tag.
D.12  Scanned negatives
Photographic negatives, of course, are not intended for direct viewing. Therefore, the colorimetry that is
relevant here might be that of a hypothetical reflection print made from the negative and intended for view-
ing in the reference environment. No adaptive corrections should be applied. The personality of the result
is that of the negative-positive system as a whole. Again, other possibilities exist, depending on artistic
intent.