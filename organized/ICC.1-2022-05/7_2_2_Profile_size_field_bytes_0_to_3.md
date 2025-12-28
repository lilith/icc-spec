# 7.2.2 Profile size field (bytes 0 to 3)

The value in the profile size field shall be the exact size obtained by combining the profile header, the tag table, 
and the tagged element data, including the pad bytes for the last tag. It shall be encoded as a ulnt32Number.