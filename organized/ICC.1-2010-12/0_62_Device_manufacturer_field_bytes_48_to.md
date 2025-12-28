# 0.62  Device manufacturer field (bytes 48 to 

7.2.9 Profile file signature field (bytes 36 to 39) 
The profile file signature field shall contain the value “acsp” (61637379h) as a profile file signature. 
7.2.10 Primary platform field (bytes 40 to 43) 
This field may be used to identify the primary platform/operating system framework for which the profile was 
created. The primary platforms that have been identified, and the signatures that shall be used are shown in 
Table 20. If there is no primary platform identified, this field shall be set to zero (00000000h). 
Table 20 — Primary platforms 
Primary platform 
Signature 
Hex encoding 
Apple Computer, Inc. 
‘APPL’ 
4150504Ch 
Microsoft Corporation 
‘MSFT’ 
4D534654h 
Silicon Graphics, Inc. 
‘SGI ’ 
53474920h 
Sun Microsystems, Inc. 
‘SUNW’ 
53554E57h 
 
7.2.11 Profile flags field (bytes 44 to 47) 
The profile flags field shall contain flags to indicate various hints for the CMM such as distributed processing 
and caching options. The least-significant 16 bits are reserved for the ICC. Flags in bit positions 0 and 1 shall 
be used as indicated in Table 21. Annex B describes embedding device profiles within EPS, TIFF, JFIF and 
GIF image files. 
Table 21 — Profile flags 
Bit 
position 
Field length 
bits 
Field contents 

Embedded profile (0 if not embedded, 1 if embedded in file) 

Profile cannot be used independently of the embedded colour data 
(set to 1 if true, 0 if false) 
 
7.2.12 Device manufacturer field (bytes 48 to 51) 
This field may be used to identify a device manufacturer. If used the signature shall match the signature 
contained in the appropriate section of the ICC signature registry found at www.color.org (see Clause 5). If not 
used this field shall be set to zero (00000000h). 
7.2.13 Device model field (bytes 52 to 55) 
This field may be used to identify a device model. If used the signature shall match the signature contained in 
the appropriate section of the ICC signature registry found at www.color.org (see Clause 5). If not used this 
field shall be set to zero (00000000h). 
7.2.14 Device attributes field (bytes 56 to 63) 
The device attributes field shall contain flags used to identify attributes unique to the particular device setup 
for which the profile is applicable. The least-significant 32 bits of this 64-bit value are defined by the ICC. Bit 
usage shall be used as shown in Table 22.