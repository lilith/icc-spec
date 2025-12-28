# 4.2.6.2 Compact padding

When sparse matrices are encoded in a profile they shall be compacted so that the index and data padding 
result in the matrix entry data values and the end of the sparse matrix being aligned on a 4 byte boundary.

NOTE 
Compact padding can result in variability in the size of individual sparse matrices in a sparse matrix 
array or sparse matrix LUT.