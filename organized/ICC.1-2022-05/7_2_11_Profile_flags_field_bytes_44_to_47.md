# 7.2.11 Profile flags field (bytes 44 to 47)

The profile flags field contains flags. These can indicate various hints for the CMM such as distributed 
processing and caching options. The least-significant 16 bits are reserved for the ICC. Flags in bit positions 0 
and 1 shall be used as indicated in Table 21. Annex B describes embedding device profiles within EPS, TIFF 
and JFIF image files. 
Table 21 — Profile flags 
Bit 
position 
Field length 
bits 
Field contents 

Embedded profile (0 if not embedded, 1 if embedded in file) 

Profile cannot be used independently of the embedded colour data (set 
to 1 if true, 0 if false)