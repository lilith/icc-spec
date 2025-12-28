# 6.3.3 Output Proﬁle

This profile represents output devices such as printers and film recorders. The
LUT tags that are required by the printer profiles contain either the 8 bit or the
16 bit LUTs as described in clauses 6.5.4 'lut16Type' and 6.5.5 'lut8Type'. The
LUT algorithm for profile connection space to device space transformations
linearr
redTRC devicer
[
]
=
linearg
greenTRC deviceg
[
]
=
linearb
blueTRC deviceb
[
]
=
connectionX
connectionY
connectionZ
redColorantX greenColorantX blueColorantX
redColorantY greenColorantY blueColorantY
redColorantZ greenColorantZ blueColorantZ
linearr
linearg
linearb
=
linearr
linearg
linearb
redColorantX greenColorantX blueColorantX
redColorantY greenColorantY blueColorantY
redColorantZ greenColorantZ blueColorantZ

–
connectionX
connectionY
connectionZ
=
devicer
redTRC 1
–
linearr
[
]
=
deviceg
greenTRC 1
–
linearg
[
]
=
deviceb
blueTRC 1
–
linearb
[
]
=

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 6 : Requirements
process data sequentially through a matrix, input tables, a color LUT, and
output tables.