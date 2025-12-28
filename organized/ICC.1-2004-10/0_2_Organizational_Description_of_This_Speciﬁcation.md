# 0.2 Organizational Description of This Speciﬁcation

This specification is organized into a number of major clauses and annexes. Each
clause and subclause is numbered for easy reference. A brief introduction is
followed by a detailed summary of the issues involved in this document
including: International Color Consortium, device profiles, profile element
structure, enbedded profiles, registration authority, and color model arbitration.
Clause 1 described the scope of this specification.
Clause 2 provides the normative references for this specification.
Clause 3 described the conformance requirements for this specification.

Clause 0 : Introduction
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
Clause 4 provides general definitions used within this standard.
Clause 5 provides descriptions of notations, symbols and abbreviations
used in this specification.
Clause 6 describes the requirements of this specification. Sub-clause 6.1
'Header Description' describes the format header definition. Sub-clause 6.2 'Tag
Table Definition' describes the tag table. Sub-clause 6.3 'Device Profile
Requirements' provides a top level view of what tags are required for each type
of profile classification and a brief description of the algorithmic models
associated with these classes. Four additional color transformation formats are
also described: device link, color space conversion, abstract transformations, and
named color transforms. Sub-clause 6.4 'Tag Descriptions' is a detailed
algorithmic and intent description of all of the tagged elements described in the
previous clauses. Sub-clause 6.5 'Tag Type Definitions' provides a byte stream
definition of the structures that make up the tags in sub-clause 6.4.
Annex A : 'Color Spaces' describes the color spaces used in this
specification. Annex B : 'Embedding Profiles' provides the necessary details to
embed profiles into PICT, TIFF, and EPS files. Annex C : 'C Header File
Example' provides cross-platform ANSI-C compatible header file example for
each of the device profile and color transform formats. Annex D : 'PostScript
Level 2 Tags' provides a general description of the PostScript Level 2 tags used
in this specification. Annex E : 'Profile Connection Space Explanation' is a paper
describing details of the profile connection space.