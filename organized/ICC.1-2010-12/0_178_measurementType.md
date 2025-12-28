# 0.178  measurementType 

10.12 measurementType 
The measurementType information refers only to the internal profile data and is meant to provide profile 
makers an alternative to the default measurement specifications. When used the byte assignment and 
encoding shall be as given in Table 46. 
Table 46 — measurementType structure 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘meas’ (6D656173h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Encoded value for standard observer 
see Table 47  
12 to 23 

nCIEXYZ tristimulus values for measurement backing 
XYZNumber 
24 to 27 

Encoded value for measurement geometry 
see Table 48  
28 to 31 

Encoded value for measurement flare 
see Table 49 
32 to 35 

Encoded value for standard illuminant 
see Table 50 
 
The encoding for the standard observer field is shown in Table 47. 
Table 47 — Standard observer encodings 
Standard observer 
Hex encoding 
Unknown 
00000000h 
CIE 1931 standard colorimetric observer 
00000001h 
CIE 1964 standard colorimetric observer 
00000002h 
 
The encoding for the measurement geometry field is shown in Table 48. 
Table 48 — Measurement geometry encodings 
Geometry 
Hex encoding 
Unknown 
00000000h 
0°:45° or 45°:0° 
00000001h 
0°:d or d:0° 
00000002h 
 
The encoding for the measurement flare value is shown in Table 49, and is equivalent to the basic numeric 
type u16Fixed16Number in 4.7. 
Table 49 — Measurement flare encodings 
Flare 
Hex encoding 
0 (0 %) 
00000000h 
1,0 (or 100 %) 
00010000h

The encoding for the standard illuminant field is shown in Table 50. 
Table 50 — Standard illuminant encodings 
Standard illuminant 
Hex encoding 
Unknown 
00000000h 
D50 
00000001h 
D65 
00000002h 
D93 
00000003h 
F2 
00000004h 
D55 
00000005h 
A 
00000006h 
Equi-Power (E) 
00000007h 
F8 
00000008h 
 
10.13 multiLocalizedUnicodeType 
This tag structure contains a set of records each referencing a multilingual Unicode string associated with a 
profile. Each string is referenced in a separate record with the information about what language and region the 
string is for. 
The byte assignment and encoding shall be as given in Table 51. 
Note that the fourth field of this tag, the record size should, for the time being, contain the value 12, which 
corresponds to the size in bytes of each record. Any code that needs to access the nth record should 
determine the record’s offset by multiplying n by the contents of this size field and adding 16. This minor extra 
effort allows for future expansion of the record encoding, should the need arise, without having to define a 
new tag type.  
Multiple strings within this tag may share storage locations. For example, en/US and en/UK can refer to the 
same string data. 
For the specification of Unicode, see The Unicode Standard published by The Unicode Consortium or visit 
their website at http://www.unicode.org. For the definition of language codes and country codes, see 
respectively ISO 639-1 and ISO 3166-1. The Unicode strings in storage should be encoded as 16-bit 
big-endian, UTF-16BE, and should not be NULL terminated. 
NOTE 
For additional clarification on the encodings used, see the ICC technical note 01-2002 available on 
www.color.org. 
If the specific record for the desired region is not stored in the tag, the record with the same language code 
should be used. If the specific record for the desired language is not stored in the tag, the first record in the 
tag is used if no other user preference is available.