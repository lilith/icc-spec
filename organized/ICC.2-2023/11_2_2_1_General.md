# 11.2.2.1 General

The Curve Set element encodes multiple one‐dimensional curves. The encoding is shown in Table 107. 
Table 107 — curveSetElement encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

‘cvst’ (63767374h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…9 

Number of input channels (P) 
uInt16Number 
10…11 

Number of output channels (Q) 
uInt16Number 
12..11+8P 
8P 
Curve positions (offset and size) 
positionNumber[…] 
12+8P to end 
  
Data 
  
Encoding values for both input and output channels is for consistency with other processing elements. 
Since each one‐dimensional curve maps a single input to a single output, the number of outputs shall be 
the same as the number of inputs. Thus, the number of output channels (Q) shall be the same value as the 
number of input channels (P). 
The output value for an input shall be specified by the first segment in the segment list that contains that 
input. Successive break‐points shall not be decreasing. 
Each channel shall have a curve position element. Offset locations are relative to the start of the 
containing curveSetElement. Thus the offset of first stored curve in the curve set shall be 12+8P. 
The one‐dimensional curves are stored sequentially. Each curve shall start on a 4‐byte boundary. To 
achieve this, each curve shall be followed by up to three 00h pad bytes as needed.

It is permitted to share data between one‐dimensional curves. For example, the offsets for some one‐
dimensional curves can be identical. 
Each curve can be defined by a singleSampledCurve, sampledCalculatorCurve or a segmentedCurve. 
 
 
11.2.2.2 singleSampledCurve 
The singleSampledCurve curve type allows for efficiently defining a single sampled curve segment with 
simple endpoint extension parameters. The encoding of an extended CLUT Element is defined in 
Table 108. 
Table 108 — singleSampledCurve segment encoding 
Byte position 
Field 
length 
(bytes) 
Content 
Encoded as… 
0…3 

'sngf' (736e6766h) type signature 
  
4…7 

Reserved, shall be 0 
  
8…11 

Number of data entries(N) 
uInt32Number 
12..15 

Input value of first entry(F) 
float32Number 
16..19 

Input value of last entry(L) 
float32Number 
20..21 

Lookup extension type(E) 
uInt16Number 
22..23 

Data encoding type 
uInt16Number as a 
valueEncodingType 
24…end 
  
Data 
Defined by data encoding 
type 
The number of Data entries shall be greater than or equal to two. The first Data entry shall correspond to 
the input value of the first entry. The last Data entry shall correspond to the input value of the last entry. 
The value stored for (F) shall be less than the value stored for (L). If more than two Data entries exist then 
each intermediate entry shall correspond to equidistant sampling between (F) and (L). Linear 
interpolation shall be used to determine the output value for intermediate input values. 
The Lookup extension type defines how to determine output values for input values that are less than (F) 
or greater than (L). 
If the lookup extension type (E) is zero (0) then clipping shall be performed by using the value of the first 
entry if the input value is less than (F) or using the value of the last entry if the input value is greater than 
(L). 
IF the lookup extension type (E) is one (1) then linear extrapolation shall be used. If the input value is 
less than (F) then the output shall be determined by the corresponding output value of a line defined by 
the first and second data entries (and their corresponding input values). If the input value is greater than 
(L) then the output value shall be determined by the corresponding output value of a line defined by the 
last two data entries (and their corresponding input values). 
NOTE 
ISO 15076‐1 does not include a definition for the use of a singleSampledCurve. 
11.2.2.3 sampledCalculatorCurve  
The sampledCalculatorCurve curve type allows for the encoding of a 1‐dimensional curve as an arbitrary 
function using an embedded element of type calculatorElement.  This allows for more optimal

implementation as the embedded calculator element can be applied at transform startup to populate a 
sampled 1‐dimensional lookup table that is then used for performing curve transforms.   
This provides the mechanism to leverage the features of calculator elements for defining 1‐dimensional 
transforms while retaining the transform performance of applying a sampled lookup table. 
The encoding of a sampledCalculatorCurve is shown in table A. 
Table 109 – sampledCalculatorCurve encoding 
Byte Position 
Field 
Length 
(bytes) 
Content 
Encoded as… 
0..3 

‘clcf’ (636c6366h) type signature 
 
4..7 

Reserved, must be set to 0 
 
8..12 

Recommended number of interpolation 
samples for the curve (R) 
uInt32Number 
12..15  

Starting input range value of curve (S) 
float32Number 
16..19 

Ending input range value of curve (E) 
float32Number