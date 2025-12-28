# 9.2.28 DToB3Tag

Tag signature ‘D2B3’ (44324233h) 
Allowed tag types: multiProcessElementsType 
This tag defines a colour transform from Device to PCS. It supports float32Number-encoded input range, output 
range and transform, and provides a means to override the AToB1Tag with associated ICC-absolute 
colorimetric rendering intent processing. As with the AToB1Tag and associated ICC-absolute colorimetric 
rendering intent processing, it defines a transform to achieve an ICC-absolute colorimetric rendering. The 
processing mechanism is described in multiProcessElementsType (see 10.14). 
9.2.29 gamutTag 
Tag signature: ‘gamt’ (67616D74h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
Out of gamut tag. The processing mechanisms are described in lut8Type or lut16Type or lutBToAType. 
This tag provides a table in which PCS values are the input and a single output value for each input value is the 
output. If the output value is 0, the PCS colour is in-gamut. If the output is non-zero, the PCS colour is out-of-
gamut. 
9.2.30 grayTRCTag 
Tag signature: ‘kTRC’ (6B545243h)

Permitted tag types: curveType or parametricCurveType 
This tag contains the grey tone reproduction curve. The tone reproduction curve provides the necessary 
information to convert between a single device channel and the PCSXYZ or PCSLAB encoding. The first 
element represents black and the last element represents white. The computational model supported by the 
grayTRC tag is defined in F.2. 
9.2.31 greenMatrixColumnTag 
Tag signature: ‘gXYZ’ (6758595Ah) 
Permitted tag type: XYZType 
This tag contains the second column in the matrix, which is used in matrix/TRC transforms. 
9.2.32 greenTRCTag 
Tag signature: ‘gTRC’ (67545243h) 
Permitted tag types: curveType or parametricCurveType 
This tag contains the green channel tone reproduction curve. The first element represents no colorant (white) 
or phosphor (black) and the last element represents 100 % colorant (green) or 100 % phosphor (green). 
9.2.33 luminanceTag 
Tag signature: ‘lumi’ (6C756D69h) 
Permitted tag type: XYZType 
This tag contains the absolute luminance of emissive devices in candelas per square metre as described by the 
Y channel. 
NOTE 
The X and Z values are set to zero. 
9.2.34 measurementTag 
Tag signature: ‘meas’ (6D656173h) 
Permitted tag type: measurementType 
This tag describes the alternative measurement specification, such as a D65 illuminant instead of the default 
D50. 
9.2.35 metadataTag   
Tag signature: ‘meta’ (6D657461h)  
Allowed tag types: dictType  
This tag contains a set of metadata items for the profile.  
The names and values in the set shall be taken from the ICC metadata registry, available on the ICC web site 
http://www.color.org/. Display elements should be taken from the metadata registry, as this provides common 
localizations. 
9.2.36 mediaWhitePointTag 
Tag signature: ‘wtpt’ (77747074h) 
Permitted tag type: XYZType

This tag, which is used for generating the ICC-absolute colorimetric intent, specifies the chromatically adapted 
nCIEXYZ tristimulus values of the media white point. When the measurement data used to create the profile 
were specified relative to an adopted white with a chromaticity different from that of the PCS adopted white, the 
media white point nCIEXYZ values shall be adapted to be relative to the PCS adopted white chromaticity using 
the chromaticAdaptationTag matrix, before recording in the tag. For capture devices, the media white point is 
the encoding maximum white for the capture encoding. For displays, the values specified shall be those of the 
PCS illuminant as defined in 7.2.16. 
See Clause 6 and Annex A for a more complete description of the use of the media white point. 
9.2.37 namedColor2Tag 
Tag signature: ‘ncl2’ (6E636C32h) 
Permitted tag type: namedColor2Type 
This tag contains the named colour information providing a PCS and optional device representation for a list of 
named colours. 
9.2.38 outputResponseTag 
Tag signature: ‘resp’ (72657370h) 
Permitted tag type: responseCurveSet16Type 
This tag describes the structure containing a description of the device response for which the profile is intended. 
The content of this structure is described in 10.19. 
NOTE 
The user’s attention is called to the possibility that the use of this tag for device calibration can require use of an 
invention covered by patent rights. By publication of this ICC specification, no position is taken with respect to the validity of 
this claim or of any patent rights in connection therewith. The patent holder has, however, filed a statement of willingness to 
grant a license under these rights on reasonable and non-discriminatory terms and conditions to applicants desiring to obtain 
such a license. Details can be obtained from the International Color Consortium (1899 Preston White Drive, Reston, Virginia 
20191-4367, USA). See Introduction. 
9.2.39 perceptualRenderingIntentGamutTag 
Tag signature: ‘rig0’ (72696730h) 
Permitted tag type: signatureType 
There is only one standard reference medium gamut, as defined in ISO 12640-3. When the signature is present, 
the specified gamut is defined to be the reference medium gamut for the PCS side of both the A2B0 and B2A0 
tags, if they are present. If this tag is not present, the perceptual rendering intent reference gamut is unspecified. 
The standard PCS reference medium gamut signatures that shall be used are listed in Table 27: 
Table 27 — Perceptual rendering intent gamut 
PCS reference medium gamut 
Signature 
Hex encoding 
Perceptual reference medium gamut 
‘prmg’ 
70726D67h 
 
NOTE 1 
Because the perceptual intent is the typical default rendering intent, it is most important to use the PRMG for 
this rendering intent. 
NOTE 2 
It is possible that the ICC will define other signature values in the future.

9.2.40 preview0Tag 
Tag signature: ‘pre0’ (70726530h) 
Permitted tag types: lut8Type or lut16Type or lutAToBType or lutBToAType 
This tag contains the preview transformation from PCS to device space and back to the PCS. This tag contains 
the combination of tag B2A0 and tag A2B1, or equivalent transforms. The processing mechanisms are 
described in lut8Type or lut16Type or lutAToBType or lutBToAType (see 10.8, 10.9, 10.10 and 10.11). 
9.2.41 preview1Tag 
Tag signature: ‘pre1’ (70726531h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
This tag defines the preview transformation from PCS to device space and back to the PCS. This tag contains 
the combination of tag B2A1 and tag A2B1, or equivalent transforms. The processing mechanisms are 
described in lut8Type or lut16Type or lutAToBType or lutBToAType (see 10.8, 10.9, 10.10 and 10.11). 
9.2.42 preview2Tag 
Tag signature: ‘pre2’ (70726532h) 
Permitted tag types: lut8Type or lut16Type or lutBToAType 
This tag contains the preview transformation from PCS to device space and back to the PCS. This tag contains 
the combination of tag B2A2 and tag A2B1, or equivalent transforms. The processing mechanisms are 
described in lut8Type or lut16Type or lutAToBType or lutBToAType (see 10.8, 10.9, 10.10 and 10.11). 
9.2.43 profileDescriptionTag 
Tag signature: ‘desc’ (64657363h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the profile description for display. 
The content of this structure is described in 10.13. This invariant description has no fixed relationship to the 
actual profile disk file name. 
NOTE 
It is helpful if an identification of the characterization data that was used in the creation of the profile is included 
in the profileDescriptionTag (e.g. “based on CGATS TR 001”)[10]. See also 7.2.11. 
9.2.44 profileSequenceDescTag 
Tag signature: ‘pseq’ (70736571h) 
Permitted tag type: profileSequenceDescType 
This tag describes the structure containing a description of the profile sequence from source to destination, 
typically used with the DeviceLink profile. The content of this structure is described in 10.17. 
9.2.45 profileSequenceIdentifierTag 
Tag signature: ‘psid’ (70736964h) 
Permitted tag type: profileSequenceIdentifierType 
This tag describes the structure containing information for identification of the profiles used in a sequence. This 
tag is typically used in DeviceLink profiles to identify the original profiles that were combined to create the final 
profile.

9.2.46 redMatrixColumnTag 
Tag signature: ‘rXYZ’ (7258595Ah) 
Permitted tag type: XYZType 
This tag contains the first column in the matrix, which is used in matrix/TRC transforms. 
9.2.47 redTRCTag 
Tag signature: ‘rTRC’ (72545243h) 
Permitted tag types: curveType or parametricCurveType 
This tag contains the red channel tone reproduction curve. The first element represents no colorant (white) or 
phosphor (black) and the last element represents 100 % colorant (red) or 100 % phosphor (red).  
9.2.48 saturationRenderingIntentGamutTag 
Tag signature: ‘rig2’ (72696732h) 
Permitted tag type: signatureType 
There is only one standard reference medium gamut, as defined in ISO 12640-3. When the signature is present, 
the specified gamut is defined to be the reference medium gamut for the PCS side of both the A2B2 and B2A2 
tags, if they are present. If this tag is not present, the saturation rendering intent reference gamut is unspecified. 
The standard PCS reference medium gamut signatures that shall be used are listed in Table 28. 
Table 28 — Saturation rendering intent gamut 
PCS reference medium gamut 
Signature 
Hex encoding 
Perceptual reference medium gamut 
‘prmg’ 
70726D67h 
 
NOTE 
It is possible that the ICC will define other signature values in the future. 
9.2.49 technologyTag 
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
Liquid crystal display 
‘LCD ‘ 
4C434420h 
Organic LED display 
‘OLED’ 
4F4C4544h 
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
 
9.2.50 viewingCondDescTag 
Tag signature: ‘vued’ (76756564h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the viewing conditions. The 
content of this structure is described in 10.13.  
9.2.51 viewingConditionsTag 
Tag signature: ‘view’ (76696577h) 
Permitted tag type: viewingConditionsType 
This tag defines the viewing conditions parameters. The content of this structure is described in 10.28.