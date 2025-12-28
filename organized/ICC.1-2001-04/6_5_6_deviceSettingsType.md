# 6.5.6 deviceSettingsType

File Format for Color Profiles
© 2001 ICC
– 42 –
Spec ICC.1:2001-04
6.5.5  dateTimeType
This dateTimeType is a 12-byte value representation of the time and date. The actual values are encoded
as a dateTimeNumber described in 5.3.1.
6.5.6  deviceSettingsType
This type is an array of structures each of which contains platform-specific information about the settings of
the device for which this profile is valid.
Each platform entry structure has the following format:
Table 39 — dateTimeType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘dtim’ (6474696Dh) type signature
4..7
reserved, must be set to 0
8..19
date and time 
dateTimeNumber
Table 40 — deviceSettingsType encoding
Byte 
Offset
Content
Encoded as...
0..3
‘devs’ (64657673h) type signature
4..7
reserved, must be set to 0
8..11
count value specifying number of platform entry 
structures
uInt32Number
12..end
count platform entry structures
see below
Table 41 — Platform encoding
Byte 
Offset
Content
Encoded as...
0..3
platform ID signature (one of the Primary Platform 
signatures from Table 15)
4..7
size of this structure (including all of its substruc-
tures) in bytes
uInt32Number
8..11
count value specifying number of setting combina-
tions structures
uInt32Number
12..end
count setting combinations structures
see below

File Format for Color Profiles
© 2001 ICC
– 43 –
Spec ICC.1:2001-04
Each setting combinations structure has the following format:
Each setting structure has the following format:
Setting ID signatures are specific to the enclosing platform ID.  More settings can be added in the future by
the ICC.
The currently defined setting ID signatures and values for the ’MSFT’ (Microsoft) platform are encoded as
follows:
Table 42 — Device settings combinations structure
Byte 
Offset
Content
Encoded as...
0..3
size of this structure (including all of its substruc-
tures) in bytes
uInt32Number
4..7
count value specifying number of setting structures
uInt32Number
8..n
count setting structures
see below
Table 43 — Device settings setting structure
Byte 
Offset
Content
Encoded as...
0..3
setting ID signature
see below
4..7
size (in bytes) per setting value
uInt32Number
8..11
count value specifying number of setting values
uInt32Number
12..n
count setting values
see below
Table 44 — Device settings ID signatures
Setting
Signature
Hex
Encoding
Encoded as...
Resolution: X resolution (dpi) in 
the least-significant 32 bits, Y res-
olution (dpi) in the most-signifi-
cant 32 bits
‘rsln’
72736C6Eh
uInt64Number
(8 bytes per value)
Media type (see below)
‘mtyp’
6D747970h
uInt32Number
(4 bytes per value)
Halftone (see below)
‘hftn’
6866746Eh
uInt32Number
(4 bytes per value)

File Format for Color Profiles
© 2001 ICC
– 44 –
Spec ICC.1:2001-04
Media type values for the ‘MSFT’ (Microsoft) platform are defined as follows:
Halftone values for the ‘MSFT’ (Microsoft) platform are defined as follows:
6.5.7  lut16Type
This structure converts an input color into an output color using tables with 16-bit precision. This type con-
tains four processing elements: a 3 by 3 matrix (only used when the input color space is XYZ), a set of one
dimensional input lookup tables, a multidimensional lookup table, and a set of one dimensional output
tables. Data is processed using these elements via the following sequence: 
Table 45 — Device settings media type encoding
Media Type
Encoded 
Value
DMMEDIA_STANDARD (Standard paper)

DMMEDIA_TRANSPARENCY (Transpar-
ency)

DMMEDIA_GLOSSY (Glossy paper)

DMMEDIA_USER (Device-specific media are 
>= 256)

Table 46 — Device settings halftone encoding
Halftone
Encoded 
Value
DMDITHER_NONE (No dithering)

DMDITHER_COARSE (Dither with a coarse 
brush)

DMDITHER_FINE (Dither with a fine brush)

DMDITHER_LINEART (LineArt dithering)

DMDITHER_ERRORDIFFUSION (LineArt 
dithering)

DMDITHER_RESERVED6 (LineArt dithering)

DMDITHER_RESERVED7 (LineArt dithering)

DMDITHER_RESERVED8 (LineArt dithering)

DMDITHER_RESERVED9 (LineArt dithering)

DMDITHER_GRAYSCALE (Device does 
grayscaling)

DMDITHER_USER (Device-specific half-
tones are >= 256)