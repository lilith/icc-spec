# 0.4 Rendering intents

In general, actual device colour gamuts will fail to match each other, and that of the perceptual intent reference 
medium, to varying degrees. Because of this mismatch, and because of the needs of different applications, four 
rendering intents (colour rendering styles) are defined in this document. Each one represents a different colour 
reproduction objective. The colorimetric rendering intents operate directly on measured colorimetric values, with 
correction for chromatic adaptation when the measured values were not obtained relative to the PCS adopted

viii  
white chromaticity. The other rendering intents (perceptual and saturation) operate on colorimetric values which 
are adjusted in an as-needed fashion to account for any differences between devices, media, and viewing 
conditions. 
Two colorimetric rendering intents are specified in this document, though only one is included fully constructed 
in the profile. The included media relative colorimetric intent is based on media-relative colorimetry, which is 
normalized relative to the media white for reflecting, transmitting, and self-luminous media, or, in the case of 
colour encodings and capture, to the colour encoding values that correspond to the highest perceived brightness. 
Thus the media white will have the values of 100, 0, 0 in PCSLAB. This ensures that highlight clipping will not 
occur when the media-relative colorimetric intent is used. The use of media-relative colorimetry enables colour 
reproductions to be defined which maintain highlight detail, while keeping the medium ‘white’, even when the 
original and reproduction media differ in colour. However, this rendering intent introduces some change in all 
colours in the reproduction when the media whites of the source and destination do not match. 
The PCS adopted white is defined to be the radiance of a perfect reflecting diffuser illuminated by a source with 
a spectral power distribution matching that of CIE Illuminant D50. ICC profiles contain the values of the media 
white, adapted to be relative to the chromaticity of the PCS adopted white. For the ICC-absolute colorimetric 
rendering intent, all of the colorimetric values are re-calculated to be relative to the tristimulus values of the PCS 
adopted white. When source and destination viewing conditions are identical and an exact colour match is 
required for all within-gamut colours (including the source medium colour), it is recommended that the ICC-
absolute colorimetric rendering intent is used. This rendering intent can also be useful in other situations. 
The colour rendering of the perceptual and saturation rendering intents is vendor specific. The former, which is 
useful for general reproduction of pictorial images, typically includes tone scale adjustments to map the dynamic 
range of one medium to that of another, and gamut reshaping and mapping to deal with gamut mismatches. 
The latter has historically been useful for images which contain objects such as charts or diagrams, and usually 
involves compromises such as trading off preservation of hue in order to preserve the vividness of pure colours. 
As the saturation rendering intent is neither required to contain colorimetric characterization information or to 
use the perceptual intent reference medium, it is the only option, in proprietary systems, for providing colour 
rendering and re-rendering transforms to and from custom reference media represented in the PCS. For broader 
interoperability when using the saturation rendering intent, the perceptual reference medium can be used, and 
its use indicated. 
For perceptual transforms it is necessary, in order to optimize colour rendering, to provide a realistic target for 
the colour rendering. For this reason, a reference medium and reference viewing condition have been defined 
which apply only to the perceptual rendering. The reference medium is defined as a hypothetical reflection print 
on a substrate with a white having a neutral reflectance of 89 %, and a density range of 2,459 3. The reference 
viewing condition is the P2 condition specified in ISO 3664, i.e. D50 at 500 lx for viewing reflecting media. A 
neutral surround of 20 % reflectance is assumed. The colour gamut of the reference medium is qualitatively 
specified as that of a reflection print, and whatever colour gamut is used in the PCS is required to be consistent 
with the specified dynamic range of the perceptual reference medium. It is recommended that the reference 
gamut specified in ISO 12640-3 be used as a more explicit target gamut for improved interoperability. It is 
recommended that profile creators consider this gamut to be the target for perceptual intent colour rendering 
and re-rendering to the PCS. Likewise, the perceptual intent colour re-rendering from the PCS needs to assume 
this gamut as the starting gamut for colour re-rendering to the destination medium. However, even when the 
use of this gamut is indicated, perceptual intent transforms need to be designed to produce the best visual 
results, and need not conform exactly to this gamut in the PCS. 
The choice of a reference medium with a realistic black point for the perceptual intent provides a well-defined 
aim when colour rendering or re-rendering are required. Inputs with a dynamic range greater than a reflection 
print (e.g. a slide film image, or the colorimetry of high-range scenes) can have their highlights and shadows 
smoothly compressed to the range of the reference medium in such a way that these regions can be expanded 
again without undue loss of detail on output to wide-range media. Likewise, images from original media with 
limited dynamic range can be colour re-rendered to the expanded dynamic range of the reference medium, in 
order to produce better quality in subsequent reproductions. Bi-directional transform pairs (e.g. data-to-PCS 
and PCS-to-data for each rendering intent) in the profiles can be used to undo prior PCS-to-data colour re-
rendering so that a differently optimized reproduction can be produced for a different reproduction medium. 
Profiles generally offer different transformations for different rendering intents. When the rendering intent is 
selected the corresponding transformation is selected by the colour management system. The choice of 
rendering intent is highly dependent upon the intended use. In general, the perceptual rendering intent is most

ix 
applicable for the colour re-rendering of natural images, to make pleasing and aesthetically similar, but not 
exactly matching, reproductions on different media. The ICC-absolute colorimetric rendering intent is most 
appropriate for a proofing environment, where the colour reproduction obtained on one device is simulated on 
another. The media-relative colorimetric rendering intent is appropriate when mapping of the source medium 
white to the destination medium white is desired, but a full colour re-rendering is not. 
For those requiring further information, an extended discussion of many of the issues described above is 
provided in Annex D.