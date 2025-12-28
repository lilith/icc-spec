# 0.150 saturationRenderingIntentGamutTag 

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