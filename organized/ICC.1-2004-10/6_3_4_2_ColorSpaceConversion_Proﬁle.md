# 6.3.4.2 ColorSpaceConversion Proﬁle

This profile provides the relevant information to perform a color space
transformation between the non-device color spaces and the PCS. It does not
Tag Name
General Description
proﬁleDescriptionTag
Structure containing invariant and localizable ver-
sions of the proﬁle name for display
AToB0Tag
Actual transformation parameter structure (this is
an exclusive or) 8 or 16 bit data
proﬁleSequence-
DescTag
An array of descriptions of the proﬁle sequence
copyrightTag
7 bit ASCII proﬁle copyright information
TABLE 28.

Clause 6 : Requirements
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
represent any device model.
The AToB0Tag and BToA0Tag represent a model described in clause 6.5.4
'lut16Type' or clause 6.5.5 'lut8Type'. This tag provides the parameter data for an
algorithm that includes a 3x3 matrix, a set of non-interdependent per-channel
tone reproduction curves, a multidimensional lookup table and a set of non-
interdependent per-channel linearization curves. The algorithmic details of this
model and the intent of each tag is given later in clauses 6.5.4 'lut16Type' and
6.5.5 'lut8Type' that specify the general lookup table tag element structures.
For color transformation profiles, the device profile dependent fields are
set to zero if irrelevant.