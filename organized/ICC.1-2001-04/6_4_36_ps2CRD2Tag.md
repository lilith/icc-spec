# 6.4.36 ps2CRD2Tag

File Format for Color Profiles
© 2001 ICC
– 36 –
Spec ICC.1:2001-04
PostScript Level 2 Type 1 CRD for the media-relative Colorimetric rendering intent. This tag provides the
dictionary operand to the setcolorrendering operator. This tag can be used in conjunction with the
setcolorrendering operator on any PostScript Level 2 device.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.36  ps2CRD2Tag
Tag Type:  dataType
Tag Signature:  ‘psd2’  (70736432h)
PostScript Level 2 Type 1 CRD for the Saturation rendering intent. This tag provides the dictionary oper-
and to the setcolorrendering operator. This tag can be used in conjunction with the setcolorrendering oper-
ator on any PostScript Level 2 device.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.37  ps2CRD3Tag
Tag Type:  dataType
Tag Signature:  ‘psd3’  (70736433h)
PostScript Level 2 Type 1 CRD for the ICC-Absolute Colorimetric rendering intent. This tag provides the
dictionary operand to the setcolorrendering operator. This tag can be used in conjunction with the
setcolorrendering operator on any PostScript Level 2 device.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.38  ps2CSATag
Tag Type:  dataType
Tag Signature:  ‘ps2s’  (70733273h)
PostScript Level 2 color space array. This tag provides the array operand to the setcolorspace operator.
For color spaces that fit within the original PostScript Level 2 device independent color model no operator
verification need be performed. For color spaces that fit only within extensions to this model, operator veri-
fication is first required. An example of this would be for Calibrated CMYK input color spaces which are
supported via an extension. In such cases where the necessary PostScript Level 2 support is not available,
PostScript Level 1 color spaces, such as DeviceCMYK, can be used, or the colors can be converted on the
host using a CMS. In the latter case, the PostScript Level 1 color operators are used to specify the device
dependent (pre-converted) colors. The PostScript contained in this tag expects the associated color values
instantiated either through setcolor or image to be in the range [0, 1].
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.39  ps2RenderingIntentTag
Tag Type:  dataType
Tag Signature:  ‘ps2i’  (70733269h)
PostScript Level 2 rendering intent. This tag provides the operand to the findcolorrendering operator.
findcolorrendering is not necessarily supported on all PostScript Level 2 devices, hence its existence must
first be established. Standard values for ps2RenderingIntentTag are media-relative colorimetric, ICC-abso-