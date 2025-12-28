# 0.178 D.12 Scanned negatives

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

File Format for Color Profiles
© 2001 ICC
– 85 –
Spec ICC.1:2001-04
D.13  Computer graphics
Such imagery is usually synthesized in the RGB space of a display monitor that provides visual feedback
to the operator. Thus, adaptive corrections may need to be applied to the colorimetry of the monitor to
define the colorimetry of a reference print having the same appearance.
The personality here is that of the synthetic image on the monitor screen.
D.14  Scene capture
This pathway refers to video cameras, electronic still cameras, and other technologies (such as Photo
CD™) that provide a capability of approximately determining the colorimetry of objects in a real-world
scene. In most cases, the tone scale must be adjusted to provide enough contrast for viewing the refer-
ence medium in the reference environment; the colorfulness of the image should also be enhanced some-
what for that environment. The personality of the result, of course, depends on the nature of these
adjustments.
D.15  Colorimetric input
In some cases, input colors are specified that are intended to be processed colorimetrically, without any
tone shaping or chromatic enhancement. This might be the case, for instance, when a scene-capture
device is used to record the colorimetry of real-world objects for scientific reasons, rather than for creating
a pleasing reproduction. It may also be the case when particular spot colors are specified in colorimetric
terms. In these cases, the specified colorimetric values are left intact in the transformation to the PCS; no
adaptive corrections or adjustments are applied. The PCS values should be represented in media-relative
colorimetry, and the “white point” tag specifies the reference point for the scaling. In some cases this refer-
ence point will have a luminance of 1.0, and there will be no difference between media-relative and ICC-
absolute colorimetry. In other cases the reference point will have the colorimetry of (say) the paper stock
used in a spot-color sample book or of a particular light neutral in a scene. In most of these cases, the pre-
ferred output rendering will also be “colorimetric”. By default, as before, this will entail media-relative colo-
rimetry; ICC-absolute colorimetry can be achieved, outside of the default transforms, by taking account of
the “white point” tags of the input and output profiles and converting appropriately. 
An image of this kind can be said to have no personality. 
As can be inferred from some of these examples, the user may have a choice of input profiles having dif-
ferent intents, as well as a choice among output transforms having different intents. The end result
depends on both of these choices, which, for the most predictable color reproduction, should be made in
coordination. To aid in this coordination, there are profile tags that specify the rendering intent and that dis-
tinguish between input transforms that are colorimetric (aside from possible corrections for flare and adap-
tation) and those that have applied adjustments to the colorimetry.