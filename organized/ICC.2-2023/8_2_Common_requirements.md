# 8.2 Common requirements

With the exception of ColorEncodingSpace, DeviceLink, MultiplexIdentification and MultiplexLink 
profiles, all profiles shall contain the following tags: 
— profileDescriptionTag (see 9.2.101); 
— copyrightTag (see 9.2.55); 
— mediaWhitePointTag (see 9.2.88) if the PCS field in header is non‐zero; 
— spectralWhitePointTag (see 9.2.106) if the spectralPCS field in profile header is non‐zero. 
NOTE 1 
A ColorEncodingSpace profile is not required to have either a profileDescriptionTag, copyrightTag, 
mediaWhitePointTag or spectralWhitePointTag. 
NOTE 2 
A DeviceLink, MultiplexIdentification or MultiplexLink profile is not required to have a 
mediaWhitePointTag or spectralWhitePointTag.