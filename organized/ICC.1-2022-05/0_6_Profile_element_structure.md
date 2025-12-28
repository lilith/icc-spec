# 0.6 Profile element structure

The profile structure is defined as a header followed by a tag table followed by a series of tagged elements that 
can be accessed randomly and individually. This collection of tagged elements provides three levels of 
information for developers: required data, optional data and private data. An element tag table provides a table 
of contents for the tagging information in each individual profile. This table includes a tag signature, the 
beginning address offset and size of the data for each individual tagged element. Signatures in this document 
are defined as a 4-byte hexadecimal number. This tagging scheme allows developers to read in the element 
tag table and then randomly access and load into memory only the information necessary to their particular 
software application. Since some instances of profiles can be quite large, this provides significant savings in 
performance and memory. The detailed descriptions of the tags, along with their intent, are included later in this 
document. 
The required tags provide the complete set of information necessary for the CMM to translate colour information 
between the PCS and the data colour encoding. Each profile class determines which combination of tags is 
required. 
In addition to the required tags for each colour profile, a number of optional tags are defined that can be used 
for enhanced capabilities. In the case of required and optional tags, all of the signatures, an algorithmic 
description (where appropriate), and intent are registered with the International Color Consortium. Private data 
tags allow CMM developers to add proprietary value to their profiles. By registering just the tag signature and 
tag type signature, developers are assured of maintaining their proprietary advantages while maintaining 
compatibility with this document. However, since the overall philosophy of this format is to maintain an open, 
cross-platform standard, developers are encouraged to keep the use of private tags to an absolute minimum.