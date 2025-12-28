# 6.5.12 profileSequenceDescType

File Format for Color Profiles
© 2001 ICC
– 53 –
Spec ICC.1:2001-04
The namedColorType should no longer be used. 
6.5.12  profileSequenceDescType
This type is an array of structures, each of which contains information from the header fields and tags from
the original profiles which were combined to create the final profile. The order of the structures is the order
Table 57 — namedColor2Type encoding
Byte Offset
Content
Encoded as...
0..3
‘ncl2’ (6E636C32h) type signature
4..7
reserved, must be set to 0
8..11
vendor specific flag (least-significant 16 bits 
reserved for ICC use)
12..15
count of named colors
uInt32Number
16..19
number of device coordinates for each named 
color
uInt32Number
20..51
prefix for each color name (32-byte field includ-
ing null termination) 
7-bit ASCII
52..83
suffix for each color name (32-byte field includ-
ing null termination) 
7-bit ASCII
84..115
first color root name (32-byte field including null 
termination) 
7-bit ASCII
116..121
first named color’s PCS coordinates.   The 
encoding is the same as the encodings for the 
PCS color spaces as described in Annex A.  
Only 16-bit L*a*b* and XYZ are allowed.  The 
number of coordinates is consistent with the 
header’s PCS.
uInt16Number[]
122..y
first named color’s device coordinates.  For 
each coordinate, 0000h represents the mini-
mum value for the device coordinate and 
FFFFh represents the maximum value for the 
device coordinate.  The number of coordinates 
is given by the "number of device coordinates" 
field.  If the "number of device coordinates" field 
is 0, this field is not given.
uInt16Number[]
y+1..z
if count > 1 the remaining  count-1 colors are 
described in a manner consistent with the first 
named color.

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