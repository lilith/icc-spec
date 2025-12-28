# 6.3.4.1 DeviceLink Proﬁle

This profile represents a one-way link or connection between devices. It does not
represent any device model nor can it be embedded into images.
The single AToB0Tag may contain any of the four possible rendering
intents. The rendering intent used is indicated in the header of the profile.
The AToB0Tag represents a device model described in clause 6.5.4
'lut16Type' or clause 6.5.5 'lut8Type'. This tag provides the parameter data for an
algorithm that includes a 3x3 matrix, a set of non-interdependent per-channel
tone reproduction curves, a multidimensional lookup table and a set of non-
interdependent per-channel linearization curves. The algorithmic details of this
model and the intent of each tag is given later in clauses 6.5.4 'lut16Type' and
6.5.5 'lut8Type' that specify the general lookup table tag element structures. This
is a pre-evaluated transform that cannot be undone.
The color space of data in the DeviceLink profile will be the same as the
color space of the data of the first profile in the sequence. The profile connection
space will be the same as the color space of the data of the last profile in the
sequence.