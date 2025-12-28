# 12.2.1.1 General

Structure Type Identifier: 'brdf' (62726466h). 
The brdfTransformStructure defines information used to transform device values to BRDF parameters 
that can be used to simulate colour appearance under various viewing/illumination geometries. 
Table 128 shows publically defined element sub‐tag members of a brdfStructure. Descriptions for each 
sub‐tag member can be found in 12.2.1.2. 
Table 128 — brdfTransformStructure element sub‐tags 
Id 
Signature 
Description 
Sub‐tag type 
Use 
brdfTypeMbr 
'type' 
(74797065h) 
Type of BRDF colour 
– ‘mono’ or ‘colr’ 
(see 12.2.1.2.1) 
signature 
Required 
brdfFunctionMbr 
'func' 
(66756e63h) 
BRDF function 
signature (see 
12.2.1.2.2) 
signature 
Required 
brdfParamsPerChannel
Mbr 
'nump' 
(6e756d70h) 
Number of BRDF 
parameters stored 
per output channel 
in xform (see 
12.2.1.2.3) 
uInt16Number 
Required 
brdfTransformMbr 
'xfrm' 
(7866726dh) 
The transform (see 
12.2.1.2.4) 
multiProcessElement 
Required 
12.2.1.2 brdfTransformStructure sub‐tag member elements 
12.2.1.2.1 brdfTypeMbr 
Tag element signature: 'type' (74797065h). 
Permitted tag element types: signature. 
Element usage: required. 
The brdfTransformStructure brdfTypeMbr element defines the type of BRDF transform. 
If the brdfTypeMbr sub‐tag contains the signature ‘mono’ (6d6f6e6fh) then the brdfTransform sub‐tag 
shall be assumed to define output BRDF parameters using only a single channel of data. The total number 
of parameters shall be defined by the value stored in the paramsPerChannel sub‐tag element. 
If the brdfTypeMbr sub‐tag contains the signature ‘colr’ (636f6c72h) then the brdfTransform sub‐tag  
shall  be  assumed  to define  output  BRDF  parameters  for  each  channel defined by the associated PCS

elements in the header. The total number of parameters for each output entry shall be defined as the 
number of PCS channels multiplied by the value stored in the paramsPerChannel sub‐tag element. 
12.2.1.2.2 brdfFunctionMbr 
Tag element signature: 'func' (66756e63h). 
Permitted tag element types: signature. 
Element usage: required. 
The brdfTransformStructure brdfFunctionMbr element shall contain a signature representing the BRDF 
function to be used. Table 129 shows the signatures and function types that are defined. Additional BRDF 
function signatures may be registered at the ICC signature registry at http://www.color.org (see 
Clause 5). 
Table 129 — brdfTransformStructure brdfTypeMbr signatures 
Signature 
Description 
Implied number 
of parameters 
‘BPh0‘ (42506830h) 
Blinn‐Phong with monochrome parameters 

‘BPh1’ (42506831h) 
Blinn‐Phong with full colour parameters 

‘CT10’ (43543130h) 
Cook‐Torrance with 1 lobe and monochrome parameters 

‘CT20’ (43543230h) 
Cook‐Torrance with 2 lobes and monochrome parameters 

‘CT30’ (43543330h) 
Cook‐Torrance with 3 lobes and monochrome parameters 

‘CT11’ (43543131h) 
Cook‐Torrance with 1 lobe and full colour parameters 

‘CT21’ (43543231h) 
Cook‐Torrance with 2 lobes and full colour parameters 

‘CT31’ (43543331h) 
Cook‐Torrance with 3 lobes and full colour parameters 

‘War0’ (57617230h) 
Ward with monochrome parameters 

‘War1’ (57617231h) 
Ward with full colour parameters 

‘La10’ (4c613130h) 
Lafortune with 1 lobe and monochrome parameters? 

‘La20’ (4c613230h) 
Lafortune with 2 lobes and monochrome parameters? 

‘La30’ (4c613330h) 
Lafortune with 3 lobes and monochrome parameters? 

‘La11’ (4c613131h) 
Lafortune with 1 lobe and chromatic parameters? 

‘La21’ (4c613231h) 
Lafortune with 2 lobes and chromatic parameters? 

‘La31’ (4c613331h) 
Lafortune with 3 lobes and chromatic parameters? 

The lighting equation used by the Blinn‐Phong reflectance model is as shown in Formula (55): 












,
,
lights
n
P
d
m
m d
s
m
m s
m
I
k
L
N i
k
N H
i
 
(55) 
where 
  
im,d 
is the intensity of the diffuse component of light in normalised digital  counts; 
  
im,s 
is the intensity of the specular component of light in normalised digital  counts; 
  
m
L  is the direction vector from the light to the location on the surface;

N  is the normal for the location on the surface; 
  
