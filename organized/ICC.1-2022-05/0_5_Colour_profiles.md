# 0.5 Colour profiles

Colour profiles provide colour management systems with the information necessary to convert colour data 
between different colour encodings, including device encodings. This document divides colour devices into three 
broad classifications, i.e. input devices, display devices and output devices. For each device class, a series of 
base algorithmic models are described which perform the transformation between colour encodings. Figures 2 
and 3 show examples of these models, which provide different trade-offs in memory footprint, colour quality and 
performance results. The matrix tone reproduction curve (TRC) model is explained in detail in 8.3.3 and 8.4.3, 
the lutAToBType and lutBToAType in 10.10 and 10.11, and the multiProcessElementsType in 10.14. The 
necessary parameter data to implement these models is described in the appropriate tag type descriptions in 
Clause 10. This required data provides the information for the colour management framework default colour 
management module (CMM) to transform colour information between colour encodings. A representative 
architecture using these components is illustrated in Figure 4. 
NOTE 
Only the models shown in Figures 2d), 2e), 2f), 3d), 3e) and 3f) can be used if the device space has more than 
three components/colours. 
 
a) Using a matrix/TRC model 
 
b) Using a lutBToAType model 
 
c) Using a lutBToAType model

x 
 
d) Using a lutBToAType model 
 
e) Using a lutBToAType model 
 
f) Using a multiProcessElementsType tag 
Figure 2 — Examples of different ways of converting a colour from PCS to device space 
 
 
a) Using a matrix/TRC model 
 
b) Using a lutAToBType model

xi 
 
c) Using a lutAToBType model 
 
d) Using a lutAToBType model 
 
e) Using a lutAToBType model 
 
f) Using a multiProcessElementsType tag 
Figure 3 — Examples of different ways of converting a colour from device to PCS

xii  
Figure 4 — Colour management architecture