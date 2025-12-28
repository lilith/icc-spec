# 6.5 Device encoding

The specification of device value encoding is determined by the device. Normally, device values in the range of 
0,0 to 1,0 are encoded using a 0 to 255 (FFh) range when using 8 bits and are encoded using a 0 to 65 535 
(FFFFh) range when using 16 bits. When encoding using float32Number values in DToBx and BToDx tags, 
device values may be outside the 0,0 to 1,0 range.

Profile requirements