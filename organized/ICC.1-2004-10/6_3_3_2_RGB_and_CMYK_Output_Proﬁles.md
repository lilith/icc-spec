# 6.3.3.2 RGB and CMYK Output Proﬁles

These tags represent a device model described in clause 6.5.5 'lut8Type' or
clause 6.5.4 'lut16Type'. The intent values described in these tags directly
correlate to the value of the rendering intent header flag of the source profile in
the color modeling session.
 Each of the first three intents are associated with a specific tag. The
fourth intent, absolute colorimetry, is obtained by modifying the relative
colorimetric intent tag based on the values which are in the
mediaWhitePointTag. It is permissible to reference the same tag for all of these
intents and to use the relative colorimetric intent tag when absolute colorimetry
is specified. This decision is left to the profile builder.
In essence, each of these tags provides the parameter data for an
algorithm that includes a 3x3 matrix, a set of non-interdependent per-channel
tone reproduction curves, a multidimensional lookup table and a set of non-
interdependent per-channel linearization curves. The algorithmic details of this
model and the intent of each tag is given later in clauses 6.5.4 'lut16Type' or 6.5.5
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable
versions of the proﬁle name for display
AToB0Tag
Device to PCS: 8 or 16 bit data: intent of 0
BToA0Tag
PCS to Device space: 8 or 16 bit data: intent of 0
gamutTag
Out of Gamut:   8 or 16 bit data
AToB1Tag
Device to PCS: 8 or 16 bit data: intent of 1
BToA1Tag
PCS to Device space: 8 or 16 bit data: intent of 1
AToB2Tag
Device to PCS: 8 or 16 bit data: intent of 2
BToA2Tag
PCS to Device space: 8 or 16 bit data: intent of 2
mediaWhitePointTag
Media XYZ white point
copyrightTag
7 bit ASCII proﬁle copyright information
TABLE 26.
Rendering Intent
Value
perceptual

relative colorimetric

saturation

absolute colorimetric

TABLE 27.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
'lut8Type' that specify the general lookup table tag element structures.