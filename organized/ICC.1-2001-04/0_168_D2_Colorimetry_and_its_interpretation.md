# 0.168 D.2 Colorimetry and its interpretation

File Format for Color Profiles
© 2001 ICC
– 79 –
Spec ICC.1:2001-04
D.2  Colorimetry and its interpretation
The issue of interpretation has received little attention in the recent past, because it has been widely
believed that the choice of a suitable coordinate system—preferably one founded on CIE colorimetry, a
system of measurement and quantification of visual color stimuli created and promoted by the Commission
Internationale de l’Éclairage—would suffice to guarantee device independence. The notion was that color-
imetric matching of the renderings on various media was the key to satisfactory color reproduction, and
that interpretation was not needed. However, although colorimetry can be an essential element of a suc-
cessful approach to color management, it is usually necessary to modify the colorimetric specification for
renderings on different media.
Different media require different physical color stimuli, in certain cases, because they will be viewed in dif-
ferent environments—e.g., different surround conditions or illuminants; the observers, therefore, will expe-
rience different adaptive effects. In order to preserve the same color appearance in these different
environments, the colorimetry must be corrected to compensate for the adaptation of the human visual
system and for physical differences in the viewing environments, such as flare. Although color appearance
is still an active research topic, the most common forms of adaptation are understood reasonably well, so
that the required corrections in the colorimetry for different viewing conditions can be modeled with suffi-
cient accuracy. 
There are other reasons why the colorimetry may be altered for specific media. For instance, hard-copy
media—even those intended for the same viewing conditions—differ considerably in their dynamic range
and color gamut. A well-crafted rendering of an image on a specific medium will take advantage of the
capabilities of that medium without creating objectionable artifacts imposed by its limitations. For instance,
the tone reproduction of the image should provide sufficient contrast in the midtones without producing
blocked-up shadows or washed-out highlights. The detailed shape of the tone curve will depend on the
minimum and maximum densities (Dmin and Dmax) attainable in the medium. Clearly, there is consider-
able art involved in shaping the tone-reproduction and color-reproduction characteristics of different media,
and much of this art is based on subjective, aesthetic judgments. As a result, the substrate (paper, trans-
parency material, etc.) and the colorants used in a medium will be exploited to impart a particular “person-
ality” to the reproduction that is characteristic of the medium. 
Furthermore, the desired behavior of a color-management system depends strongly on artistic intent. If the
output medium is identical to the input medium—say, 35-mm slides—, the desired behavior is typically to
create a duplicate of the original. But if the two media are different, it is not so obvious what the default
behavior should be. In some cases, the intent may be to retain all or part of the personality of the original;
in other cases, it may be more important to remove the personality of the original and replace it with a fresh
rendering that has the full personality of the output medium. Sometimes the simulation of a third medium
may be important—as when an image is displayed on a monitor to preview a rendering on a dye-diffusion
printer, retaining (as well as possible) the personality of an original image scanned from a photographic
print! It is essential to the success of color-management systems that a broad range of options be kept
open. The interpretation of the PCS merely defines the particular default behavior that will be facilitated by
the system without explicit intervention by the application or user. Alternative behaviors are not excluded
by this choice; they simply will not be the default and will require more work.
With this context in mind, we present the following interpretation: 
The PCS represents desired color appearances. 
Here, the term desired is used to indicate that the interpretation is oriented towards colors to be produced
on an output medium. It also is used to imply that these colors are not restricted by the limitations of any
particular output medium. It is helpful here to conceptualize a “reference reproduction medium”, with a
large gamut and dynamic range, as the target medium for the desired colors. Consequently, it is the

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