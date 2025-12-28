# 0.211 Annex C ICC profiles and PostScript CSAs and CRDs

Annex C 
(informative) 
 
Relationship between ICC profiles and PostScript CSAs and CRDs 
C.1 General 
When ICC profiles are used to generate PostScript “color space arrays” (CSAs) or “color rendering 
dictionaries” (CRDs) it is useful to be able to identify the profile used to define the CSA or CRD. This can be 
achieved by adding the following keys to the CSA or CRD. This mechanism does not rely on comments, and 
enables a parser to obtain the original profile from outside the PostScript file. 
C.2 Profile identification keys for a PostScript CSA 
The following keys are recommended by Adobe Systems for inclusion in PostScript (and EPS) colorspace 
arrays: 
a) 
/CreationDate (string): Identifies the date and time at which the colorspace array was created or most 
recently modified. The value of this entry should be coordinated with the calibrationDateTimeTag attribute 
of any associated ICC profile, and its syntax should conform to this ICC specification and ASN.1 as 
defined in ISO/IEC 8824[1]. 
b) 
/RenderingIntent (name or string): Identifies the rendering intent that this colorspace array is designed 
to achieve. The options are: AbsoluteColorimetric, RelativeColorimetric, Saturation or Perceptual. 
c) 
/Description (string): 7-bit ASCII description string from the ICC profile ‘desc’ tag. 
d) 
/Copyright (string): 7-bit ASCII copyright string from the ICC profile ‘cprt’ tag. 
NOTE 
In profiles conforming to this 
 (ICC v4.0), the copyright and description strings are 
multi-lingual. Only the U.S. English string from the ICC Profile is present in the CSA/CRD. If the ICC Profile does not 
contain a U.S. English string, one can be computed from the first multilingual string. 
ICC specification
e) 
/ColorSpace (string): Data colour space field of the profile data from the ICC profile header. This should 
be the 4-character ASCII string representing the colour space signature (see 7.2.6). 
f) 
/ProfileID (hexadecimal string): This is the Profile ID of the ICC Profile. This should be encoded as 
hexadecimal data, enclosed in < and >. For profiles conforming to ICC.1:2004-10, Profile ID is generally 
present in the profile header. For those ICC profiles not containing a Profile ID, a Profile ID should be 
computed using the method described in 7.2.18.

EXAMPLE 
Colorspace Array (CSA) from Photoshop: 
 
[ /CIEBasedABC 
 
<< 
 
/CreationDate (19990603000000) 
 
/RenderingIntent (Perceptual) 
 
/Description (not Adobe RGB (1998)) 
 
/ColorSpace (RGB ) 
 
/Copyright (Copyright 1999 Adobe Systems Incorporated) 
 
/ProfileID <33BC7F1C156FA0D72F8F717AE5886BD4> 
 
/DecodeLMN [{2.1992 exp}bind {2.1992 exp}bind {2.1992 exp}bind] 
 
 
/MatrixLMN [0.3805 0.7083 0.9959 
 
0.1282 0.0593 0.7144 
 
0.4554 0.2324 0.0145] 
 
/WhitePoint [0.9642 1.0000 0.8249] 
 
>>  
] 
C.3 Profile identification keys for a PostScript CRD 
C.3.1 
The following keys are recommended for inclusion in PostScript CRDs by Adobe Systems Inc. in the 
PostScript Language Reference Manual. 
a) 
/CreationDate (string): Identifies the date and time at which the CRD was created or most recently 
modified. The value of this entry should be coordinated with the calibrationDateTimeTag attribute of any 
associated ICC profile, and its syntax should conform ASN.1, defined in ISO/IEC 8824-1[1]. 
b) 
/RenderingIntent (name or string): Identifies the rendering intent that this CRD is designed to achieve. 
The options are: AbsoluteColorimetric, RelativeColorimetric, Saturation or Perceptual. 
C.3.2 
The use of the following additional keys is also recommended in cases where it is important to 
establish a clear relationship between the CRD and the ICC profile from which it was derived. 
a) 
/Description (string): 7-bit ASCII description string from the ICC profile ‘desc’ tag. 
b) 
/Copyright (string): 7-bit ASCII copyright string from the ICC profile ‘cprt’ tag.  
NOTE 
In profiles conforming to this 
 (ICC v4.0), the copyright and description strings are 
multi-lingual. Only the U.S. English string from the ICC Profile is present in the CSA/CRD. If the ICC Profile does not 
contain a U.S. English string, one can be computed from the first multi-lingual string. 
ICC specification
c) 
/ColorSpace (string): Data colour space field of the profile data from the ICC profile header. This should 
be the 4-character ASCII string representing the colour space signature (see 7.2.6). 
d) 
/ProfileID (hexadecimal string): ASCII string representation of the hex-encoded Profile ID of the ICC 
Profile. For profiles conforming to this ICC specification (ICC v4.0), Profile ID is generally present in the 
profile header. For those ICC profiles not containing a Profile ID, a Profile ID should be computed using 
the method described in 7.2.18.

Annex D 
(informative) 
 
Profile connection space 
D.1 General considerations 
The information necessary to adequately define the PCS is contained in Clause 6 of this 
. 
While complete, this information may be difficult to interpret without the additional explanation and background 
material, along with examples and suggestions, contained in this annex. 
ICC specification
The concept of a PCS is a vital element in the ICC architecture. It allows the profile transforms for input, 
display, and output devices to be decoupled from each other so that they can be combined as needed. A 
well-defined PCS provides the common interface for the individual device profiles as illustrated in Figure D.1. 
It is the virtual destination for source transforms and the virtual source for destination transforms. If the source 
and destination transforms are based on the same PCS definition, even though they are created 
independently, they can be paired arbitrarily at run time by the colour-management engine and will yield 
consistent and predictable results when applied to colour values. 
 
Figure D.1 — PCS illustration 
The key to effective use of the profile specification is an unambiguous definition of the PCS including the 
reference medium. However, there is no reference medium definition that will yield optimal results for all 
possible colour-management scenarios involving all possible input media, all possible output media, and all 
possible market preferences. Where trade-offs are necessary, the preference has been to serve the needs of 
applications in graphic arts and desktop publishing. For this reason the perceptual intent reference medium 
definition is biased toward scenarios that result in output to reflection-print media such as offset lithography, 
off-press proofing systems, computer-driven printers of various kinds, and photographic paper. However, even 
with this bias, the perceptual intent reference medium can be used to provide good results in other 
applications such as video production, slide production, and presentation graphics. Furthermore, the 
colorimetric rendering intents are constructed without bias, to be equally applicable to all applications of colour 
management.