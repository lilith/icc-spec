# 8.6 DeviceLink profile

A DeviceLink profile shall contain the following tags: 
 profileDescriptionTag (see 9.2.41); 
 copyrightTag (see 9.2.21);  
 profileSequenceDescTag (see 9.2.42); 
 AToB0Tag (see 9.2.1); 
 colorantTableTag (see 9.2.18) which is required only if the data colour space field is xCLR, where x is 
hexadecimal 2 to F (see 7.2.6); 
 colorantTableOutTag (see 9.2.19), required only if the PCS field is xCLR, where x is hexadecimal 2 to F 
(see 7.2.6) 
This profile contains a pre-evaluated transform that cannot be undone, which represents a one-way link or 
connection between devices. It does not represent any device model nor can it be embedded into images. 
The single AToB0Tag may contain data for any one of the four possible rendering intents. The rendering intent 
used is indicated in the header of the profile. 
The data colour space field (see 7.2.6) in the DeviceLink profile will be the same as the data colour space field 
of the first profile in the sequence used to construct the device link. The PCS field (see 7.2.7) will be the same 
as the data colour space field of the last profile in the sequence.  
If the data colour space field is set to xCLR, where x is hexadecimal 2 to F, the colorantTableTag (9.2.18) is a 
required tag to specify the names and PCSLAB values of the input colorants (Table 19), as these names are 
not otherwise implicit in the choice of the colour space. These colorants represent the input values of the profile.  
Correspondingly, if the PCS field is set to xCLR where x is hexadecimal 2 to F, the colorantTableOutTag (9.2.19) 
is required, and represents the output colorants (Table 19). In this case the colorantTableOutTag uses PCSLAB 
values.  
A DeviceLink profile may contain a DToB0Tag (see 9.2.24). 
NOTE 
The colorantOrderType tag ‘clro’ specifies the laydown order of the output colorants.