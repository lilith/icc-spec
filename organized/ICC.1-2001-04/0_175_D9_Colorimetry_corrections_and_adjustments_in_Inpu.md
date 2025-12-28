# 0.175 D.9 Colorimetry corrections and adjustments in Input Profiles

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