m
H
 is the direction vector midway between L and the viewpoint vector V; 
  
IP 
is the total light reflected from the surface of the object towards the viewer in normalised 
digital counts. 
The following are the Blinn‐Phong parameters that specify the material: 
  
kd is the diffuse reflection constant for the material; 
  
ks 
is the specular reflection constant for the material; 
  
n 
is the shininess constant for the material. 
For the full colour Blinn‐Phong function the three parameters shall be kd, ks, and n. The order of the 
parameters in the transform shall be: 
kd, ks, n. 
The monochrome function combines the output of the absolute transform with three parameters to 
compute the Blinn‐Phong parameters kd and ks, as shown in Formulae (56) and (57). 
kd = IdB 
(56) 
ks = lsB + Igs 
(57) 
where 
  
B 
is the output of the absolute transform; 
  
ld 
is the diffuse scaling factor; 
  
ls 
is the specular scaling factor; 
  
lgs is a global specular component. 
The order of the four parameters in the transform shall be ld, ls, lgs, n. 
The documentation for the Blinn‐Phong reflectance model can be found in James F. Blinn, ‘Models of light 
reflection for computer synthesized pictures’. Proc. 4th annual conference on computer graphics and 
interactive techniques, 1977, pp. 192–198. 
The lighting equation used by the Cook‐Torrance reflectance model is as shown in Formulae (58) to (60): 










,
lights
P
m
d
m
s
s m
m
I
i
k
L
N
k
 
(58) 
where 







,
m
m m
s m
m
F
D G
N L
N V  
and: 




























min l,
,
m
m
m
m
m
N H
N V
N Hm
N L
G
V H
V H
 
(59)











tan

cos
m
m
m
m
D
e
m
 
(60) 
where 
  
im 
is the average incident light intensity, in normalised digital counts; 
  
Lm 
is the direction vector from the light to the location on the surface; 
 
Fm 
is the Fresnel term for the material; 
  
N 
is the normal for the location on the surface; 
  
Hm 
is the direction vector midway between L and the viewpoint vector V; 
  
V 
is the viewpoint vector; 
  
α 
is the angle between N and H. 
Fm describes how light is reflected from each smooth microfacet, and can be obtained from the Fresnel 
equations. The parameters to the Fresnel Equations are index of refraction (n), extinction coefficient (k), 
and angle of illumination. 
The parameters for the Cook‐Torrance model are summarized thus: 
  
kd 
is the diffuse reflection constant for the material; 
  
ks 
is the specular reflection constant for the material; 
  
m 
is the rms slope; 
  
n 
is the index of refraction; 
  
k 
is the extinction coefficient (or attenuation coefficient) in m‐1. 
The order of the parameters in the transform for the full colour function shall be kd, ks, m, n, k. 
The monochrome function combines the output of the absolute transform with three parameters to 
compute the Cook‐Torrance parameters kd and ks, as shown in Formulae (61) and (62): 
kd = ldB 
(61) 
ks = lsB + lgs 
(62) 
The order of the parameters for the monochrome single lobe Cook‐Torrance function shall be ld, ls, lgs, m, 
n, k. 
For multi‐lobe versions of the function D is defined according to Formula (63): 



j
j
j
D
w D m
 
(63) 
where 
  
mj is the rms slope for the jth lobe; 
  
wj is the weighting for the lobe.

