# 0.188 namedColor2Type 

For both the ‘bACS’ and ‘eACS’ element types the number of input channels (p) shall be the same as the 
number of output channels (q). 
10.15 namedColor2Type 
The namedColor2Type is a count value and array of structures that provide colour coordinates for 7-bit ASCII 
colour names. For each named colour, a PCS and optional device representation of the colour are given. Both 
representations are 16-bit values and PCS values shall be relative colorimetric. The device representation 
corresponds to the header’s “data colour space” field. This representation should be consistent with the 
“number of device coordinates” field in the namedColor2Type. If this field is 0, device coordinates are not 
provided. The PCS representation corresponds to the header’s PCS field. The PCS representation is always 
provided. Colour names are fixed-length, 32-byte fields including null termination. In order to maintain 
maximum portability, it is strongly recommended that special characters of the 7-bit ASCII set not be used. 
When used the byte assignment and encoding shall be as given in Table 63. 
Table 63 — namedColor2Type encoding 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘ncl2’ (6E636C32h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Vendor specific flag (least-significant 16 bits reserved 
for ICC use) 
 
12 to 15 

Count of named colours (n) 
uInt32Number 
16 to 19 

Number of device coordinates (m) for each named 
colour 
uInt32Number 
20 to 51 

Prefix for each colour name (32-byte field including 
null termination) 
7-bit ASCII 
52 to 83 

Suffix for each colour name (32-byte field including 
null termination) 
7-bit ASCII 
84 to 115 

First colour root name (32-byte field including null 
termination) 
7-bit ASCII 
116 to 121 

First named colour’s PCS coordinates. The encoding 
is the same as the encodings for the PCS colour 
spaces as described in 6.3.4.2 and 10.8. Only 
PCSXYZ and legacy 16-bit PCSLAB encodings are 
permitted. PCS values shall be relative colorimetric. 
uInt16Number [3] 
122 to 121+(2m) 
2m  
First named colour’s device coordinates. For each 
coordinate, 0000h represents the minimum value for 
the device coordinate and FFFFh represents the 
maximum value for the device coordinate. The 
number of coordinates is given by the “number of 
device coordinates” field. If the “number of device 
coordinates” field is 0, this field is not given. 
uInt16Number [...] 
122+(2m) to end 
(n−1) (38+2m) 
If n > 1 the remaining n−1 colours are described in a 
manner consistent with the first named colour, see 
byte offsets 84 to 121+(2m). 
 
 
For colour values that are in PCSLAB, this tag uses the legacy 16-bit PCSLAB encoding defined in 10.8 
(Tables 39 and 40), not the 16-bit PCSLAB encoding that is defined in 6.3.4.2 (Tables 12 and 13). This 
encoding is retained for backwards compatibility with profile version 2. The PCSLAB L* values have a different 
encoding than the PCSLAB a* and PCSLAB b* values. The 16-bit PCSLAB L* encoding shall be as shown in 
Table 39 and the PCSLAB a* and PCSLAB b* 16-bit encoding shall be as shown in Table 40. Note that though

the 16-bit PCSLAB L* encoding can represent values slightly greater than 100,0, these are not valid PCSLAB 
L* values and they should not be used. The 16-bit PCSLAB a* and PCSLAB b* encoding can represent values 
slightly greater than 127,0 which are valid PCS values. 
To convert colour values from this tag's legacy 16-bit PCSLAB encoding to the 16-bit PCSLAB encoding 
defined in 6.3.4.2 (Tables 12 and 13), multiply all values with (65 535/65 280) (i.e. FFFFh/FF00h). Any colour 
values that are in the value range of legacy 16-bit PCSLAB, but not in the more recent 16-bit PCSLAB 
encoding, shall be clipped on a per-component basis. To convert colour values from the 16-bit PCSLAB 
encoding defined in 6.3.4.2 (Tables 12 and 13) to this tag's legacy 16-bit PCSLAB encoding, divide all values 
by (65 535/65 280). 
NOTE 
The parameters selected for a parametric curve can result in complex or undefined values for the input range 
used. This can occur for example if g ⇐ 0, a ⇐ 0 or d < −b/a In such cases, the behaviour of the curve is undefined. 
10.16 parametricCurveType 
The parametricCurveType describes a one-dimensional curve by specifying one of a predefined set of 
functions using the parameters. When used the byte assignment and encoding shall be as given in Table 64. 
Table 64 — parametricCurveType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

'para' 
(70617261h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Encoded value of the function type 
uInt16Number 
(see Table 65) 
10 to 11 

Reserved, shall be set to 0 
 
12 to end 
See Table 65 
One or more parameters (see Table 65) 
s15Fixed16Number [...] 
 
The encoding for the function type field and the parameters are shown in Table 65. 
Table 65 — parametricCurveType function type encoding 
Field length 
bytes 
Function type 
Encoded 
value 
Parameters 
Note 

g
Y
X
=
 
0000h 
g 
 

(
)
g
Y
aX
b
=
+
 
(
)
/
X
b a
−
W
 

Y =
 
(
)
/
X
b a
> −
 
0001h 
g a b 
CIE 122-1996 

(
)
g
Y
aX
b
c
=
+
+
 
(
)
/
X
b a
−
W
 
Y
c
=
 
(
)
/
X
b a
> −
 
0002h 
g a b c 
IEC 61966-3 

(
)
g
Y
aX
b
=
+
 
(
)
X
d
W
 
Y
cX
=
 
(
)
X
d
>
 
0003h 
g a b c d 
IEC 61966-2-1 
(sRGB) 

(
)
g
Y
aX
b
c
=
+
+
 
(
)
X
d
W
 
(
)
Y
cX
f
=
+
 
(
)
X
d
>
 
0004h 
g a b c d e f 
 
NOTE 
More functions can be added as necessary.