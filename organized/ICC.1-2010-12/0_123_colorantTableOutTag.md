# 0.123 colorantTableOutTag 

where (XYZ)SRC represents the measured nCIEXYZ value in the actual device viewing condition and (XYZ)PCS 
represents the chromatically adapted nCIEXYZ value. 
The chromatic adaptation matrix is a combination of three separate conversions as defined in Annex E. 
9.2.16 chromaticityTag 
Tag signature: ‘chrm’ (6368726Dh) 
Permitted tag type: chromaticityType 
This tag contains the type and the data of the phosphor/colorant chromaticity set used. 
9.2.17 colorantOrderTag 
Tag signature: ’clro’ (636C726Fh) 
Permitted tag type: colorantOrderType 
This tag specifies the laydown order of colorants. 
9.2.18 colorantTableTag 
Tag signature: ’clrt’ (636C7274h) 
Permitted tag type: colorantTableType 
This tag identifies the colorants used in the profile by a unique name and set of PCSXYZ or PCSLAB values. 
When used in DeviceLink profiles only the PCSLAB values shall be permitted. 
9.2.19 colorantTableOutTag 
Tag signature: ‘clot’ (636C6F74h)  
Permitted tag type: colorantTableType  
This tag identifies the colorants used in the profile by a unique name and set of PCSLAB values. This tag is 
used for DeviceLink profiles only. 
9.2.20 colorimetricIntentImageStateTag 
Tag signature: ‘ciis’ (63696973h) 
Permitted tag type: signatureType 
This tag indicates the image state of PCS colorimetry produced using the colorimetric intent transforms. If 
present, the colorimetricIntentImageStateTag shall specify one of the ICC-defined image states shown in 
Table 26 and described herein. Other image state specifications are reserved for future ICC use. 
NOTE 1 
When the state of the image colorimetry represented in the PCS is different from that of the image data in the 
file, the colorimetric intent image state includes the word “estimates”. This will be the case when transformation of the 
image file data to colorimetry is not fully deterministic. 
EXAMPLE 
If the spectral sensitivities of a digital camera sensor (or photographic film) are not a linear transform of 
the CIE XYZ colour matching functions, there will not be a single “correct” transform to focal plane colorimetry.