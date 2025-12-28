# 10.2.34 XYZType

The XYZType contains an array of three encoded values for PCSXYZ, CIEXYZ, or nCIEXYZ values. The 
number of sets of values is determined from the size of the tag. When used, the byte assignment and 
encoding shall be as given in Table 82. Tristimulus values shall be non‐negative. The signed encoding 
allows for implementation optimizations by minimizing the number of fixed formats. 
Table 82 — XYZType encoding 
Byte 
position 
Field length 
(bytes) 
Content 
Encoded as… 
0 to 3 

‘XYZ ’ (58595A20h) type signature 
  
4 to 7 

Reserved, shall be 0 
  
8 to end 
Variable 
An array of PCSXYZ, CIEXYZ, or nCIEXYZ values 
XYZNumber 
10.2.35 zipXmlType 
This tag structure is a container for XML formatted data that has been compressed using the DEFLATE 
compression method specified by RFC 1951 (http://tools.ietf.org/html/rfc1951) into the compressed 
data format specified by RFC 1950 (http://tools.ietf.org/html/rfc1950).

NOTE 
This is equivalent to the Zip data format produced by the ZLIB data compression library. 
The length of the compressed data stream can be determined by subtracting 8 from the element size 
portion of the tag itself. 
The data that is compressed shall be encoded using XML. For the specification of XML, see the XML 1.0 
specification[14] published by the World Wide Web Consortium or visit http://www.w3.org/TR/REC‐xml. 
The format of the zipXmlType structure can be found in Table 83. 
Table 83 — zipXmlType encoding 
Byte position 
Field length 
(bytes) 
Content 
Encoded as… 
0..3 

‘zxml’ (7a786d6ch) type signature or 
‘ZXML’ (5a584d4ch) type signature 
  
4..7 

Reserved, shall be 0 
  
8..end 
  
Compressed data stream 
  
11  multiProcessingElementType definitions