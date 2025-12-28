# 6.3.1 General

ISO 15076‐1 defines PCSs in terms of D50 colorimetry with the CIE 1931 standard 2‐degree observer. 
The resulting transform data are therefore encoded relative to this illuminant and observer. Use of the 
chromatic adaptation tag in ISO 15076‐1 provides a means of converting encoded PCS transform results 
for the media white point to and from actual illuminant/observer colorimetry. A CMM that is in 
conformance with this document shall always provide transforms to and from D50/2‐degree colorimetry 
that can be used when connecting profiles. Such transforms shall make use of the profile connection 
condition tags defined in this document rather than the chromatic adaptation tag defined in ISO 15076‐
1. This document extends profile connection to allow direct encoding of colour data in transforms with 
arbitrary illuminants and observers. This results in the CMM performing conversions between PCS 
observer and illuminant colorimetry as needed using profile connection conditions (PCC). The PCC 
defines information about the observer and illuminant as well as transforms between custom 
observer/illuminant conditions and the standard D50/2‐degree observer colorimetry. Where PCC are 
used to connect profiles, the CMM shall either use the PCC from within a profile or a PCC provided by the 
CMM. Profiles based on colorimetry using an illuminant other than CIE D50 or a colorimetric observer 
other than the CIE 1931 standard observer (known as the 2‐degree observer) shall encode profile 
connection condition tags (see 6.3.2). 
Additional PCSs can be specified that are based upon spectral representation of colour rather than 
colorimetry. A spectral PCS use is defined and encoded separately from colorimetric PCS use within a 
profile. Therefore both colorimetric and spectral PCS transforms can simultaneously exist in a profile. 
Profile connection condition tags shall also be encoded within a profile whenever a spectral PCS is used 
within a profile. 
Additional tags can be provided in a profile that can define surface characteristics such as gloss, with 
relationships between lighting and viewing angle defined. These tags provide an additional connection 
interface separate from the PCS. These BRDF transforms provide information for three‐dimensional 
rendering systems that are capable of rendering light interactions based upon the surface characteristics. 
The measurement angle tag also allows the profile generator to identify the measurement geometry used 
to generate the PCS data in the profile. 
Lastly, a multiplex‐based connection method is introduced that allows profiles to be connected using 
named multiplex channels. This can be considered as an extension of device‐channel‐based connection 
with flexibility and channel matching rules.