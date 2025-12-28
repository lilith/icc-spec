# 10.12.5 Matrix

The matrix is organized as a 3  4 array. The elements appear in order from e1e12. The matrix elements are 
each s15Fixed16Numbers. 
array  

e
e
e
e
e
e
e
e
e
e
e
e


 
(16) 
The matrix is used to convert data to a different colour space, according to the following equation: 
൥
ܻଵ
ܻଶ
ܻଷ
൩ൌ൥
݁ଵ
݁ଶ
݁ଷ
݁ସ
݁ହ
݁଺
݁଻
଼݁
݁ଽ
൩൥
ܺଵ
ܺଶ
ܺଷ
൩൅൥
݁ଵ଴
݁ଵଵ
݁ଵଶ

(17) 
The range of input values X1, X2 and X3 is 0,0 to 1,0. The resultant values Y1, Y2 and Y3 shall be clipped to the 
range 0,0 to 1,0 and used as inputs to the “B” curves. 
10.12.6 “B” curves 
There are the same number of “B” curves as there are output channels. The curves are stored sequentially, with 
00h bytes used for padding between them if needed. Each “B” curve is stored as an embedded curveType or a 
parametricCurveType (see 10.5 or 10.16). The length is as indicated by the convention of the respective curve 
type. Note that the entire tag type, including the tag type signature and reserved bytes, are included for each 
curve. 
10.13 lutBToAType