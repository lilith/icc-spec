# 6 Requirements

File Format for Color Profiles
© 2001 ICC
– 10 –
Spec ICC.1:2001-04
 
6  Requirements
An ICC profile shall include the following elements, in the order shown below in Figure 2, as a single file.
Table 8 — Decimal
Decimal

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

nl

vt

np

cr

so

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

sub

esc

fs

gs

rs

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

*

+

,

-

.

/

:

;

<

=

>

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

J

K

L

M

N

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

Z

[

\

]

^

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

j

k

l

m

n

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

z

{

|

}

~

del

File Format for Color Profiles
© 2001 ICC
– 11 –
Spec ICC.1:2001-04
Figure 2 —  Profile map
First, the 128-byte file header as defined in 6.1.
Second, the tag table as defined in 6.2.
Third, the tag data elements in accordance with the requirements of 6.3, 6.4 and 6.5.
The information necessary to understand and create the Tag Element Data is arranged within this specifi-
cation as follows. Each class, and subclass, of device (e.g.: input, RGB) requires the use of specific tags
and allows other optional tags. These relationships are described in 6.3. Tags themselves are described in
6.4. However tag descriptions draw upon a series of commonly used “tag types” which are defined in 6.5.
The definition of the basic number types used for data encoding are found in 5.3.
All profile data must be encoded as big-endian.
All color spaces used in this specification shall be in accordance with Annex A. 
Profile
Tag 
Tagged
Element
Data
Table
Header
128 bytes
Sig
Size
Tag Count
4 bytes
12 bytes for
various sizes
each tag

File Format for Color Profiles
© 2001 ICC
– 12 –
Spec ICC.1:2001-04
6.1   Header description
The profile header provides the necessary information to allow a receiving system to properly search and
sort ICC profiles.  Table 9 gives the byte position, content and encoding of the profile header.
This header provides a set of parameters at the beginning of the profile format. For color transformation
profiles, the device profile dependent fields are set to zero if irrelevant. Having a fixed length header allows
for performance enhancements in the profile searching and sorting operations.
6.1.1  Profile size
The total size of the profile in bytes.
Table 9 — Header
Byte
Offset
Content
Encoded as...
0..3
Profile size
uInt32Number
4..7
CMM Type signature
see below
8..11
Profile version number
see below
12..15
Profile/Device Class signature
see below
16..19
Color space of data (possibly a derived space) [i.e. 
“the canonical input space”]
see below
20..23
Profile Connection Space (PCS) [i.e. “the canonical 
output space”]
see below
24..35
Date and time this profile was first created
dateTimeNumber
36..39
‘acsp’ (61637370h) profile file signature
40..43
Primary Platform signature 
see below
44..47
Flags to indicate various options for the CMM such as 
distributed processing and caching options
see below
48..51
Device manufacturer of the device for which this 
profile is created
see below
52..55
Device model of the device for which this profile is 
created
see below
56..63
Device attributes unique to the particular device setup 
such as media type
see below
64..67
Rendering Intent
see below
68..79
The XYZ values of the illuminant of the Profile Con-
nection Space. This must correspond to D50. It is 
explained in more detail in A.1.
XYZNumber
80..83
Profile Creator signature
see below
84..127
44 bytes reserved for future expansion