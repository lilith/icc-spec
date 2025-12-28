# 0 Introduction

This specification describes the International Color Consortium Profile Format.
The intent of this format is to provide a cross-platform device profile format.
Such device profiles can be used to translate color data created on one device
into another device's native color space. The acceptance of this format by
operating system vendors allows end users to transparently move profiles and
images with embedded profiles between different operating systems. For
example, this allows a printer manufacturer to create a single profile for multiple
operating systems.
A large number of companies and individuals from a variety of industries
participated in very extensive discussions on these issues. Many of these
discussions occurred under the auspices of Forshungsgesellschaft Druck e.V.
(FOGRA), the German graphic arts research institute, during 1993. The present
specification evolved from these discussions and the ColorSync™ 1.0 profile
format.
This is a very complex set of issues and the organization of this document
strives to provide a clear, clean, and unambiguous explanation of the entire
format. To accomplish this, the overall presentation is from a top-down
perspective, beginning with a summary overview and continuing down into
more detailed specifications to a byte stream description of format.