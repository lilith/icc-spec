# 6.5 Colour encoding space profiles

This document provides a means of defining a colour encoding relative to a named reference encoding. 
Therefore it defines what the data are (not how they are transformed). The reference shall be a registered 
colour encoding in the ICC three‐component colour encoding registry. 
Because the transform is not defined by the profile, the CMM is responsible for determining what 
transform to use. 
The intent of ColorEncodingSpace profiles is to allow for profile files that have a minimum data structure 
that can be embedded in images with clear, concise and non‐redundant (canonical) information relative 
to a “named” reference provided to the CMM for determining the actual transforms to apply. 
Minimally, a ColorEncodingSpace profile shall have a header, a tag directory and a referenceNameTag 
(see 9.2.103) which defines the named reference encoding associated with the colour encoding space.  
 
 
Various modes of operation are defined for ColorEncodingSpace profiles in 8.7. Brief guidelines for 
transform determination by the CMM can be found in Annex J. 
NOTE 
It is envisioned that the set of required and optional named colour encoding spaces will be defined by 
ICSs external to this document.