# 8.7 ColorEncodingSpace profile

A ColorSpaceEncoding profile [signature ‘cenc’ (63656e63h)] shall contain the following tag: 
referenceNameTag (see 9.2.103). 
A ColorSpaceEncoding profile may also contain a colorEncodingParamsTag and a colorSpaceNameTag 
defined by the following criteria. 
In the first mode of operation the referenceNameTag solely contains the text “ISO 22028‐1” (quotes 
excluded) and the elements in the colorEncodingParamsTag shall uniquely determine the colour space 
encoding parameters and the colorSpaceNameTag shall define the name associated with the colour space 
encoding. 
In the second mode of operation the referenceNameTag contains any text besides “ISO 22028‐1” (quotes 
excluded). In this case the colorSpaceNameTag defines the colour space name and a 
colorEncodingParamsTag may optionally be present. If the colorEncodingParamsTag exists then any 
elements in the colorEncodingParamsTag shall provide overrides to the assumed default values for the 
encoding space. Any elements not in the colorEncodingParamsTag shall have assumed default values 
associated with the colour space encoding.