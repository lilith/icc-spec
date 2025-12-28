# 0.5 Proﬁle Element Structure

The profile structure is defined as a header followed by a tag table followed by a
series of tagged elements that can be accessed randomly and individually. This
collection of tagged elements provides three levels of information for
developers: required data, optional data and private data. An element tag table
provides a table of contents for the tagging information in each individual
profile. This table includes a tag signature, the beginning address offset and size
of the data for each individual tagged element. Signatures in this specification
are defined as a four byte hexadecimal number. This tagging scheme allows
developers to read in the element tag table and then randomly access and load
into memory only the information necessary to their particular software
application. Since some instances of profiles can be quite large, this provides

Clause 0 : Introduction
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
significant savings in performance and memory. The detailed descriptions of the
tags, along with their intent, are included later in this specification.
The required tags provide the complete set of information necessary for
the default CMM to translate color information between the profile connection
space and the native device space. Each profile class determines which
combination of tags is required. For example, a multi-dimensional lookup table
is required for output devices, but not for display devices.
        In addition to the required tags for each device profile, a number of
optional tags are defined that can be used for enhanced color transformations.
Examples of these tags include PostScript Level 2 support, calibration support,
and others. In the case of required and optional tags, all of the signatures, an
algorithmic description, and intent are registered with the International Color
Consortium.
        Private data tags allow CMM developers to add proprietary value to
their profiles. By registering just the tag signature and tag type signature,
developers are assured of maintaining their proprietary advantages while
maintaining compatibility with the industry standard. However, the overall
philosophy of this format is to maintain an open, cross-platform standard,
therefore the use of private tags should be kept to an absolute minimum.