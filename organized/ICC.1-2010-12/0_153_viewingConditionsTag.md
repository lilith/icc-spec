# 0.153 viewingConditionsTag 

Table 29 — Technology signatures 
Technology 
Signature 
Hex encoding 
Film scanner 
‘fscn’ 
6673636Eh 
Digital camera 
‘dcam’ 
6463616Dh 
Reflective scanner 
‘rscn’ 
7273636Eh 
Ink jet printer 
‘ijet’ 
696A6574h 
Thermal wax printer 
‘twax’ 
74776178h 
Electrophotographic printer 
‘epho’ 
6570686Fh 
Electrostatic printer 
‘esta’ 
65737461h 
Dye sublimation printer 
‘dsub’ 
64737562h 
Photographic paper printer 
‘rpho’ 
7270686Fh 
Film writer 
‘fprn’ 
6670726Eh 
Video monitor 
‘vidm’ 
7669646Dh 
Video camera 
‘vidc’ 
76696463h 
Projection television 
‘pjtv’ 
706A7476h 
Cathode ray tube display 
‘CRT ’ 
43525420h 
Passive matrix display 
‘PMD ’ 
504D4420h 
Active matrix display 
‘AMD ’ 
414D4420h 
Photo CD 
‘KPCD’ 
4B504344h 
Photographic image setter  
‘imgs’ 
696D6773h 
Gravure 
‘grav’ 
67726176h 
Offset lithography 
‘offs’ 
6F666673h 
Silkscreen 
‘silk’ 
73696C6Bh 
Flexography 
‘flex’ 
666C6578h 
Motion picture film scanner 
‘mpfs’ 
6D706673h 
Motion picture film recorder 
‘mpfr’ 
6D706672h 
Digital motion picture camera 
‘dmpc’ 
646D7063h 
Digital cinema projector 
‘dcpj’ 
64636A70h 
 
9.2.48 viewingCondDescTag 
Tag signature: ‘vued’ (76756564h) 
Permitted tag type: multiLocalizedUnicodeType 
This tag describes the structure containing invariant and localizable versions of the viewing conditions. The 
content of this structure is described in 10.13.  
9.2.49 viewingConditionsTag 
Tag signature: ‘view’ (76696577h) 
Permitted tag type: viewingConditionsType 
This tag defines the viewing conditions parameters. The content of this structure is described in 10.28.

10 Tag type definitions 
10.1 General 
All tags, including private tags, have as their first four bytes a tag type signature to identify to profile readers 
what kind of data is contained within a tag. This encourages tag type reuse and allows profile parsers to reuse 
code when tags use common tag types. The second four bytes (4 to 7) are reserved for future expansion and 
shall be set to 0 in this version of the specification. The tag signature for all private tags and any tag type 
signature not defined in this clause shall be registered with the International Color Consortium (see Clause 5) 
in order to prevent signature collisions. 
One or more tag types are associated with each tag defined in 9.2. The tag type definitions in 10.2 to 10.29 
specify the data structure that shall be used in creating the contents of the tag data element for each tag.  
All tag data elements, including those of private tags, shall have a tag type signature in bytes 0 to 3. Bytes 4 to 
7 are reserved for future expansion and shall be set to 0.  
Any private tag types used shall be registered with the International Color Consortium to prevent tag type 
signature collisions. 
NOTE 
An effort was made to make sure one-byte, 2-byte and 4-byte data lies on 1-byte, 2-byte and 4-byte 
boundaries respectively. This required occasionally including extra spaces indicated with “reserved for padding” in some 
tag type definitions. 
Where not otherwise specified, value 0 is defined to be of “unknown value” for all enumerated data structures. 
Where not specified otherwise, the least-significant 16 bits of all 32-bit flags in the type descriptions below are 
reserved for use by the International Color Consortium. 
When 7-bit ASCII text representation is specified in types below, each individual character is encoded in 8 bits 
with the most-significant bit set to zero. The details are presented in 10.22. 
In many of the tables shown in this clause, the following syntax is used in the encoding column for the various 
numeric types listed in Clause 4, i.e. numerictype[X] where X represents the number of values in that position. 
Where [...] is used, the number of values depends on the number of channels in the tag type or number of 
entries in a table. 
10.2 chromaticityType 
The chromaticity tag type provides basic chromaticity data and type of phosphors or colorants of a monitor to 
applications and utilities. When used, the byte assignment shall be as given in Table 30. The CIE xy values 
shall be as measured, and shall not be chromatically adapted to the PCS adopted white. 
Table 30 — chromaticityType encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

’chrm’ (6368726Dh) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 9 

Number of device channels (n) 
uInt16Number 
10 to 11 

Encoded value of phosphor or colorant type 
see Table 31 
12 to 19 

CIE xy coordinate values of channel 1 
u16Fixed16Number[2] 
20 to end 
8(n−1) 
CIE xy coordinate values of other channels (if needed) 
u16Fixed16Number [...]