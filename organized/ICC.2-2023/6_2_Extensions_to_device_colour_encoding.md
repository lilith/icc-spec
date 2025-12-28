# 6.2 Extensions to device colour encoding

The number of channels associated with a colour space is determined from the colour space signature. 
Extensions that allow for processing elements to utilize up to 65 535 channels require uniquely defined 
colour space signatures associated with up to 65 535 channels. This is accomplished by extending the 
signature definition to use the binary representation of the actual number of channels within the 32‐bit 
signature. The 16 most significant bits (corresponding to textual digits) shall match an extended colour 
space type (signature identifier), and the 16 least significant bits shall define a binary representation of 
the number of channels (signature channels). This results in a colour space signature containing 32 bits 
that cannot be represented as four text characters. 
A six‐character text string shall be used for cases when a textual representation of these extended colour 
space signatures is desired with the first two characters corresponding to the signature identifier and the 
last four digits corresponding to a hexadecimal representation of the signature channels. (Thus: “nc0014” 
corresponds to the 32‐bit hexadecimal extended colour space signature encoding (6e630014h) used in 
the profile which represents N‐channel data with twenty device channels.) Having a six‐character text 
representation of an extended colour space signature is for convenience purposes only for describing the 
signature value (as colour signatures are only encoded as binary 32‐bit values within profiles). Extended 
N channel device data colour space signature encoding is provided in Table 9. 
 
 
 
Table 9 — Extended data colour space signatures 
Spectral colour space type 
Signature 
identifier 
Signature 
channels 
Combined 
hex encoding 
Signature 
representation 
N channel device data 
’nc’ 
(6e63h) 
1 … 65 

(0001h … 
FFFFh) 
6e630001h … 
6e63FFFFh 
“nc0001” … 
“ncFFFF” 
None (PCS defined by PCS header field) 

00000000h