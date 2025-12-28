# 7.2.2 Extended profile header field definitions

The encoding of the profile header with spectral PCS support shall be as shown in Table 12. 
Table 12 — Profile header fields 
Byte position 
Field length 
(bytes) 
Field contents 
Encoded as… 
0 to 3 

Profile size 
uInt32Number;
See 7.2.4 
4 to 7 

Preferred CMM type 
4‐byte signature; see 
7.2.5 
8 to 11 

Profile version and sub‐version number 
uInt32Number; see 
7.2.6 
12 to 15 

Profile/device class 
4‐byte signature; see 
7.2.7 
16 to 19 

Colour space of data (possibly a derived space) 
4‐byte signature; see 
7.2.8 
20 to 23 

PCS 
4‐byte signature; see 
7.2.9 
24 to 35 

Date and time this profile was first created 
dateTimeNumber;
see 7.2.10 
36 to 39 

‘acsp’ (61637370h) profile file signature 
4‐byte signature; see 
7.2.11 
40 to 43 

Primary platform signature 
4‐byte signature; see 
7.2.12 
44 to 47 

Profile flags to indicate various options for the 
CMM such as distributed processing and caching 
options 
uInt32Number; see 
7.2.13 
48 to 51 

Device manufacturer of the device for which this 
profile is created 
4‐byte signature; see 
7.2.14 
52 to 55 

Device model of the device for which this profile 
is created 
4‐byte signature; see 
7.2.15 
56 to 63 

Device attributes unique to the particular device 
setup such as media type 
uInt64Number see 
7.2.16 
64 to 67 

Rendering Intent 
uInt32Number; see 
7.2.17 
68 to 79 

The nCIEXYZ values of the PCS illuminant, 
computed with the PCS observer 
XYZNumber; see 7.2.18 
80 to 83 

Profile creator signature 
4‐byte signature; see 
7.2.19 
84 to 99 

Profile ID 
uInt64Number[2]; see 
7.2.20 
100 to 103 

Spectral PCS 
4‐byte signature; see 
7.2.21 
104 to 109 

Spectral PCS wavelength range 
spectralRange; 
See 7.2.22

110 to 115 

Bi‐spectral PCS wavelength range 
spectralRange; 
see 7.2.23 
116 to 119 

MCS signature 
uInt32Number; see 
7.2.24 
120 to 123 

Profile/device sub‐class 
4‐byte signature; see 
7.2.25 
124 to 127 

Reserved bytes shall be zero (00h) 
uInt32Number; see 
7.2.26 
A spectral‐only profile shall be defined by setting the PCS header field to zero, setting the spectral PCS 
field to the desired spectral colour space, and only providing spectral DToBx and BToDx tables in the 
profile.