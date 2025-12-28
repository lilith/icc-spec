# 0.8 Redundant Data Arbitration

There are several methods of color rendering described in the following
structures that can function within a single CMM. If data for more than one
method are included in the same profile, the following selection algorithm
should be used by the software implementation: if an 8 bit or 16 bit lookup table
is present, it should be used; if a lookup table is not present (and not required),
the appropriate default modeling parameters are used.

Clause 1 : Scope
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2