# 0 General

This document defines specifications that provide a platform for defining extended (iccMAX) colour 
management profiles and systems for various colour workflow domains. It can be thought of as an 
extension to ISO 15076‐1, defined by the International Color Consortium® (ICC). ISO 15076‐1 specifies 
a profile format that is intended to provide a cross‐platform profile format for the creation and 
interpretation of colour data. Central to ISO 15076‐1 is the encoding of colour transforms between device 
colour encodings and profile connection spaces (PCSs) based upon D50 colorimetry with the CIE 1931 
Standard 2‐degree observer. For many workflows ISO 15076‐1 has proven adequate for defining 
successful colour management systems. For other workflows ISO 15076‐1 has been found to be limited 
in the flexibility of encoding colour transforms as well as defining means of profile colour connection that 
incorporate physical attributes of colour in addition to mere colour appearance. 
The intent of this document is to provide a platform on which domain‐specific specifications can be 
defined that make use of these extensions to the existing cross‐platform profile format of ISO 15076‐1. 
Thus, there is greater flexibility for defining colour transforms and PCSs to meet needs that cannot easily 
be met with ISO 15076‐1. As such, it is not envisioned that all colour management systems that use this 
document will implement all the features or capabilities specified by this document. Specific 
requirements related to what is necessary to be implemented and supported relative to this document 
can be found in workflow domain specifications. Additionally, for some domain‐specific workflows it is 
envisioned that there will be the need for simultaneous support for and interaction between ISO 15076‐
1 and profiles defined by this document. 
It is assumed that the reader of this document has a good understanding of ISO 15076‐1 as well as a good 
understanding of colour science and imaging, such as familiarity with CIE, ISO and IEC colour standards, 
general knowledge of device measurement and characterization, and familiarity with at least one 
operating system level colour management system. 
The following subclauses introduce a few of the more significant differences from ISO 15076‐1.