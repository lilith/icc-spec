# 7.2.18 PCS illuminant field (bytes 68 to 79)

The PCS illuminant field shall contain the nCIEXYZ values of the PCS illuminant. If the PCS illuminant is 
D50, the values shall be X = 0,964 2, Y = 1,0 and Z = 0,824 9 encoded as an XYZNumber. If the PCS 
illuminant is not D50, the values shall correspond to the colorimetry of the illuminant as computed using 
the illuminant and observer values specified in the spectralViewingConditions tag, as described in 
9.2.105. 
See Annex A for further details. 
NOTE 
These values are the nCIEXYZ values of CIE illuminant D50.

The precise value of the PCS illuminant depends on the precision and method of computation. CIE 
Publication 15[11] gives a different value for Z, which corresponds to an nCIEXYZ value of 0,825 1. Such 
close approximations should be considered as D50.