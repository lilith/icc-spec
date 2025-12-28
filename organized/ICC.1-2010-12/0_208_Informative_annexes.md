# 0.208 Informative annexes

Annex A 
(informative) 
 
Data colour encodings and rendering intents 
A.1 General 
The colour profile format defined in this 
 supports a wide variety of colour encodings divided 
into three basic families which are nCIEXYZ based, RGB based and CMYK based. An achromatic (grey) 
colour space is also specified. The basic spaces, together with spaces which may be derived from them, are 
given in Table A.1. 
ICC specification
Table A.1 — Colour encoding types supported 
Base space 
Description 
Derivative spaces 
nCIEXYZ 
Base CIE device-independent colour space 
CIELAB, PCSXYZ, PCSLAB, 
CIELUV, CIEYxy 
GRAY 
Monochrome device-dependent colour space 
 
RGB 
Base device-dependent colour space 
HLS, HSV, YCbCr 
CMY 
Base device-dependent colour space 
 
CMYK 
Base device-dependent colour space 
 
 
The CIE colour spaces are defined in CIE 15. Derivatives of the nCIEXYZ space are defined as connection 
spaces (PCSXYZ and PCSLAB) in order to provide the unambiguous colour specification required (see 
Annex D for further information). The device dependent spaces above are only representative and other 
device dependent colour spaces may be used without needing to update the profile format specification or the 
software that uses it. Such spaces are specified in this 
 as xCLR (where x is 2 to 15, see 
Table 19). 
ICC specification
A.2 Colour measurement parameters 
The default measurement parameters for the PCS, and all other colour spaces defined in this ICC 
specification, are based on ISO 13655. 
NOTE 
ISO 13655 requires that reflectance measurements be made using a 0°:45° or 45°:0° measurement geometry 
and that tristimulus values be calculated for a standard illuminant of D50 using the 1931 CIE standard colorimetric 
observer. 
The only deviation from that specification is that all tristimulus values are divided by 100 so that Y = 1 for the 
perfect diffuser (and for the media white point following calculation of media-relative values). It should be 
noted that ISO 13655 currently makes provision for either a black or white backing for making measurements 
for reflecting media. Many users of colour management systems prefer to use a white backing for this purpose. 
One of the first steps in profile building involves determining the colorimetry of a set of colours from some 
imaging test object or reproduction medium. The colorimetric values need to be corrected for flare, if the 
measurement conditions are such that they produce a level of flare different from that normally associated 
with high quality reflection measurements. Furthermore, if the illumination on the test object or reproduction 
medium differs from the reference illuminant (D50), it is necessary to apply a chromatic adaptation transform 
to the measured values. For the media-relative colorimetric intent, scaling to the media white point is then