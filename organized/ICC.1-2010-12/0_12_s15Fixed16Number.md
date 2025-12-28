# 0.12  s15Fixed16Number 

4.3 float32Number 
A float32Number shall be single-precision 32-bit floating-point number as specified in IEEE 754, excluding 
un-normalized numbers, infinities, and “not a number” (NaN) values. 
NOTE 1 
A 32-bit IEEE 754 floating-point number has an 8-bit exponent and a 23-bit mantissa. 
NOTE 2 
Although un-normalized numbers, infinities and NaN values are not stored in the ICC Profile, such values can 
occur as a result of CMM computations. 
4.4 positionNumber 
Positions of some data elements are indicated using a position offset with the data element’s size. This data 
type allows this information to be stored as a single entity. Table 2 shows the positionNumber encoding. 
Table 2 — positionNumber encoding 
Byte 
position 
Field length 
bytes 
Content 
Encoded as 
0 to 3 

Offset to data element in bytes 
uInt32Number 
4 to 7 

Size of data element in bytes 
uInt32Number 
 
4.5 response16Number 
A response16Number is an 8-byte value, used to associate a normalized device code with a measurement 
value, where byte usage shall be assigned as specified in Table 3. 
Table 3 — response16Number 
Byte 
position 
Field 
length 
bytes 
Content 
Encoded as 
0 to 1 

16-bit number in the interval [DeviceMin to DeviceMax]a 
uInt16Number 
2 to 3 

Reserved, shall be zero 
 
4 to 7 

Measurement value 
s15Fixed16Number 
a 
DeviceMin is encoded as 0000h and DeviceMax is encoded as FFFFh. 
4.6 s15Fixed16Number 
An s15Fixed16Number is a fixed signed 4-byte (32-bit) quantity which has 16 fractional bits as shown in 
Table 4. 
Table 4 — s15Fixed16Number 
Number 
Encoded as 
−32 768,0 
80000000h 

00000000h 
1,0 
00010000h 
32 767 + (65 535/65 536) 
7FFFFFFFh

4.7 u16Fixed16Number 
A u16Fixed16Number is a fixed unsigned 4-byte (32-bit) quantity having 16 fractional bits as shown in Table 5. 
Table 5 — u16Fixed16Number 
Number 
Encoded as 

00000000h 
1,0 
00010000h 
65 535 + (65 535/65 536) 
FFFFFFFFh 
 
4.8 u1Fixed15Number 
A u1Fixed15Number is a fixed unsigned 2-byte (16-bit) quantity having15 fractional bits as shown in Table 6. 
Table 6 — u1Fixed15Number 
Number 
Encoded as 

0000h 
1,0 
8000h 
1 + (32 767/32 768) 
FFFFh 
 
4.9 u8Fixed8Number 
A u8Fixed8Numberfixed is an unsigned 2-byte (16-bit) quantity having 8 fractional bits as shown in Table 7. 
Table 7 — u8Fixed8Number 
Number 
Encoded as 

0000h 
1,0 
0100h 
255 + (255/256) 
FFFFh 
4.10 uInt16Number 
A uInt16Number is an unsigned 2-byte (16-bit) integer. 
4.11 uInt32Number 
A uInt32Number is an unsigned 4-byte (32-bit) integer. 
4.12 uInt64Number 
A uInt64Number is an unsigned 8-byte (64-bit) integer. 
4.13 uInt8Number 
A uInt8Number is an unsigned 1-byte (8-bit) integer.