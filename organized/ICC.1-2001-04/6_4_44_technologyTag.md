# 6.4.44 technologyTag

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

File Format for Color Profiles
© 2001 ICC
– 38 –
Spec ICC.1:2001-04
6.4.45  ucrbgTag
Tag Type:  ucrbgType
Tag Signature:  ‘bfd ’  (62666420h)
Under color removal and black generation specification.  This tag contains curve information for both under
color removal and black generation in addition to a general description. The content of this structure is
described in 6.5.20.
This tag provides descriptive information only and is not involved in the processing model.
6.4.46  viewingCondDescTag
Tag Type:  textDescriptionType
Tag Signature:  ‘vued’  (76756564h)
Structure containing invariant and localizable versions of the viewing conditions. The content of this struc-
ture is described in 6.5.17.
6.4.47  viewingConditionsTag
Tag Type:  viewingConditionsType
Tag Signature:  ‘view’  (76696577h)
Viewing conditions parameters.  The content of this structure is described in 6.5.25.
Electrostatic Printer
‘esta’
65737461h
Dye Sublimation Printer
‘dsub’
64737562h
Photographic Paper Printer
‘rpho’
7270686Fh
Film Writer
‘fprn’
6670726Eh
Video Monitor
‘vidm’
7669646Dh
Video Camera
‘vidc’
76696463h
Projection Television
‘pjtv’
706A7476h
Cathode Ray Tube Display
‘CRT ’
43525420h
Passive Matrix Display
‘PMD ’
504D4420h
Active Matrix Display
‘AMD ’
414D4420h
Photo CD
‘KPCD’
4B504344h
PhotoImageSetter
‘imgs’
696D6773h
Gravure
‘grav’
67726176h
Offset Lithography
‘offs’
6F666673h
Silkscreen
‘silk’
73696C6Bh
Flexography
‘flex’
666C6578h
Table 33 — Technology signatures