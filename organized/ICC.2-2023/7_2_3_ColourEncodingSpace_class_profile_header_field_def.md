# 7.2.3 ColourEncodingSpace class profile header field definitions

A ColourEncodingSpace class profile shall use only the ICC header fields defined in Table 13 with the 
other fields either set according to ISO 15076‐1 or optionally zero filled. 
Table 13 — ColourEncodingSpace profile header fields 
Byte 
position 
Field 
length 
bytes 
Field contents 
Encoded as… 
0 to 3 

Profile size 
uInt32Number 
4 to 7 

Reserved bytes shall be zero (00h) 
  
8 to 11 

Profile version number 
5,0 or higher 
12 to 15 

'cenc' (63656E63h) profile device class 
  
16 to 19 

Colour space of data (possibly a derived space) 
‘RGB ’ (52474220h) or 
'YCbr' (59436272h) 
20 to 35 

Reserved bytes shall be zero (00h) 
  
36 to 39 

‘acsp’ (61637370h) profile file signature 
See 7.2.11 
40 to 

Reserved bytes shall be zero (00h)