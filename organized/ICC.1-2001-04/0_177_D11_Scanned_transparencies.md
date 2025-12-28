# 0.177 D.11 Scanned transparencies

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