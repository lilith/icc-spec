# 5.3.9 uInt8Number

File Format for Color Profiles
© 2001 ICC
– 8 –
Spec ICC.1:2001-04
5.3.3  s15Fixed16Number
This type represents a fixed signed 4-byte/32-bit quantity which has 16 fractional bits. An example of this
encoding is:
5.3.4  u16Fixed16Number
This type represents a fixed unsigned 4-byte/32-bit quantity which has 16 fractional bits. An example of
this encoding is:
5.3.5  u8Fixed8Number
This type represents a fixed unsigned 2-byte/16-bit quantity which has 8 fractional bits. An example of this
encoding is:
5.3.6  uInt16Number
This type represents a generic unsigned 2-byte/16-bit quantity.
5.3.7  uInt32Number
This type represents a generic unsigned 4-byte/32-bit quantity.
5.3.8  uInt64Number
This type represents a generic unsigned 8-byte/64-bit quantity.
5.3.9  uInt8Number
This type represents a generic unsigned 1-byte/8-bit quantity.
Table 3 — s15Fixed16Number
-32768.0
80000000h

00000000h
1.0
00010000h 
32767 + (65535/65536)
7FFFFFFFh
Table 4 — u16Fixed16Number

00000000h
1.0
00010000h 
65535 + (65535/65536)
FFFFFFFFh
Table 5 — u8Fixed8Number

0000h
1.0
0100h
255 + (255/256)
FFFFh

File Format for Color Profiles
© 2001 ICC
– 9 –
Spec ICC.1:2001-04
5.3.10  XYZNumber
This type represents a set of three fixed signed 4-byte/32-bit quantities used to encode CIEXYZ tristimulus
values where byte usage is assigned as follows: 
For relative tristimulus values, the XYZNumbers are scaled such that a perfect reflecting diffuser has a Y
value of 1.0 and not 100.0. Tristimulus values must be non-negative.
5.3.11  Seven-bit ASCII
Table 6 — XYZNumber
Byte
Offset
Content
Encoded as...
0..3
CIE X
s15Fixed16Number
4..7
CIE Y
s15Fixed16Number
8..11
CIE Z
s15Fixed16Number 
Table 7 — Hexadecimal
Hexadecimal

nul

soh

stx

etx

eot

enq

ack

bel

bs

ht
0a
nl
0b
vt
0c
np
0d
cr
0e
so
0f
si

dle

dc1

dc2

dc3

dc4

nak

syn

etb

can

em
1a
sub
1b
esc
1c
fs
1d
gs
1e
rs
1f
us

sp

!

“

#

$

%

&

‘

(

)
2a
*
2b
+
2c
,
2d
-
2e
.
2f
/

3a
:
3b
;
3c
<
3d
=
3e
>
3f
?

@

A

B

C

D

E

F

G

H

I
4a
J
4b
K
4c
L
4d
M
4e
N
4f
O

P

Q

R

S

T

U

V

W

X

Y
5a
Z
5b
[
5c
\
5d
]
5e
^
5f
_

`

a

b

c

d

e

f

g

h

i
6a
j
6b
k
6c
l
6d
m
6e
n
6f
o

p

q

r

s

t

u

v

w

x

y
7a
z
7b
{
7c
|
7d
}
7e
~
7f
del