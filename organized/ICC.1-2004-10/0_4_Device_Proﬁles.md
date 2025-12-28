# 0.4 Device Proﬁles

Device profiles provide color management systems with the information
necessary to convert color data between native device color spaces and device
independent color spaces. This specification divides color devices into three
broad classifications: input devices, display devices and output devices. For each
device class, a series of base algorithmic models are described which perform
the transformation between color spaces. These models provide a range of color
quality and performance results. Each of the base models provides different

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Clause 0 : Introduction
trade-offs in memory footprint, performance and image quality. The necessary
parameter data to implement these models is described in the required portions
on the appropriate device profile descriptions. This required data provides the
information for the color management framework default color management
module (CMM) to transform color information between native device color
spaces. A representative architecture using these components is illustrated in
Figure 1 below.
FIGURE 1.