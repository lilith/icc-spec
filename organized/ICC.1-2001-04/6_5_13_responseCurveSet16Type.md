# 6.5.13 responseCurveSet16Type

File Format for Color Profiles
© 2001 ICC
– 54 –
Spec ICC.1:2001-04
in which the profiles were combined and includes a structure for the final profile. This provides a descrip-
tion of the profile sequence from source to destination, typically used with the DeviceLink profile.
Each profile description structure has the format:
If the deviceMfgDescTag and/or deviceModelDescTag is not present in a component profile, then a “place-
holder” tag should be inserted. This tag should have a 1 in the ASCII count field and a terminating null in
the ASCII invariant profile description and zeros in the UniCode and ScriptCode count and code fields.
Also note that the entire tag, including the tag type, should be stored.
If the technologyTag is not present, bytes 16..19 should be 00000000h.
6.5.13  responseCurveSet16Type
ICC profiles for display and output devices will produce the desired color only while the device has a partic-
ular relationship between normalized device codes and physical colorant amount (the reference
response).  If the response of the device changes (the current response), the profile will no longer produce
the correct result. In many cases it is impractical to produce a new profile for the current response, but the
change can be compensated for by modifying the single channel device codes.
The purpose of this tag type is to provide a mechanism to relate physical colorant amounts with the nor-
malized device codes produced by lut8Type or lut16Type tags so that corrections can be made for varia-
tion in the device without having to produce a new profile.  The mechanism can be used by applications to
allow users with relatively inexpensive and readily available instrumentation to apply corrections to individ-
ual output color channels in order to achieve consistent results.
Table 58 — profileSequenceDescType structure
Byte 
Offset
Content
0..3
‘pseq’ (70736571h) type signature
4..7
reserved, must be set to 0
8..11
count value specifying number of description structures in the array
12..end
count profile description structures
Table 59 — Profile Description structure
Byte 
Offset
Content
0..3
Device manufacturer signature (from corresponding profile’s header)
4..7
Device model signature (from corresponding profile’s header)
8..15
Device attributes (from corresponding profile’s header)
16..19
Device technology information such as CRT, Dye Sublimation, etc. (correspond-
ing profile’s technology signature)
20..m
displayable description of device manufacturer (corresponding profile’s 
deviceMfgDescTag)
m+1..n
displayable description of device model (corresponding profile’s 
deviceModelDescTag)

File Format for Color Profiles
© 2001 ICC
– 55 –
Spec ICC.1:2001-04
Two pieces of information are necessary for this compensation: the reference response and the current
response.  This tag type provides a mechanism that allows applications that create profiles to specify the
reference response.  The way in which applications determine and make use of the current response is not
specified at this time.
The measurements are of the standard variety used in the photographic, graphic arts, and television indus-
tries for process control.  The measurements are intended to represent colorant amounts and so different
measurement techniques are appropriate for different device types.
It is the job of the profile creator to provide reference response data in as many measurement units as
practical and appropriate so that applications may select the same units that are measured by the user’s
instrument. Since it is not possible in general to translate between measurement units, and since most
instruments only measure in one unit, providing a wide range of measurement units is vital. The profile
originator must decide which measurement units are appropriate for the device.
Here are some examples of suitable measurement units: For process colors, density should be reported.
Red-filter density should be reported for the cyan channel, green-filter for the magenta channel, blue-filter
for the yellow channel, and visual for the black channel.  For other colorants, such as Spot colors or Hi-Fi
colors, it is the responsibility of the profile creator to select the appropriate units of measure for the system
being profiled. Several different density standards are used around the world, so it is important that profile
creators report in as many different density units as possible. Examples of suitable density measurements
are: Status T, Status E, Status I and DIN.
This structure relates normalized device codes that would result from a lut16Type tag with density mea-
surements of the resulting colorant amount. Normalized device codes resulting from a lut8Type tag should
first be multiplied by 257 (101h).
For those fields that have been structured in arrays of channel data, the channels are ordered as specified
for the appropriate color space in Table 48.
Table 60 — responseCurveSet16Type structure
Byte Offset
Content
Encoded as...
0..3
‘rcs2’ (72637332h) [response curve set 
with 2-byte precision] type signature
4..7
reserved, must be set to 0
8..9
number of channels
uInt16Number
10..11
count of measurement types
uInt16Number
12..m
count relative offsets from byte 0 of this 
structure. Each will point to the response 
data for the measurement unit.
uInt32Number[]
m+1..n
count response curve structures
see below

File Format for Color Profiles
© 2001 ICC
– 56 –
Spec ICC.1:2001-04
Each response curve structure has the format:
Note: The XYZ values are CIE XYZ tristimulus values as described in 5.3.10. The response arrays must be
ordered with normalized device code elements increasing.
The measurement unit is encoded as follows:
Table 61 — Curve structure
Byte Offset
Content
Encoded as...
0..3
measurement unit signature
see below
4..m
number of measurements for each 
channel:
  4 = count of chan. 1 measurements,
  8 = count of chan. 2 measurements,
  m-3 = count of final channel measure-
ments
uInt32Number[]
m+1..n
number-of-channels measurements of 
patch with the maximum colorant value
XYZNumber[]
n+1..p
number-of-channels response arrays. Each 
array contains number-of-measurements 
response16Numbers appropriate to the 
channel
response16Number[]
Table 62 — Curve measurement encodings
Measurement Unit
Signature
Hex Encoding
Status A: ANSI PH2.18 densitometer response. This is 
the accepted standard for reflection densitometers for 
measuring photographic color prints.
‘StaA’
53746141h
Status E: A densitometer response which is the 
accepted standard in Europe for color reflection densi-
tometers.
‘StaE’
53746145h
Status I: A densitometer response commonly referred 
to as narrow band or interference-type response.
‘StaI’
53746149h
Status T: Wide band color reflection densitometer 
response which is the accepted standard in the United 
States for color reflection densitometers.
‘StaT’
53746154h
Status M: Standard densitometer response for 
measuring negatives.
‘StaM’
5374614Dh
DIN: Measurement according to DIN standard with no 
polarising filter.
‘DN  ’
444E2020h
DIN with Polarising Filter
‘DN P’
444E2050h
Narrow band DIN
‘DNN ’
444E4E20h
Narrow band DIN with Polarising filter
‘DNNP’
444E4E50h

File Format for Color Profiles
© 2001 ICC
– 57 –
Spec ICC.1:2001-04
6.5.14  s15Fixed16ArrayType
This type represents an array of generic 4-byte/32-bit fixed point quantity. The number of values is deter-
mined from the size of the tag.
6.5.15  screeningType
The screeningType describes various screening parameters including screen frequency, screening angle,
and spot shape.
Screening flag encoding is such that:
Table 63 — s16Fixed16ArrayType encoding
Byte 
Offset
Content
0..3
‘sf32’ (73663332h) type signature
4..7
reserved, must be set to 0
8..end
an array of s15Fixed16Number values
Table 64 — screeningType structure
Byte 
Offset
Content
Encoded as...
0..3
‘scrn’ (7363726Eh) type signature
4..7
reserved, must be set to 0
8..11
screening flag
see below
12..15
number of channels
16..19
channel #1 frequency
s15Fixed16Number
20..23
channel #1 screen angle (degrees)
s15Fixed16Number
24..27
channel #1 spot shape
see below
28..end
frequency, screen angle, and spot shape for addi-
tional channels
Table 65 — Screening flag encodings
Attribute
Bit Position
Use Printer Default Screens (true is 1)

Frequency units in Lines/Inch (value 1) or Lines/cm 
(value 0)