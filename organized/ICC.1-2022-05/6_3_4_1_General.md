# 6.3.4.1 General

The colorimetric data defined in 6.3.2 and 6.3.3 may be specified either as PCSXYZ or PCSLAB data. When 
specified as PCSXYZ data they shall be encoded using 16 bits per component while when specified as PCSLAB 
data they shall be encoded as either 8 bits per component or 16 bits per component. Additionally, within the 
context of DToBx and BToDx tags PCSXYZ or PCSLAB data shall be encoded using float32Number values 
that directly express PCSXYZ or PCSLAB colorimetry. 
When converting from float32Number-based to integer-based encoding, component-wise clipping shall be 
applied if the floating-point value is outside the range that can be encoded as integers. 
NOTE 1 
These alternative methods are provided in order to satisfy conflicting requirements for accuracy and storage 
space. The profile header specifies which encoding method has been used. While supporting multiple encodings increases 
the complexity of colour management, it provides flexibility in addressing different user requirements such as colour accuracy 
and memory footprint. 
NOTE 2 
It is important to understand that the PCS encodings do not represent a quantization of the connection space. 
The purpose of the encodings is to allow points within the space to be specified. Since the processing models benefit from 
interpolation between table entries, the interpolated AToB results need to be used as the inputs to the BToA transforms. 
The AToB results are not rounded to the nearest encoding value. (AToB and BToA transforms are defined in 10.10 and 
10.11)