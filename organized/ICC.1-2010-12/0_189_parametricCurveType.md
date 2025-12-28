# 0.189 parametricCurveType 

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

The order of the parameters in the tag data, Table 64, follows the left-to-right order of the parameters in 
Table 65. 
The domain and range of each function shall be [0,0 1,0]. Any function value outside the range shall be 
clipped to the range of the function. When unsigned integer data is supplied as input, it shall be converted to 
the domain by dividing it by a factor of (2N)−1, where N is the number of bits used to represent the input data. 
When unsigned integer data is required as output, it shall be converted from the range by multiplying it by a 
factor of (2M)−1, where M is the number of bits used to represent the output data. 
If the input is PCSXYZ, the PCSXYZ X, Y, or Z value 1+ (32 767/32 768) shall be mapped to the function input 
value 1,0. If the output is PCSXYZ, the function output value 1,0 shall be mapped to the PCSXYZ X, Y, or Z 
value 1+(32 767/32 768). 
NOTE  
The parameters selected for a parametric curve can result in complex or undefined values for the input range 
used. This can occur, for example, if d < −b/a. In such cases the behaviour of the curve is undefined. 
10.17 profileSequenceDescType 
This type is an array of structures, each of which contains information from the header fields and tags from the 
original profiles which were combined to create the final profile. The order of the structures is the order in 
which the profiles were combined and includes a structure for the final profile. This provides a description of 
the profile sequence from source to destination, typically used with the DeviceLink profile. 
When used the byte assignment and structure shall be as given in Table 66. 
Table 66 — profileSequenceDescType structure 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

‘pseq’ (70736571h) type signature 
4 to 7 

Reserved, shall be set to 0 
8 to 11 

Count value specifying number of description structures in the array 
12 to end 
Variable 
Count profile description structures, see Table 67 
 
Each profile description structure has the format shown in Table 67. 
Table 67 — Profile description structure 
Byte 
position 
Field length 
bytes 
Content 
0 to 3 

Device manufacturer signature (from corresponding profile’s header) 
4 to 7 

Device model signature (from corresponding profile’s header) 
8 to 15 

Device attributes (from corresponding profile’s header) 
16 to 19 

Device technology information such as CRT, dye sublimation, etc. (corresponding to 
profile’s technology signature) 
20 to m 
Variable 
Displayable description of device manufacturer (profile’s deviceMfgDescTag) 
m+1 to n 
Variable 
Displayable description of device model (profile’s deviceModelDescTag) 
 
If the deviceMfgDescTag and/or deviceModelDescTag is not present in a component profile, then a 
“placeholder” tag should be inserted. This tag should have a 0 in the number of names field in the 
multiLocalizedUnicodeType structure with no name record or strings.