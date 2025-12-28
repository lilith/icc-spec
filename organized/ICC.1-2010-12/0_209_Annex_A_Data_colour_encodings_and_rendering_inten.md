# 0.209  Annex A Data colour encodings and rendering intents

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

performed to produce values appropriate for the PCS. For the perceptual intent, other factors such as the 
viewing conditions, differences in gamut between the actual and reference media, and user preferences also 
need to be considered by the profile builder. 
A PCS illuminant field is provided in the profile header, as defined in 7.2.16. The values contained in this field 
are the nCIEXYZ values of the PCS adopted white, which are equal to the nCIEXYZ values of CIE Illuminant 
D50 [X=0,964 2, Y=1,000 0, Z=0,824 9]. (Note that the PCS illuminant field should not be confused with the 
viewing conditions tag defined in viewingCondDescTag and viewingConditionsTag, see 9.2.48 and 9.2.49.) 
As described in 6.3, the PCS is based on media-relative colorimetry. This is in comparison to ICC-absolute 
colorimetry. In ICC-absolute colorimetry colours are represented in nCIEXYZ with respect to the PCS adopted 
white. In media-relative colorimetry, colours are represented in PCSXYZ with respect to the media white, e.g. 
unprinted paper for a printer profile. 
The actual media and viewing conditions used in practice will typically differ from the reference conditions. 
The profile specification defines tags which provide information about the actual white point of a given media 
or display and the viewing environment. These tags may be used by a CMM to provide functionality beyond 
that of the default. For example, an advanced CMM could use the tags to provide the option of no or partial 
chromatic adaptation, or to calculate colour appearance correlates for improved dynamic gamut mapping. Tag 
information can also be useful in choosing a profile appropriate for a specific use. 
A.3 PCS encodings 
There are many ways of encoding CIE colorimetry. The nCIEXYZ space represents a linear transformation of 
the average colour matching data, obtained by mixing red, green and blue lights to match all spectral colours, 
derived experimentally in the 1920s. The CIELAB space represents a transformation of the nCIEXYZ space 
into one that is more perceptually uniform. This uniformity allows colour errors to be approximately equally 
weighted throughout its domain. 
This 
 provides two methods in order to satisfy conflicting requirements for accuracy and 
storage space. These encodings, a PCSLAB encoding and a 16-bit per component PCSXYZ encoding, are 
described in 6.3.4. While supporting multiple encodings increases the complexity of colour management, it 
provides immense flexibility in addressing different user requirements such as colour accuracy and memory 
footprint.  
ICC specification
The relationship between PCSXYZ and PCSLAB is given by the set of equations defined in ISO 13655, but 
where the media white point (rather than the illuminant) is used as the relevant white point. Thus 
n
X
X
 is replaced by  
r
i
X
X  (or 
a
mw
X
X
) 
(A.1) 
n
Y
Y
 is replaced by  
r
i
Y
Y  (or 
a
mw
Y
Y
) 
(A.2) 
n
Z
Z
 is replaced by  
r
i
Z
Z  (or 
a
mw
Z
Z
) 
(A.3) 
where XaYaZa, XiYiZi, XmwYmwZmw and XrYrZr are as defined in 6.3.2. 
The equations are as follows: 
n
*

Y
L
f
Y
⎡
⎤
⎛
⎞
=
−
⎢
⎥
⎜
⎟
⎢
⎥
⎝
⎠
⎣
⎦
 
(A.4)

n
n
*

X
Y
a
f
f
X
Y
⎡
⎤
⎛
⎞
⎛
⎞
=
−
⎢
⎜
⎟
⎜
⎟
⎢
⎥
⎝
⎠
⎝
⎠
⎣
⎦
⎥ 
(A.5) 
n
n
*

Y
Z
b
f
f
Y
Z
⎡
⎤
⎛
⎞
⎛
⎞
=
−
⎢
⎥
⎜
⎟
⎜
⎟
⎢
⎥
⎝
⎠
⎝
⎠
⎣
⎦
 
(A.6) 

n
n

for
,

X
X
f
X
X
⎛
⎞
⎛
⎞
⎛
⎞
>
=
⎜
⎟
⎜
⎟
⎜
⎟
⎝
⎠
⎝
⎠
⎝
⎠
n
X
X
 
(A.7) 

n
n

for
,

Y
Y
f
Y
Y
⎛
⎞
⎛
⎞
⎛
⎞
>
=
⎜
⎟
⎜
⎟
⎜
⎟
⎝
⎠
⎝
⎠
⎝
⎠
n
Y
Y
 
(A.8) 

n
n

for
,

Z
Z
f
Z
Z
⎛
⎞
⎛
⎞
⎛
⎞
>
=
⎜
⎟
⎜
⎟
⎜
⎟
⎝
⎠
⎝
⎠
⎝
⎠
n
Z
Z
 
(A.9) 

n
n
n

for
,

X
X
X
f
X
X
X
⎛
⎞
⎛
⎞
⎛
⎞
⎛
⎞
=
×
+
⎜
⎟
⎜
⎟
⎜
⎟
⎜
⎟
⎝
⎠
⎝
⎠
⎝
⎠
⎝
⎠
 u 
 
(A.10) 

n
n
n

for
,

