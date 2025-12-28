# 0.151  technologyTag 

This tag describes the structure containing information for identification of the profiles used in a sequence. 
This tag is typically used in DeviceLink profiles to identify the original profiles that were combined to create the 
final profile. 
9.2.44 redMatrixColumnTag 
Tag signature: ‘rXYZ’ (7258595Ah) 
Permitted tag type: XYZType 
This tag contains the first column in the matrix, which is used in matrix/TRC transforms. 
9.2.45 redTRCTag 
Tag signature: ‘rTRC’ (72545243h) 
Permitted tag types: curveType or parametricCurveType 
This tag contains the red channel tone reproduction curve. The first element represents no colorant (white) or 
phosphor (black) and the last element represents 100 % colorant (red) or 100 % phosphor (red).  
9.2.46 saturationRenderingIntentGamutTag 
Tag signature: ‘rig2’ (72696732h) 
Permitted tag type: signatureType 
There is only one standard reference medium gamut, as defined in ISO 12640-3. When the signature is 
present, the specified gamut is defined to be the reference medium gamut for the PCS side of both the A2B2 
and B2A2 tags, if they are present. If this tag is not present, the saturation rendering intent reference gamut is 
unspecified. The standard PCS reference medium gamut signatures that shall be used are listed in Table 28. 
Table 28 — Saturation rendering intent gamut 
PCS reference medium gamut 
Signature 
Hex encoding 
Perceptual reference medium gamut 
‘prmg’ 
70726D67h 
 
NOTE 
It is possible that the ICC will define other signature values in the future. 
9.2.47 technologyTag 
Tag signature: ‘tech’ (74656368h) 
Permitted tag type: signatureType 
The device technology signatures that shall be used are listed in Table 29.

Table 29 — Technology signatures 
Technology 
Signature 
Hex encoding 
Film scanner 
‘fscn’ 
6673636Eh 
Digital camera 
‘dcam’ 
6463616Dh 
Reflective scanner 
‘rscn’ 
7273636Eh 
Ink jet printer 
‘ijet’ 
696A6574h 
Thermal wax printer 
‘twax’ 
74776178h 
Electrophotographic printer 
‘epho’ 
6570686Fh 
Electrostatic printer 
‘esta’ 
65737461h 
Dye sublimation printer 
‘dsub’ 
64737562h 
Photographic paper printer 
‘rpho’ 
7270686Fh 
Film writer 
‘fprn’ 
6670726Eh 
Video monitor 
‘vidm’ 
7669646Dh 
Video camera 
‘vidc’ 
76696463h 
Projection television 
‘pjtv’ 
706A7476h 
Cathode ray tube display 
‘CRT ’ 
43525420h 
Passive matrix display 
‘PMD ’ 
504D4420h 
Active matrix display 
‘AMD ’ 
414D4420h 
Photo CD 
‘KPCD’ 
4B504344h 
Photographic image setter  
‘imgs’ 
696D6773h 
Gravure 
‘grav’ 
67726176h 
Offset lithography 
‘offs’ 
6F666673h 
Silkscreen 
‘silk’ 
73696C6Bh 
Flexography 
‘flex’ 
666C6578h 
Motion picture film scanner 
‘mpfs’ 
6D706673h 
Motion picture film recorder 
‘mpfr’ 
6D706672h 
Digital motion picture camera 
‘dmpc’ 
646D7063h 
Digital cinema projector 
‘dcpj’ 
64636A70h 
 
9.2.48 viewingCondDescTag 
Tag signature: ‘vued’ (76756564h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the viewing conditions. The 
content of this structure is described in 10.13.  
9.2.49 viewingConditionsTag 
Tag signature: ‘view’ (76696577h) 
Permitted tag type: viewingConditionsType 
This tag defines the viewing conditions parameters. The content of this structure is described in 10.28.