# 0.194  Profile Description 

Also note that the entire tag, including the tag type, should be stored. 
If the technologyTag is not present, bytes 16 to 19 should be 00000000h. 
10.18 profileSequenceIdentifierType 
10.18.1 General 
This type is an array of structures, each of which contains information for identification of a profile used in a 
sequence. 
When used, the byte assignment and encoding shall be as given in Table 68. 
Table 68 — profileSequenceIdentifierType structure 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

‘psid’ (70736964h) type signature 
 
4 to 7 

Reserved, shall be set to 0 
 
8 to 11 

Count (n), specifying number of structures in the array 
uInt32Number 
12 to 11+8n 
8n 
Positions table for profile identifiers 
positionNumber[…] 
12+8n to end 
 
Profile identifier structures, see Table 69 
 
 
The offsets stored in the positions table shall be relative to the start of the tag. 
It is permitted for profile identifier structures to be shared. So it is possible that a positionNumber in the 
positions table is identical to another positionNumber in the positions table. 
Each profile identifier structure shall start on a 4-byte boundary. To achieve this, each structure shall be 
followed by up to three 00h pad bytes as needed. 
Each profile identifier structure has the format shown in Table 69. 
Table 69 — Profile identifier structure 
Byte position 
Field length 
bytes 
Content 
Encoded as 
0 to 15 

Profile ID (see below) 
See 7.2.18 
16 to end 
variable 
Profile Description (see below) 
multiLocalizedUnicodeType 
 
10.18.2 Profile ID 
If a profile contains a Profile ID in the Profile Header, it shall be used in the Profile Identifier structure. If a 
profile does not contain a Profile ID in the Profile Header, either an all-zero Profile ID or a computed Profile ID 
shall be used in the Profile Identifier structure. 
10.18.3 Profile Description 
For profiles conforming to ICC Profile Specification ICC.1:2001-12 (ICC V4.0.0) and later, the entire 
multiLocalizedUnicodeType contents of the Profile Description Tag shall be included in the Profile Identifier 
structure. For profiles conforming to ICC Profile Specification ICC.1:2001-04 (ICC V2.4.0) and earlier, the

contents of the textDescriptionType Profile Description Tag shall be converted to multiLocalizedUnicodeType 
and used in the Profile Identifier structure. 
NOTE 
One way of creating a multiLocalizedUnicodeType from a textDescriptionType is by converting the 7-bit ASCII 
part of the textDescriptionType to a 'enUS' Unicode string by mapping the 7-bit ASCII characters to 16-bit Unicode 
characters, and storing the 'enUS' Unicode string in the multiLocalizedUnicodeType. 
10.19 responseCurveSet16Type 
ICC profiles for display and output devices will produce the desired colour only while the device has a 
particular relationship between normalized device codes and physical colorant amount (the reference 
response). If the response of the device changes (the current response), the profile will no longer produce the 
correct result. In many cases it is impractical to produce a new profile for the current response, but the change 
can be compensated for by modifying the single channel device codes. 
The purpose of this tag type is to provide a mechanism to relate physical colorant amounts with the 
normalized 
device 
codes 
produced 
by 
lut8Type, 
lut16Type, 
lutAToBType, 
lutBToAType 
or 
multiProcessElementsType tags so that corrections can be made for variation in the device without having to 
produce a new profile. The mechanism can be used by applications to allow users with relatively inexpensive 
and readily available instrumentation to apply corrections to individual output colour channels in order to 
achieve consistent results. 
Two pieces of information are necessary for this compensation, the reference response and the current 
response. This tag type provides a mechanism that allows applications that create profiles to specify the 
reference response. The way in which applications determine and make use of the current response is not 
specified at this time. 
The measurements are of the standard variety used in the photographic, graphic arts, and television industries 
for process control. The measurements are intended to represent colorant amounts and so different 
measurement techniques are appropriate for different device types. 
It is the job of the profile creator to provide reference response data in as many measurement units as 
practical and appropriate so that applications may select the same units that are measured by the user’s 
instrument. Since it is not possible in general to translate between measurement units, and since most 
instruments only measure in one unit, providing a wide range of measurement units is vital. The profile 
originator shall decide which measurement units are appropriate for the device. 
Here are some examples of suitable measurement units. 
⎯ For process colours, density should be reported. 
⎯ Red-filter density should be reported for the cyan channel. 
⎯ Green-filter should be reported for the magenta channel. 
⎯ Blue-filter should be reported for the yellow channel. 
⎯ Visual should be reported for the black channel. 
⎯ For other colorants, such as spot colours or Hi-Fi colours, it is the responsibility of the profile creator to 
select the appropriate units of measure for the system being profiled. Several different density standards 
are used around the world, so it is important that profile creators report in as many different density units 
as possible (See Table 72). Examples of suitable density measurements are: 
⎯ Status T, 
⎯ Status E, 
⎯ Status I, and 
⎯ DIN.