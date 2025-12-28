# 6.2.4 Tag Data Requirements

All tag data is required to start on a 4-byte boundary (relative to the start of the
profile header) so that a tag starting with a 32 bit value will be properly aligned
without the tag handler needing to know the contents of the tag. This means that
the low 2 bits of the beginning offset must be 0. The element size should be for
actual data and must not include padding at the end of the tag data.The header
is the first element in the file structure encompassing the first 128 bytes. This is
immediately followed by the tag table. Tag data elements make up the rest of the
file structures. There may be any number of tags and no particular order is
required for the data of the tags. Each tag may have any size (up to the limit
imposed by the 32 bit offsets). Exactly which tags are required or optional with
which profiles is described under sub-clause 6.3 'Device Profile Requirements'.