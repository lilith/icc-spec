# 6.3.4.3 Abstract Proﬁle

This profile represents abstract transforms and does not represent any device
model. Color transformations using abstract profiles are performed from PCS to
PCS.
The AToB0Tag represents a PCS to PCS model described by the lut8Type
or lut16Types. This tag provides the parameter data for an algorithm that
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable ver-
sions of the proﬁle name for display
BToA0Tag
Inverse transformation parameter structure (this is
an exclusive or) 8 or 16 bit data
AToB0Tag
Actual transformation parameter structure (this is
an exclusive or) 8 or 16 bit data
mediaWhitePointTag
Media XYZ white point
copyrightTag
7 bit ASCII proﬁle copyright information
TABLE 29.
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable
versions of the proﬁle name for display
AToB0Tag
Actual transformation parameter structure (this is
an exclusive or) 8 or 16 bit data
mediaWhitePointTag
Media XYZ white point
copyrightTag
7 bit ASCII proﬁle copyright information
TABLE 30.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
includes a 3x3 matrix, a set of non-interdependent per-channel tone
reproduction curves, a multidimensional lookup table and a set of non-
interdependent per-channel linearization curves. The algorithmic details of this
model and the intent of each tag is given later in clauses 6.5.4 'lut16Type' and
6.5.5 'lut8Type' that specify the general lookup table tag element structures.