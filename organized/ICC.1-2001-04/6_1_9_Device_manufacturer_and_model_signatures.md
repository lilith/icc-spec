# 6.1.9 Device manufacturer and model signatures

File Format for Color Profiles
© 2001 ICC
– 16 –
Spec ICC.1:2001-04
6.1.8  Profile flags 
Flags to indicate various hints for the CMM such as distributed processing and caching options. The least-
significant 16 bits are reserved for the ICC.
The encoding is such that:
6.1.9  Device manufacturer and model signatures
The signatures for various manufacturers and models are listed in a separate document (ICC Signatures).
New signatures must be registered with the ICC (see 0.7). 
6.1.10  Attributes
Attributes unique to the particular device setup such as media type. The least-significant 32 bits of this
64-bit value are reserved for the ICC.
The encoding is such that (with “on” having value 1 and “off” having value 0):
Notice that bits 0, 1, 2, and 3 describe the media, not the device. For example, a profile for a color scanner
that has been loaded with black & white film will have bit 3 set on, regardless of the colorspace of the scan-
ner (see 6.1.5).
If the media is not inherently "color" or "black & white" (such as the paper in an inkjet printer), the reproduc-
tion takes on the property of the device. Thus, an inkjet printer loaded with a color ink cartridge can be
thought to have "color" media.
6.1.11  Rendering intent 
Perceptual, media-relative colorimetric, saturation and ICC-absolute colorimetric are the four intents
required to be supported.   The least-significant 16 bits are reserved for the ICC.
Table 16 — Profile flags
Flags
Bit Position
Embedded Profile (0 if not embedded, 1 if embedded in file)

Profile cannot be used independently from the embedded color data 
(set to 1 if true, 0 if false)

Table 17 — Header attributes
Attribute
Bit Position
Reflective (off) or Transparency (on)

Glossy (off) or Matte (on)

Positive (off) or negative (on) media

Color (off) or black & white (on) media