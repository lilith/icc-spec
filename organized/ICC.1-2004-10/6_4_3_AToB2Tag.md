# 6.4.3 AToB2Tag

Tag Type : lut8Type xor lut16Type
Tag Signature : ‘A2B2’
41324232h
Device to PCS: 8 bit or 16 bit data. The processing mechanisms are described in
clauses 6.5.4 'lut16Type' and 6.5.5 'lut8Type'.
6.4.4  blueColorantTag
Tag Type : XYZType
Tag Signature : ‘bXYZ’
6258595Ah
The relative XYZ values of blue phosphor or colorant.
6.4.5  blueTRCTag
Tag Type : curveType
Tag Signature : ‘bTRC’
62545243h
Blue channel tone reproduction curve. The first element represents no colorant
(white) or phosphors (black) and the last element represents 100 percent colorant
(blue) or 100 percent phosphor (blue).
The count value specifies the number of entries in the curve table except
as follows:
when count is 0, then a linear response (slope equal to 1.0) is assumed,
when count is 1, then the data entry is interpreted as a simple gamma
value encoded as a u8Fixed8Number.
Gamma is interpreted canonically and NOT as an inverse.