# 10.1 General

All tags, including private tags, shall have as their first four bytes a tag type signature to identify to profile 
readers what kind of data are contained within a tag. This encourages tag type reuse and allows profile 
parsers to reuse code when tags use common tag types. The second four bytes (4 to 7) are reserved for 
future expansion and shall be 0 in this document. The tag signature for all private tags and any tag type 
signature not defined in Clause 10 shall be registered with the ICC (see Clause 5) in order to prevent 
signature collisions.

One or more tag types are associated with each tag defined in 9.2. The tag type definitions in 10.2 specify 
the data structure that shall be used in creating the contents of the tag data element for each tag. 
All tag data elements, including those of private tags, shall have a tag type signature in bytes 0 to 3. Bytes 
4 to 7 are reserved for future expansion and shall be 0. 
Any private tag types used shall be registered with the ICC to prevent tag type signature collisions. 
NOTE 
An effort was made to make sure 1‐byte, 2‐byte and 4‐byte data lies on 1‐byte, 2‐byte and 4‐byte 
boundaries, respectively. To achieve this, extra spaces indicated with “reserved for padding” are included in some 
tag type definitions. 
Where not otherwise specified, value 0 is defined to imply “unknown value” for all enumerated data 
structures. 
Where not otherwise specified, the least‐significant 16 bits of all 32‐bit flags in the type descriptions 
below are reserved for use by the ICC. 
In many of the tables shown in Clause 10 the following syntax is used in the encoding column for the 
various numeric types listed in 4.2: numeric type[X] where X represents the number of values in that 
position. Where [...] is used the number of values depends on the number of channels in the tag type or 
number of entries in a table.