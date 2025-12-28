# 0.2.1 ISO 15076‐1 transform encoding

ISO 15076‐1 defines transforms using integer encoding in AToBx and BToAx tags. Floating point 
transform encoding can additionally be specified in optional DToBx and BToDx tags using multi‐
processing element tags. 
Integer‐based LUT tags have specific requirements for transform data and order. 
The multi‐processing element tag type allows a sequence of transform elements to be applied in order to 
transform between device encoding and PCS encoding. The processing elements consist of matrices, one‐
dimensional curve sets and n‐dimensional lookup tables. 
0.2.2 iccMAX extended transform encoding 
Spectrally‐based PCS transforms are encoded using DToBx/BToDx tags when a spectral PCS is used. 
Colorimetric‐based PCS transforms are encoded in matrix/TRC based profiles or AToBx/BToAx tags. 
Additionally, AToBx/BToAx tag transforms can be encoded using the multi‐processing element tag type. 
The multi‐processing element tag type is extended to provide greater flexibility as well as encoding 
brevity in defining transforms. Extended elements include a stack‐based programmable transform 
calculator, single‐segment curves, N‐D lookup tables with integer encoding, colour appearance model 
(CAM) conversions, sparse matrix processing and tint arrays. 
Multi‐processing element‐based tags are used to define PCC within a profile. The CMM applies these tags 
as needed to perform PCS conversions.