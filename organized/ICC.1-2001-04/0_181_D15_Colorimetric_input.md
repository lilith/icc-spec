# 0.181 D.15 Colorimetric input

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

File Format for Color Profiles
© 2001 ICC
– 86 –
Spec ICC.1:2001-04
D.16  Techniques for colorimetry corrections
As we have seen, if the viewing conditions of the medium are different from the reference (e.g., projected
slides or video viewed in dim or dark surround), corrections to the colorimetry of the reproduction should be
applied.1) These should be designed to correct for differences in the flare light present in these environ-
ments, as well as the effects of non-normal surround, brightness adaptation to the absolute radiant flux of
the illumination, and any other effects that are found to be significant. And if the medium was intended to
be viewed under an illuminant of different chromaticity than that of D50, the profile should incorporate cor-
rections for chromatic adaptation; these can simply be based on a linear scaling in XYZ (which happens
automatically in the CIELAB system); alternatively, it can be based on the linear Von Kries transformation 2)
(or, if preferred, a more sophisticated, nonlinear model of color appearance, such as that of Hunt3) or
Nayatani4)). 
If the creators of device profiles universally apply these corrections to their colorimetric data, the PCS will
have a universal, unambiguous interpretation, and images rendered “colorimetrically” will evoke (as nearly
as possible) the same appearance, regardless of the medium and viewing environment of the reproduc-
tion. In this way, the same image can be rendered on photographic transparency material, various reflec-
tive print media, CRT’s, etc., and will, by and large, appear similar to the viewer. This goal cannot be
achieved simply by matching the colorimetry of the reproductions. Various forms of explicit gamut com-
pression and input effects can be made available for situations where other goals are important; the rec-
ommended PCS interpretation does not limit these possibilities in any way: it merely facilitates the default
behavior of the color-management system.
1) Hunt, op. cit., pp. 56–61.
2) R.W.G. Hunt, Measuring Color, Ellis Horwood, pp. 70–71.
3) Ibid., pp. 146–173.
4) Y. Nayatani, K. Takahama, and H. Sobagaki, “Prediction of color appearance under various adapting conditions”,
Color Res. Appl., 11, 62 (1986).