# 0.92  N-component LUT-based Output profiles 

In addition a gamutTag (see 9.2.28) may be included. The usage of this tag is identical as in Output profiles. 
Only the PCSXYZ encoding can be used with matrix/TRC models. This profile may be used for any device 
which has a three-component colour space suitably related to PCSXYZ by this model.  
NOTE 
If the PCSLAB encoding is to be used the profile is required to be an N-component LUT-based Display profile 
instead of the matrix-based profile. 
The computational model supported by three-component matrix-based Display profiles shall be that defined in 
F.3. 
8.4.4 Monochrome Display profiles 
In addition to the tags listed in 8.2 a monochrome Display profile shall contain the following tag: 
⎯ grayTRCTag (see 9.2.29). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in monochrome Display profiles. If these are 
present, their usage shall be as defined in Table 25 (see 9.1). 
The computational model supported by the grayTRCTag shall be that defined in F.2. 
8.5 Output profiles 
8.5.1 General 
Output profiles are used to support devices such as printers and film recorders. The types of profiles available 
for use as Output profiles are N-component LUT-based and Monochrome. 
8.5.2 N-component LUT-based Output profiles 
In addition to the tags listed in 8.2 an N-component LUT-based Output profile shall contain the following tags: 
⎯ AToB0Tag (see 9.2.1); 
⎯ AToB1Tag (see 9.2.2); 
⎯ AToB2Tag (see 9.2.3); 
⎯ BToA0Tag (see 9.2.6); 
⎯ BToA1Tag (see 9.2.7); 
⎯ BToA2Tag (see 9.2.8); 
⎯ gamutTag (see 9.2.28); 
⎯ colorantTableTag (see 9.2.18), for the xCLR colour spaces (see 7.2.6) 
The colorantTableTag (9.2.18) is a required tag only for xCLR colour spaces. It enables the names and 
PCSXYZ or PCSLAB values of the colorants to be specified for these colour spaces (Table 19), as these 
names are not otherwise implicit in the choice of the colour space. 
DToB0Tag (see 9.2.24), DToB1Tag (see 9.2.25), DToB2Tag (see 9.2.26), DToB3Tag (see 9.2.27), 
BToD0Tag (see 9.2.9), BToD1Tag (see 9.2.10), BToD2Tag (see 9.2.11), and BToD3Tag (see 9.2.12) may 
also be included in an N-component LUT-based Output profile.

8.5.3 Monochrome Output profiles 
In addition to the tags listed in 8.2 a monochrome Output profile shall contain the following tag: 
⎯ grayTRCTag (see 9.2.29). 
The AToB0Tag (see 9.2.1), AToB1Tag (see 9.2.2), AToB2Tag (see 9.2.3), BToA0Tag (see 9.2.6), BToA1Tag 
(see 9.2.7), and BToA2Tag (see 9.2.8) may also be included in a monochrome Output profile. If these are 
present, their usage shall be as defined in Table 25 (see 9.1). 
The computational model supported by the grayTRCTag shall be that defined in F.2. 
8.6 DeviceLink profile 
A DeviceLink profile shall contain the following tags: 
⎯ profileDescriptionTag (see 9.2.41); 
⎯ copyrightTag (see 9.2.21);  
⎯ profileSequenceDescTag (see 9.2.42); 
⎯ AToB0Tag (see 9.2.1); 
⎯ colorantTableTag (see 9.2.18) which is required only if the data colour space field is xCLR, where x is 
hexadecimal 2 to F (see 7.2.6); 
⎯ colorantTableOutTag (see 9.2.19), required only if the PCS field is xCLR, where x is hexadecimal 2 to F 
(see 7.2.6) 
This profile contains a pre-evaluated transform that cannot be undone, which represents a one-way link or 
connection between devices. It does not represent any device model nor can it be embedded into images. 
The single AToB0Tag may contain data for any one of the four possible rendering intents. The rendering 
intent used is indicated in the header of the profile. 
The data colour space field (see 7.2.6) in the DeviceLink profile will be the same as the data colour space field 
of the first profile in the sequence used to construct the device link. The PCS field (see 7.2.7) will be the same 
as the data colour space field of the last profile in the sequence.  
If the data colour space field is set to xCLR, where x is hexadecimal 2 to F, the colorantTableTag (9.2.18) is a 
required tag to specify the names and PCSLAB values of the input colorants (Table 19), as these names are 
not otherwise implicit in the choice of the colour space. These colorants represent the input values of the 
profile.  
Correspondingly, if the PCS field is set to xCLR where x is hexadecimal 2 to F, the colorantTableOutTag 
(9.2.19) is required, and represents the output colorants (Table 19). Only PCSLAB values are permitted.  
A DeviceLink profile may contain a DToB0Tag (see 9.2.24). 
NOTE 
The colorantOrderType tag ‘clro’ specifies the laydown order of the output colorants.  
 
8.7 ColorSpace profile 
In addition to the tags listed in 8.2, a ColorSpace profile shall contain the following tags: 
⎯ BToA0Tag (see 9.2.6); 
⎯ AToB0Tag (see 9.2.1).