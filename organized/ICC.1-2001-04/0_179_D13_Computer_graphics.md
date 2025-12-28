# 0.179 D.13 Computer graphics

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