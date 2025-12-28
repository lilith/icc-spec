# 6.4.42 screeningDescTag

File Format for Color Profiles
© 2001 ICC
– 37 –
Spec ICC.1:2001-04
lute colorimetric, perceptual, and saturation. These intents are meant to correspond to the rendering
intents of the profile’s header.
See Annex C for the relationship between the ICC profile data and PostScript Tags.
6.4.40  redColorantTag
Tag Type:  XYZType
Tag Signature:  ‘rXYZ’  (7258595Ah)
Relative XYZ values of red phosphor or colorant. 
6.4.41  redTRCTag
Tag Type:  curveType
Tag Signature:  ‘rTRC’  (72545243h)
Red channel tone reproduction curve. The first element represents no colorant (white) or phosphors
(black) and the last element represents 100 percent colorant (red) or 100 percent phosphor (red).
6.4.42  screeningDescTag
Tag Type:  textDescriptionType
Tag Signature:  ‘scrd’  (73637264h)
Structure containing invariant and localizable versions of the screening conditions. The content of this
structure is described in 6.5.17.
6.4.43  screeningTag
Tag Type:  screeningType
Tag Signature:  ‘scrn’  (7363726Eh)
This tag contains screening information for a variable number of channels.
6.4.44  technologyTag
Tag Type:  signatureType
Tag Signature:  ‘tech’  (74656368h)
Device technology information such as CRT, Dye Sublimation, etc. The encoding is such that:
Table 33 — Technology signatures
Technology
Signature
Hex Encoding
Film Scanner
‘fscn’
6673636Eh
Digital Camera
‘dcam’
6463616Dh
Reflective Scanner
‘rscn’
7273636Eh
Ink Jet Printer
‘ijet’
696A6574h
Thermal Wax Printer
‘twax’
74776178h
Electrophotographic Printer
‘epho’
6570686Fh