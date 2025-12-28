# 8.6 DeviceLink profile

A device link profile shall contain the following tags: 
— profileDescriptionTag (see 9.2.101); 
— copyrightTag (see 9.2.55); 
— one or more of the following: AToB0Tag (see 9.2.1), DToB0Tag (see 9.2.76). 
A profileSequenceInformationTag (see 9.2.102) may be included. 
This profile contains a pre‐evaluated transform that cannot be undone, which represents a one‐way link 
or connection between devices. It does not represent any device model nor can it be embedded into 
images. 
The single AToB0Tag may contain data for any one of the four possible rendering intents. The rendering 
intent used is indicated in the header of the profile. 
The data colour space field (see 7.2.8) in the DeviceLink profile shall be the same as the data colour space 
field of the first profile in the sequence used to construct the device link. The PCS field (see 7.2.9) shall be 
the same as the data colour space field of the last profile in the sequence. 
If the data colour space field is set to xCLR, where x is hexadecimal 1 to F or has a signature representation 
of “ncXXXX” where XXXX is hexadecimal 0001 to FFFF, the colorantInfoTag (9.2.52) is a recommended 
tag to specify the names and optionally colorimetric and/or spectral values of the input colorants 
(Table 15), as these names are not otherwise implicit in the choice of the colour space. These colorants 
represent the input values of the profile.

Correspondingly, if the PCS field is set to xCLR where x is hexadecimal 1 to F or has a signature 
representation of “ncXXXX” where XXXX is hexadecimal 0001 to FFFF, the colorantInfoOutTag (9.2.53) is 
a recommended tag to specify the names and optionally colorimetric and/or spectral values of the output 
colorants (Table 15), as these names are not otherwise implicit in the choice of the colour space. These 
colorants represent the output values of the profile. 
NOTE 
The colorantOrderTag ‘clro’ specifies the laydown order of the input colorants, and the 
colorantoOrderOutTag specifies the laydown order of the output colorants.