The parameters for the full colour two lobed Cook‐Torrance function shall be present in the following 
order: kd, ks, m1, w1, m2, w2, n, k. 
The parameters for the monochrome two lobed Cook‐Torrance function shall be present in the following 
order: ld, ls, lgs, m1, w1, m2, w2, n, k. 
The parameters for the full colour three lobed Cook‐Torrance function shall be present in the following 
order: kd, ks, m1, w1, m2, w2, m3, w3, n, k. 
The parameters for the monochrome three lobed Cook‐Torrance function shall be present in the 
following order: ld, ls, lgs, m1, w1, m2, w2, m3, w3, n, k. 
Documentation for the Cook‐Torrance model can be found in R. Cook and K. Torrance, ‘A reflectance 
model for computer graphics’ http://inst.eecs.berkeley.edu/~cs283/sp13/lectures/cookpaper.pdf. 
Computer Graphics (SIGGRAPH '81 Proceedings), Vol. 15, No. 3, July 1981, pp. 301–316. 
The lighting equation used by the isotropic Ward reflectance model is as shown in Formulae (64): 










,
lights
P
m
d
m
s
s m
m
I
i
k
L
N
k
 
(64) 
where 
  

















































,

exp

m
m
x
x
s m
x
y
m
m
m
H
X
H
Y
N L
H
N
N L
N R
; 
  
Rm 
is the vector of light reflection for light m; 
  
X and Y are orthogonal vectors in the normal plane which specify anisotropic directions. 
The parameters αx and αy control the shininess in two dimensions. When these parameters are not equal 
the Ward model is anisotropic and when they are equal the model is isotropic. 
The parameters for the full colour Ward function shall be present in the following order: kd, ks, αx, αy. 
The monochrome function combines the output of the absolute transform with three parameters to 
compute the Ward parameters kd and ks as shown in Formulae (65) and (66): 
kd = ldB 
(65) 
ks = lsB + lgs 
(66) 
The order of the parameters for the monochrome Ward function shall be: ld, ls, lgs, m, n, k. 
Documentation for the Ward model can be found in G. Ward, ‘Measuring and Modeling Anisotropic 
Reflection.’ Computer Graphics, Vol. 26, No. 2, July 1992, pp. 265–272. 
The lighting equation used by the Lafortune BRDF model is as shown in Formula (67): 










,
lights
p
m
d
m
s m
m
I
i
k
L
N
 
(67) 
where

















,
,
,
,
,
,
,
lobes
in
s m
x i
x m x
y i
y m y
z i
z m z
i
C
C
C
; 
  
Lm = [μx,m, μy,m, μz,m]; 
  
νx, νy and νz are the components of the viewing vector V in the x, y and z dimensions, respectively. 
The monochrome function combines the output of the absolute transform with three parameters to 
compute the Lafortune parameters kd and Cx,Cy, and Cz, as shown in Formulae (68) to (71): 
kd = ldB 
(68) 


,
, ,
, ,
x i
s x i
gs x i
C
l
B l
 
(69) 


,
, ,
, ,
y i
s y i
gs y i
C
l
B l
 
(70) 


,
, ,
, ,
z i
s z i
gs z i
C
l
B l
 
(71) 
The parameters for the full colour single lobe Lafortune function shall be present in the following order: 
Kd, Cx, Cy, Cz, n. 
The parameters for the full colour single lobe Lafortune function shall be present in the following order: 
Kd, ld, ls,x, ls,y, ls,z, lgs,x, lgs,y, lgs,z, n. 
The parameters for the full colour two lobe Lafortune function shall be present in the following order: Kd, 
Cx,1, Cy,1, Cz,1, n,1, Cx,2, Cy,2, Cz,2, n,2. 
The parameters for the full colour two lobe Lafortune function shall be present in the following order: Kd 
,ld, ls,x,1, ls,y,1, ls,z,1, lgs,x,1, lgs,y,1, lgs,z,1, n1, ls,x,2, ls,y,2, ls,z,2, lgs,x,2, lgs,y,2, lgs,z,2, n2. 
The parameters for the full colour three lobe Lafortune function shall be present in the following order: 
Kd, Cx,1, Cy,1, Cz,1, n,1, Cx,2, Cy,2, Cz,2, n,2, Cx,3, Cy,3, Cz,3, n,3. 
The parameters for the full colour three lobe Lafortune function shall be present in the following order: 
Kd, ld, ls,x,1, ls,y,1, ls,z,1, lgs,x,1, lgs,y,1, lgs,z,1, n1, ls,x,2, ls,y,2, ls,z,2, lgs,x,2, lgs,y,2, lgs,z,2, n2, ls,x,3, ls,y,2, ls,z,3, lgs,x,3, lgs,y,3, lgs,z,3, n3. 
Documentation for the Lafortune model can be found in Eric P. F. Lafortune, Sing‐Choong Foo, Kenneth 
E. Torrance and Donald P. Greenberg, ‘Non‐linear approximation of reflectance functions.’ SIGGRAPH 97 
Conference Proceedings, Annual Conference Series, pp. 117–126. 
The value in the brdfParamsPerChannel sub‐tag shall be greater than or equal to the number of 
parameters needed by the BRDF. 
12.2.1.2.3 brdfParamsPerChannelMbr 
Tag element signature: 'nprm' (6e70726dh). 
Permitted tag element types: uInt16Number. 
Element usage: required. 
The brdfTransformStructure brdfParamsPerChannelMbr element shall contain an integer specifying the 
number of parameters that are stored for each output channel. This integer shall match the implied 
number of parameters indicated in Table 129.

12.2.1.2.4 brdfTransformMbr 
Tag element signature: 'xfrm' (7866726dh). 
Permitted tag element type: multiProcessElementsType. 
Element usage: required. 
The brdfTransformStructure brdfTransformMbr element shall contain a multiProcessElementsType 
subtag that provides a transform from device values to BRDF parameters for each output channel. If the 
brdfTransformStructure brdfTypeMbr element contains the ‘mono’ signature then the transform element 
shall provide only a single set of BRDF parameters representing the reflectance properties of the material. 
Otherwise the transform element shall provide a set of BRDF parameters for each channel in the 
associated PCS with the brdfTransformStructure tag. 
12.2.2 colorantInfoStructure