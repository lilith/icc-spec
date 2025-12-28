# 6.4 Converting between PCSXYZ and PCSLAB encodings

Conversions between the PCSXYZ and PCSLAB encodings shall use the equations of the form specified in 
ISO 13655e. 
When converting to integer-based encodings, any colours in the PCSXYZ encoding range that are outside of 
the PCSLAB encoding range shall be clipped on a per-component basis to the outside limits of the range of 
PCSLAB when transforming from PCSXYZ into PCSLAB. Conversely, any colours that occur in the PCSLAB 
encoding range that are outside of the encoding range of PCSXYZ shall be clipped on a per-component basis 
to the PCSXYZ range when transforming from PCSLAB into PCSXYZ. 
When converting to float32Number-based encodings, conversion between PCSXYZ and PCSLAB is performed 
and encoded using the float32Number encoding of PCS values as defined in 6.3.4.2. No clipping is performed. 
In order to calculate PCSLAB values from negative PCSXYZ values, the straight line portion of the PCSLAB 
colour component transfer function below 0,008 856 shall be extended linearly below zero.