Y
Y
Y
f
Y
Y
Y
⎛
⎞
⎛
⎞
⎛
⎞
⎛
⎞
=
×
+
⎜
⎟
⎜
⎟
⎜
⎟
⎜
⎟
⎝
⎠
⎝
⎠
⎝
⎠
⎝
⎠
 u 

(A.11) 

n
n
n

for
,

Z
Z
Z
f
Z
Z
Z
⎛
⎞
⎛
⎞
⎛
⎞
⎛
⎞
=
×
+
⎜
⎟
⎜
⎟
⎜
⎟
⎜
⎟
⎝
⎠
⎝
⎠
⎝
⎠
⎝
⎠
 u 
 
(A.12) 
where X, Xn, Y, Yn, Z, Zn are as defined in ISO 13655. 
The PCS encodings do not represent a quantization of the connection space. The purpose of the encodings is 
to allow points within the space to be specified. Since the processing models benefit from interpolation 
between table entries, the interpolated AToB results should be used as the inputs to the BToA transforms. 
The AToB results should not be rounded to the nearest encoding value. 
A.4 External and internal conversions 
CMMs or other applications that use ICC tags to perform colour transformations typically need to perform two 
types of data processing in addition to table interpolation. First, because the colour values being processed 
(such as image pixels) may not match the native precision of an ICC tag (such as a lut16Type or lut8Type), it 
may be necessary to alter the precision of the input to (or results from) these transforms. Second, because 
there is more than one PCS encoding, it may be necessary to convert the output from a first transform before 
applying it to the input of a second transform. These two types of additional processing may be thought of as 
primarily affecting the external and internal interfaces of ICC processing, respectively. 
In the first (external) case, the appropriate conversion method is to multiply each colour value by 
(2M−1)/(2N−1), where N is the starting number of bits and M is the required number of bits. This converts a 
number with values from 0 to (2N−1) to a number with values from 0 to (2M−1). For example, to prepare an 
8-bit image value for input to a lut16Type tag the scale factor is (216−1)/(28−1) = (65 535,0)/(255,0) = 257,0. 
Note that the colours represented by the scaled numbers (be they device coordinates or values in some other 
colour space) are not intentionally altered by the change in precision. For example, if a particular image value 
represents a PCSLAB L* of 31,0, then the scaled value is also intended to represent a PCSLAB L* of 31,0.

However, a reduction in precision may force a small error. Additionally, if an integer value is required from the 
scaling operation, it should be obtained via rounding rather than truncation. 
In the second (internal) case, the appropriate conversion uses the equations specified in A.3 to convert 
between PCSXYZ and PCSLAB.

Annex B 
(informative) 
 
Embedding profiles 
B.1 General 
This annex gives guidelines for embedding device profiles within EPS, TIFF, JFIF, and GIF image files. All 
profiles except Abstract and DeviceLink profiles can be embedded. The complete profile should be embedded 
with all tags intact and unchanged. 
NOTE 
Other file formats, such as ISO 15444-2 [4] and proprietary file formats such as PSD, specify the embedding of 
ICC profiles. The embedding guidelines given in this annex are for file formats that do not specifically define how they are 
to be embedded. File formats that support embedding of ICC profiles are given on www.color.org. 
B.2 Embedding ICC profiles in EPS files 
The two places within EPS files that embedding ICC profiles are appropriate are when associated with a 
screen preview and when associated with the page description. Embedding ICC profiles within a screen 
preview is necessary so that applications using this screen preview to display a representation of the EPS 
page description can do so with accurate colours. Embedding ICC profiles within a page description is 
necessary so that sophisticated applications, such as OPI server software, can perform colour conversions 
along with image replacement. For general information concerning PostScript’s Document Structuring 
Conventions (DSC), the EPS file format, or specific PostScript operators, see the PostScript Language 
Reference Manual[11]. 
There are a variety of different methods of storing a screen preview within an EPS file depending on the 
intended environment. For cross platform applications with embedded ICC profiles, TIFF screen previews are 
recommended. The TIFF format has been extended to support the embedding of ICC profiles. ICC profiles 
can also be embedded in a platform specific manner.  
A given page description may use multiple distinct colour spaces. In such cases, colour conversions should be 
performed to a single colour space to associate with the screen preview. 
ICC profiles can also be embedded in the page description portion of an EPS file using 
the %%BeginICCProfile: / %%EndICCProfile comments. This convention is defined as follows. 
 
%%BeginICCProfile: <profileid> <numberof> [<type> [<bytesorlines>]] 
 
<profileid> ::= <text> (Profile ID) 
 
<numberof> ::= <int> (Lines or physical bytes) 
 
<type> ::= Hex | ASCII (Type of data) 
 
<bytesorlines> ::= Bytes | Lines (Read in bytes or lines) 
 
%%EndICCProfile (no keywords) 
These comments are designed to provide information about embedded ICC profiles. If the type argument is 
missing, ASCII data is assumed. ASCII refers to an ASCII base-85 representation of the data. If the 
bytesorlines argument is missing, <numberof> should be considered to indicate bytes of data. If 
<numberof> = −1, the number of bytes of data are unknown. In this case, to skip over the profile it is 
necessary to read data until the encountering the %%EndICCProfile comment. 
<profileID> provides the profile’s ID in order to synchronize it with PostScript’s setcolorspace and 
findcolorrendering operators and associated operands (see below). Note that <numberof> indicates the 
bytes of physical data, which vary from the bytes of virtual data in some cases. With hex, each byte of virtual