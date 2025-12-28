# 10.13.3 Matrix

The matrix is organized as a 3  4 array. The elements of the matrix appear in the type in order from e1 to e12. 
The matrix elements are each s15Fixed16Numbers.  
array  [e1, e2, e3, e4, e5, e6, e7, e8 ,e9 ,e10, e11, e12] 
(18) 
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

(19) 
The range of input values X1, X2 and X3 is 0,0 to 1,0. The resultant values Y1, Y2 and Y3 shall be clipped to the 
range 0,0 to 1,0 and used as inputs to the “M” curves. 
The matrix is permitted only if the number of output channels, or “M” curves, is 3. 
10.13.4 “M” curves 
There are the same number of “M” curves as there are input channels. The curves are stored sequentially, with 
00h bytes used for padding between them if needed. Each “M” curve is stored as an embedded curveType or 
a parametricCurveType (see 10.5 or 10.16). The length is as indicated by the convention of the proper curve 
type. Note that the entire tag type, including the tag type signature and reserved bytes, are included for each 
curve. The “M” curves may only be used when the matrix is used.