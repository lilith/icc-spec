# 2.0 See “Advanced Color Imaging on the Mac OS”, Apple Computer 1995,

for more information about picture comments.
B.2   Embedding ICC Proﬁles in EPS Files
There are two places within EPS files that embedding International Color
Consortium (ICC) profiles are appropriate. 1) Associated with a screen preview.
2) Associated with the page description. Embedding ICC profiles within a screen
preview is necessary so that applications using this screen preview to display a
representation of the EPS page description can do so with accurate colors.
Embedding ICC profiles within a page description is necessary so that
sophisticated applications, such as OPI server software, can perform color
conversions along with image replacement. For general information concerning
PostScript's Document Structuring Conventions (DSC), the EPS file format, or
specific PostScript operators, see the PostScript Language Reference Manual,
second edition.
1) There are a variety of different methods of storing a screen preview
within an EPS file depending on the intended environment. For cross platform
applications with embedded ICC profiles, TIFF screen previews are
recommended. The TIFF format has been extended to support the embedding of
ICC profiles. ICC profiles can also be embedded in a platform specific manner.
For example on the Macintosh, Apple has defined a method for embedding ICC
profiles in PICT files, see clause B.1 Embedding ICC Profiles in PICT Files.
Note that a given page description may use multiple distinct color spaces.
In such cases, color conversions must be performed to a single color space to
associate with the screen preview.
2) ICC profiles can also be embedded in the page description portion of
an EPS file using the%%BeginICCProfile / %%EndICCProfile comments. This
convention is defined as follows.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex Annex B : Embedding Proﬁles
%%BeginICCProfile:  <profileid> <numberof> [<type> [<bytesorlines>]]
 <profileid> ::= <text> (Profile ID)
<numberof> ::= <int> (Lines or physical bytes)
<type> ::= Hex | ASCII (Type of data)
<bytesorlines> ::= Bytes | Lines  (Read in bytes or lines)
%%EndICCProfile                         (no keywords)
These comments are designed to provide information about embedded
ICC profiles.  If the type argument is missing, ASCII data is assumed.  ASCII
refers to an ASCII base-85 representation of the data.  If the bytesorlines
argument is missing, <numberof> shall be considered to indicate bytes of data.
If <numberof> = -1, the number of bytes of data are unknown. In this case, to
skip over the profile one must read data until the encountering the
%%EndICCProfile comment.
<profileID> provides the profile's ID in order to synchronize it with
PostScript's setcolorspace and findcolorrendering operators and associated
operands (see below). Note that <numberof> indicates the bytes of physical
data, which vary from the bytes of virtual data in some cases. With hex, each
byte of virtual data is represented by two ASCII characters (two bytes of
physical data). Although the PostScript interpreter ignores white space and
percent signs in hex and ASCII data, these count toward the byte count.
Each line of profile data shall begin with a single percent sign followed by
a space (%). This makes the entire profile section a PostScript language comment
so the file can be sent directly to a printer without modification. The space
avoids confusion with the open extension mechanism associated with DSC
comments.
ICC profiles can be embedded within EPS files to allow sophisticated
applications, such as OPI server software, to extract the profiles, and to perform
color processing based on these profiles. In such situations it is desirable to
locate the page description's color space and rendering intent, since this color
space and rendering intent may need to be modified based on any color
processing. The %%BeginSetColorSpace / %%EndSetColorSpace and
%%BeginRenderingIntent / %%EndRenderingIntent comments are used
to delimit the color space and rendering intent respectively.
%%BeginSetColorSpace <profileid>
<profileid> ::= <text> (ICC Profile ID)
%%EndSetColorSpace (no keywords)

Annex Annex B : Embedding Proﬁles
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
<profileid> provides the ICC profile's ID corresponding to this color
space.  The ICC profile with this profile must have occured in the PostScript job
using the %%BeginICCProfile / %%EndICCProfile comment convention prior
to this particular %%BeginSetColorSpace comment.
An example usage is shown here for CIE 1931 (XYZ)-space with D65
white point that refers to the ICC profile with <profileid> = XYZProfile.
%%BeginSetColorSpace XYZProfile
[/CIEBasedABC <<
/WhitePoint [0.9505 1 1.0890]
/RangeABC [0 0.9505 0 1 0 1.0890]
/RangeLMN [0 0.9505 0 1 0 1.0890]
>>] setcolorspace
%%EndSetColorSpace
Note that the setcolorspace command is included within the comments.
The PostScript enclosed in these comments shall not perform any other
operations other than setting the color space and shall have no side effects.
%%BeginRenderingIntent <profileid>
<profileid> ::= <text>            (ICC Profile ID)
%%EndRenderingIntent
<profileid> provides the ICC profile's ID corresponding to this
rendering intent.  The ICC profile with this profile must have occured in the
PostScript job using the %%BeginICCProfile / %%EndICCProfile comment
convention prior to invocation of this particular %%BeginRenderingIntent
comment.
An example usage is shown here for the the Perceptual rendering intent
that refers to the ICC profile with <profileid> = RGBProfile.
%%BeginRenderingIntent RGBProfile
/Perceptual findcolorrendering pop
/ColorRendering findresource setcolorrendering
%%EndRenderingIntent
Note that the setcolorrendering command is included within the

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex Annex B : Embedding Proﬁles
comments.  The PostScript enclosed in these comments shall not perform any
other operations other than setting the rendering intent and shall have no side
effects.
B.3   Embedding ICC Proﬁles in TIFF Files
 The discussion below assumes some familiarity with TIFF internal
structure. It is beyond the scope of this document to detail the TIFF format, and
readers are referred to the “TIFF(tm) Revision 6.0" specification, which is
available from the Adobe Corporation.
The International Color Consortium (ICC) has been assigned a private
TIFF tag for purposes of embedding ICC device profiles within TIFF image files.
This is not a required TIFF tag, and Baseline TIFF readers are not currently
required to read it. It is, however, strongly recommended that this tag be
honored.
An ICC device profile is embedded, in its entirety, as a single TIFF field or
Image File Directory (IFD) entry in the IFD containing the corresponding image
data. An IFD should contain no more than one embedded profile. A TIFF file
may contain more than one image, and so, more than one IFD. Each IFD may
have its own embedded profile. Note, however, that Baseline TIFF readers are
not required to read any IFDs beyond the first one.
The structure of the ICC Profile IFD Entry is as follows.
Like all IFD entry values, the embedded profile must begin on a word
boundary, so the Value Offset will always be an even number.
A TIFF reader should have no knowledge of the internal structure of an
embedded ICC profile and should extract the profile intact.
TABLE 68.
Byte
Offset
0-1
The TIFFTag that identiﬁes the ﬁeld = 34675(8773.H)
2-3
The ﬁeld Type = 7 = UNDEFINED (treated as 8-bit bytes).
4-7
The Count of values = the size of the embedded ICC proﬁle in
bytes.
8-11
The Value Offset = the ﬁle offset, in bytes, to the beginning of the
ICC proﬁle.

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
Annex C :  C Header File Example
This annex provides a cross-platform conditionally compilable header file for
the InterColor Profile Format.
Contact the ICC technical secretary (Clause 0.7 : Registration Authority)
for the latest version of this C header file.
/* Header file guard bands */
#ifndef ICC_H
#define ICC_H
/*****************************************************************
 Copyright (c) 1994 SunSoft, Inc.
                    Rights Reserved
Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the “Software”), to deal in the Software without restrict-
ion, including without limitation the rights to use, copy, modify,
merge, publish distribute, sublicense, and/or sell copies of the
Software, and to permit persons to whom the Software is furnished
to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NON-
INFRINGEMENT.  IN NO EVENT SHALL SUNSOFT, INC. OR ITS PARENT
COMPANY BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
OTHER DEALINGS IN THE SOFTWARE.
Except as contained in this notice, the name of SunSoft, Inc.
shall not be used in advertising or otherwise to promote the
sale, use or other dealings in this Software without written
authorization from SunSoft Inc.
******************************************************************/

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
/*
 * This version of the header file corresponds to the profile
 * specification version 3.0.1, and includes support for the
 * Named Color profile type approved August 1995.
 *
 * All header file entries are pre-fixed with “ic” to help
 * avoid name space collisions. Signatures are pre-fixed with
 * icSig.
 *
 * The structures defined in this header file were created to
 * represent a description of an ICC profile on disk. Rather
 * than use pointers a technique is used where a single byte array
 * was placed at the end of each structure. This allows us in “C”
 * to extend the structure by allocating more data than is needed
 * to account for variable length structures.
 *
 * This also ensures that data following is allocated
 * contiguously and makes it easier to write and read data from
 * the file.
 *
 * For example to allocate space for a 256 count length UCR
 * and BG array, and fill the allocated data.  Note strlen + 1
 * to remember NULL terminator.
 *
icUcrBgCurve
*ucrCurve, *bgCurve;
int
ucr_nbytes, bg_nbytes, string_bytes;
icUcrBg
*ucrBgWrite;
char
ucr_string[100], *ucr_char;
strcpy(ucr_string, “Example ucrBG curves”);
ucr_nbytes = sizeof(icUInt32Number) +
(UCR_CURVE_SIZE * sizeof(icUInt16Number));
bg_nbytes = sizeof(icUInt32Number) +
                (BG_CURVE_SIZE * sizeof(icUInt16Number));
string_bytes = strlen(ucr_string) + 1;
ucrBgWrite = (icUcrBg *)malloc(
(ucr_nbytes + bg_nbytes + string_bytes));
ucrCurve = (icUcrBgCurve *)ucrBgWrite->data;
ucrCurve->count = UCR_CURVE_SIZE;
for (i=0; i<ucrCurve->count; i++)
ucrCurve->curve[i] = (icUInt16Number)i;

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
bgCurve = (icUcrBgCurve *)((char *)ucrCurve + ucr_nbytes);
bgCurve->count = BG_CURVE_SIZE;
for (i=0; i<bgCurve->count; i++)
bgCurve->curve[i] = 255 - (icUInt16Number)i;
ucr_char = (char *)((char *)bgCurve + bg_nbytes);
memcpy(ucr_char, ucr_string, string_bytes);
 *
 */
/*
 * Many of the structures contain variable length arrays. This
 * is represented by the use of the convention.
 *
 *
type
data[icAny];
 */
/*------------------------------------------------------------------------*/
/*
 * Defines used in the specification
 */
#define icMagicNumber
0x61637370L/* ‘acsp’ */
#define icVersionNumber
0x02000000L/* 2.0, BCD */
/* Screening Encodings */
#define icPrtrDefaultScreensFalse0x00000000L/* Bit position 0 */
#define icPrtrDefaultScreensTrue 0x00000001L/* Bit position 0 */
#define icLinesPerInch
   0x00000002L/* Bit position 1 */
#define icLinesPerCm
   0x00000000L/* Bit position 1 */
/*
 * Device attributes, currently defined values correspond
 * to the low 4 bytes of the 8 byte attribute quantity, see
 * the header for their location.
 */
#define icReflective
0x00000000L/* Bit position 0 */
#define icTransparency
0x00000001L/* Bit position 0 */
#define icGlossy
0x00000000L/* Bit position 1 */
#define icMatte
0x00000002L/* Bit position 1 */
/*
 * Profile header flags, the low 16 bits are reserved for consortium

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
 * use.
 */
#define icEmbeddedProfileFalse
0x00000000L/* Bit position 0 */
#define icEmbeddedProfileTrue
0x00000001L/* Bit position 0 */
#define icUseAnywhere
0x00000000L/* Bit position 1 */
#define icUseWithEmbeddedDataOnly 0x00000002L/* Bit position 1 */
/* Ascii or Binary data */
#define icAsciiData
0x00000000L/* Used in dataType */
#define icBinaryData
0x00000001L
/*
 * Define used to indicate that this is a variable length array
 */
#define icAny

/*------------------------------------------------------------------------*/
/*
 * Use this area to translate platform definitions of long
 * etc into icXXX form. The rest of the header uses the icXXX
 * typedefs. Signatures are 4 byte quantities.
 */
#ifdef __sgi
#include “sgidefs.h”
typedef __int32_t
icSignature;
/*
 * Number definitions
 */
/* Unsigned integer numbers */
typedef unsigned char
icUInt8Number;
typedef unsigned short
icUInt16Number;
typedef __uint32_t
icUInt32Number;
typedef __uint32_t
icUInt64Number[2];
/* Signed numbers */
typedef char
icInt8Number;
typedef short
icInt16Number;
typedef __int32_t
icInt32Number;
typedef __int32_t
icInt64Number[2];

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
/* Fixed numbers */
typedef __int32_t
icS15Fixed16Number;
typedef
__uint32_ticU16Fixed16Number;
#endif /* Silicon Graphics */
#if defined(sun) || defined(__sun)/* 32-bit Solaris, SunOS */
typedef long
icSignature;
/*
 * Number definitions
 */
/* Unsigned integer numbers */
typedef unsigned char
icUInt8Number;
typedef unsigned short
icUInt16Number;
typedef unsigned long
icUInt32Number;
typedef unsigned long
icUInt64Number[2];
/* Signed numbers */
typedef char
icInt8Number;
typedef short
icInt16Number;
typedef long
icInt32Number;
typedef long
icInt64Number[2];
/* Fixed numbers */
typedef long
icS15Fixed16Number;
typedef unsigned long
icU16Fixed16Number;
#endif
/* 32-bit Solaris, SunOS */
/*------------------------------------------------------------------------*/
/* public tags and sizes */
typedef enum {
    icSigAToB0Tag
= 0x41324230L,/* ‘A2B0’ */
    icSigAToB1Tag
= 0x41324231L,/* ‘A2B1’ */
    icSigAToB2Tag
= 0x41324232L,/* ‘A2B2’ */
    icSigBlueColorantTag
= 0x6258595AL,/* ‘bXYZ’ */
    icSigBlueTRCTag
= 0x62545243L,/* ‘bTRC’ */
    icSigBToA0Tag
= 0x42324130L,/* ‘B2A0’ */
    icSigBToA1Tag
= 0x42324131L,/* ‘B2A1’ */
    icSigBToA2Tag
= 0x42324132L,/* ‘B2A2’ */
    icSigCalibrationDateTimeTag
= 0x63616C74L,/* ‘calt’ */

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
    icSigCharTargetTag
= 0x74617267L,/* ‘targ’ */
    icSigCopyrightTag
= 0x63707274L,/* ‘cprt’ */
    icSigDeviceMfgDescTag
= 0x646D6E64L,/* ‘dmnd’ */
    icSigDeviceModelDescTag
= 0x646D6464L,/* ‘dmdd’ */
    icSigGamutTag
= 0x67616D74L,/* ‘gamt ‘ */
    icSigGrayTRCTag
= 0x6b545243L,/* ‘kTRC’ */
    icSigGreenColorantTag
= 0x6758595AL,/* ‘gXYZ’ */
    icSigGreenTRCTag
= 0x67545243L,/* ‘gTRC’ */
    icSigLuminanceTag
= 0x6C756d69L,/* ‘lumi’ */
    icSigMeasurementTag
= 0x6D656173L,/* ‘meas’ */
    icSigMediaBlackPointTag
= 0x626B7074L,/* ‘bkpt’ */
    icSigMediaWhitePointTag
= 0x77747074L,/* ‘wtpt’ */
    icSigNamedColorTag
= 0x6E636f6CL,/* ‘ncol’
 * OBSOLETE, use ncl2 */
    icSigPreview0Tag
= 0x70726530L,/* ‘pre0’ */
    icSigPreview1Tag
= 0x70726531L,/* ‘pre1’ */
    icSigPreview2Tag
= 0x70726532L,/* ‘pre2’ */
    icSigProfileDescriptionTag
= 0x64657363L,/* ‘desc’ */
    icSigProfileSequenceDescTag
= 0x70736571L,/* ‘pseq’ */
    icSigPs2CRD0Tag
= 0x70736430L,/* ‘psd0’ */
    icSigPs2CRD1Tag
= 0x70736431L,/* ‘psd1’ */
    icSigPs2CRD2Tag
= 0x70736432L,/* ‘psd2’ */
    icSigPs2CRD3Tag
= 0x70736433L,/* ‘psd3’ */
    icSigPs2CSATag
= 0x70733273L,/* ‘ps2s’ */
    icSigPs2RenderingIntentTag
= 0x70733269L,/* ‘ps2i’ */
    icSigRedColorantTag
= 0x7258595AL,/* ‘rXYZ’ */
    icSigRedTRCTag
= 0x72545243L,/* ‘rTRC’ */
    icSigScreeningDescTag
= 0x73637264L,/* ‘scrd’ */
    icSigScreeningTag
= 0x7363726EL,/* ‘scrn’ */
    icSigTechnologyTag
= 0x74656368L,/* ‘tech’ */
    icSigUcrBgTag
= 0x62666420L,/* ‘bfd ‘ */
    icSigViewingCondDescTag
= 0x76756564L,/* ‘vued’ */
    icSigViewingConditionsTag
= 0x76696577L,/* ‘view’ */
    icSigNamedColor2Tag
= 0x6E636C32L,/* ‘ncl2’ */
    icMaxEnumTag
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icTagSignature;
/* technology signature descriptions */
typedef enum {
    icSigDigitalCamera
= 0x6463616DL,/* ‘dcam’ */
    icSigFilmScanner
= 0x6673636EL,/* ‘fscn’ */
    icSigReflectiveScanner
= 0x7273636EL,/* ‘rscn’ */
    icSigInkJetPrinter
= 0x696A6574L,/* ‘ijet’ */

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
    icSigThermalWaxPrinter
= 0x74776178L,/* ‘twax’ */
    icSigElectrophotographicPrinter
= 0x6570686FL,/* ‘epho’ */
    icSigElectrostaticPrinter
= 0x65737461L,/* ‘esta’ */
    icSigDyeSublimationPrinter
= 0x64737562L,/* ‘dsub’ */
    icSigPhotographicPaperPrinter
= 0x7270686FL,/* ‘rpho’ */
    icSigFilmWriter
= 0x6670726EL,/* ‘fprn’ */
    icSigVideoMonitor
= 0x7669646DL,/* ‘vidm’ */
    icSigVideoCamera
= 0x76696463L,/* ‘vidc’ */
    icSigProjectionTelevision
= 0x706A7476L,/* ‘pjtv’ */
    icSigCRTDisplay
= 0x43525420L,/* ‘CRT ‘ */
    icSigPMDisplay
= 0x504D4420L,/* ‘PMD ‘ */
    icSigAMDisplay
= 0x414D4420L,/* ‘AMD ‘ */
    icSigPhotoCD
= 0x4B504344L,/* ‘KPCD’ */
    icSigPhotoImageSetter
= 0x696D6773L,/* ‘imgs’ */
    icSigGravure
= 0x67726176L,/* ‘grav’ */
    icSigOffsetLithography
= 0x6F666673L,/* ‘offs’ */
    icSigSilkscreen
= 0x73696C6BL, /* ‘silk’ */
    icSigFlexography
= 0x666C6578L,/* ‘flex’ */
    icMaxEnumTechnology
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icTechnologySignature;
/* type signatures */
typedef enum {
    icSigCurveType
= 0x63757276L,/* ‘curv’ */
    icSigDataType
= 0x64617461L,/* ‘data’ */
    icSigDateTimeType
= 0x6474696DL,/* ‘dtim’ */
    icSigLut16Type
= 0x6d667432L,/* ‘mft2’ */
    icSigLut8Type
= 0x6d667431L,/* ‘mft1’ */
    icSigMeasurementType
= 0x6D656173L,/* ‘meas’ */
    icSigNamedColorType
= 0x6E636f6CL,/* ‘ncol’
 * OBSOLETE, use ncl2 */
    icSigProfileSequenceDescType
= 0x70736571L,/* ‘pseq’ */
    icSigS15Fixed16ArrayType
= 0x73663332L,/* ‘sf32’ */
    icSigScreeningType
= 0x7363726EL,/* ‘scrn’ */
    icSigSignatureType
= 0x73696720L,/* ‘sig ‘ */
    icSigTextType
= 0x74657874L,/* ‘text’ */
    icSigTextDescriptionType
= 0x64657363L,/* ‘desc’ */
    icSigU16Fixed16ArrayType
= 0x75663332L,/* ‘uf32’ */
    icSigUcrBgType
= 0x62666420L,/* ‘bfd ‘ */
    icSigUInt16ArrayType
= 0x75693136L,/* ‘ui16’ */
    icSigUInt32ArrayType
= 0x75693332L,/* ‘ui32’ */
    icSigUInt64ArrayType
= 0x75693634L,/* ‘ui64’ */
    icSigUInt8ArrayType
= 0x75693038L,/* ‘ui08’ */

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
    icSigViewingConditionsType
= 0x76696577L,/* ‘view’ */
    icSigXYZType
= 0x58595A20L,/* ‘XYZ ‘ */
    icSigXYZArrayType
= 0x58595A20L,/* ‘XYZ ‘ */
    icSigNamedColor2Type
= 0x6E636C32L,/* ‘ncl2’ */
    icMaxEnumType
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icTagTypeSignature;
/*
 * Color Space Signatures
 * Note that only icSigXYZData and icSigLabData are valid
 * Profile Connection Spaces (PCSs)
 */
typedef enum {
    icSigXYZData
= 0x58595A20L,/* ‘XYZ ‘ */
    icSigLabData
= 0x4C616220L,/* ‘Lab ‘ */
    icSigLuvData
= 0x4C757620L,/* ‘Luv ‘ */
    icSigYCbCrData
= 0x59436272L,/* ‘YCbr’ */
    icSigYxyData
= 0x59787920L,/* ‘Yxy ‘ */
    icSigRgbData
= 0x52474220L,/* ‘RGB ‘ */
    icSigGrayData
= 0x47524159L,/* ‘GRAY’ */
    icSigHsvData
= 0x48535620L,/* ‘HSV ‘ */
    icSigHlsData
= 0x484C5320L,/* ‘HLS ‘ */
    icSigCmykData
= 0x434D594BL,/* ‘CMYK’ */
    icSigCmyData
= 0x434D5920L,/* ‘CMY ‘ */
    icMaxEnumData
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icColorSpaceSignature;
/* profileClass enumerations */
typedef enum {
    icSigInputClass
= 0x73636E72L,/* ‘scnr’ */
    icSigDisplayClass
= 0x6D6E7472L,/* ‘mntr’ */
    icSigOutputClass
= 0x70727472L,/* ‘prtr’ */
    icSigLinkClass
= 0x6C696E6BL,/* ‘link’ */
    icSigAbstractClass
= 0x61627374L,/* ‘abst’ */
    icSigColorSpaceClass
= 0x73706163L,/* ‘spac’ */
    icSigNamedColorClass
= 0x6e6d636cL,/* ‘nmcl’ */
    icMaxEnumClass
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icProfileClassSignature;
/* Platform Signatures */
typedef enum {
    icSigMacintosh
= 0x4150504CL,/* ‘APPL’ */
    icSigMicrosoft
= 0x4D534654L,/* ‘MSFT’ */

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
    icSigSolaris
= 0x53554E57L,/* ‘SUNW’ */
    icSigSGI
= 0x53474920L,/* ‘SGI ‘ */
    icSigTaligent
= 0x54474E54L,/* ‘TGNT’ */
    icMaxEnumPlatform
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icPlatformSignature;
/*------------------------------------------------------------------------*/
/*
 * Other enums
 */
/* Measurement Flare, used in the measurmentType tag */
typedef enum {
    icFlare0
= 0x00000000L,/* 0% flare */
    icFlare100
= 0x00000001L,/* 100% flare */
    icMaxFlare
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icMeasurementFlare;
/* Measurement Geometry, used in the measurmentType tag */
typedef enum {
    icGeometryUnknown
= 0x00000000L,/* Unknown geometry */
    icGeometry045or450
= 0x00000001L,/* 0/45 or 45/0 */
    icGeometry0dord0
= 0x00000002L,/* 0/d or d/0 */
    icMaxGeometry
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icMeasurementGeometry;
/* Rendering Intents, used in the profile header */
typedef enum {
    icPerceptual
= 0,
    icRelativeColorimetric
= 1,
    icSaturation
= 2,
    icAbsoluteColorimetric
= 3,
    icMaxEnumIntent
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icRenderingIntent;
/* Different Spot Shapes currently defined, used for screeningType */
typedef enum {
    icSpotShapeUnknown
= 0,
    icSpotShapePrinterDefault
= 1,
    icSpotShapeRound
= 2,
    icSpotShapeDiamond
= 3,
    icSpotShapeEllipse
= 4,
    icSpotShapeLine
= 5,

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
    icSpotShapeSquare
= 6,
    icSpotShapeCross
= 7,
    icMaxEnumSpot
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icSpotShape;
/* Standard Observer, used in the measurmentType tag */
typedef enum {
    icStdObsUnknown
= 0x00000000L,/* Unknown observer */
    icStdObs1931TwoDegrees
= 0x00000001L,/* 1931 two degrees */
    icStdObs1964TenDegrees
= 0x00000002L,/* 1961 ten degrees */
    icMaxStdObs
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icStandardObserver;
/* Pre-defined illuminants, used in measurement and viewing conditions type */
typedef enum {
    icIlluminantUnknown
= 0x00000000L,
    icIlluminantD50
= 0x00000001L,
    icIlluminantD65
= 0x00000002L,
    icIlluminantD93
= 0x00000003L,
    icIlluminantF2
= 0x00000004L,
    icIlluminantD55
= 0x00000005L,
    icIlluminantA
= 0x00000006L,
    icIlluminantEquiPowerE
= 0x00000007L,/* Equi-Power (E) */
    icIlluminantF8
= 0x00000008L,
    icMaxEnumIluminant
= 0xFFFFFFFFL/* enum = 4 bytes max */
} icIlluminant;
/*------------------------------------------------------------------------*/
/*
 * Arrays of numbers
 */
/* Int8 Array */
typedef struct {
    icInt8Number
data[icAny];/* Variable array of values */
} icInt8Array;
/* UInt8 Array */
typedef struct {
    icUInt8Number
data[icAny];/* Variable array of values */
} icUInt8Array;

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
/* uInt16 Array */
typedef struct {
    icUInt16Number
data[icAny];/* Variable array of values */
} icUInt16Array;
/* Int16 Array */
typedef struct {
    icInt16Number
data[icAny];/* Variable array of values */
} icInt16Array;
/* uInt32 Array */
typedef struct {
    icUInt32Number
data[icAny];/* Variable array of values */
} icUInt32Array;
/* Int32 Array */
typedef struct {
    icInt32Number
data[icAny];/* Variable array of values */
} icInt32Array;
/* UInt64 Array */
typedef struct {
    icUInt64Number
data[icAny];/* Variable array of values */
} icUInt64Array;
/* Int64 Array */
typedef struct {
    icInt64Number
data[icAny];/* Variable array of values */
} icInt64Array;
/* u16Fixed16 Array */
typedef struct {
    icU16Fixed16Number
data[icAny];/* Variable array of values */
} icU16Fixed16Array;
/* s15Fixed16 Array */
typedef struct {
    icS15Fixed16Number
data[icAny];/* Variable array of values */
} icS15Fixed16Array;
/* The base date time number */
typedef struct {
    icUInt16Number
year;

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
    icUInt16Number
month;
    icUInt16Number
day;
    icUInt16Number
hours;
    icUInt16Number
minutes;
    icUInt16Number
seconds;
} icDateTimeNumber;
/* XYZ Number  */
typedef struct {
    icS15Fixed16Number
X;
    icS15Fixed16Number
Y;
    icS15Fixed16Number
Z;
} icXYZNumber;
/* XYZ Array */
typedef struct {
    icXYZNumber
data[icAny];/* Variable array of XYZ numbers */
} icXYZArray;
/* Curve */
typedef struct {
    icUInt32Number
count;
/* Number of entries */
    icUInt16Number
data[icAny];/* The actual table data, real
                                               * number is determined by count
  * Interpretation depends on how
  * data is used with a given tag.
  */
} icCurve;
/* Data */
typedef struct {
    icUInt32Number
dataFlag;/* 0 = ascii, 1 = binary */
    icInt8Number
data[icAny];/* Data, size determined from tag */
} icData;
/* lut16 */
typedef struct {
    icUInt8Number
inputChan;/* Number of input channels */
    icUInt8Number
outputChan;/* Number of output channels */
    icUInt8Number
clutPoints;/* Number of clutTable grid points */
    icInt8Number
pad;
/* Padding for byte alignment */
    icS15Fixed16Number
e00;
/* e00 in the 3 * 3 */
    icS15Fixed16Number
e01;
/* e01 in the 3 * 3 */

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
    icS15Fixed16Number
e02;
/* e02 in the 3 * 3 */
    icS15Fixed16Number
e10;
/* e10 in the 3 * 3 */
    icS15Fixed16Number
e11;
/* e11 in the 3 * 3 */
    icS15Fixed16Number
e12;
/* e12 in the 3 * 3 */
    icS15Fixed16Number
e20;
/* e20 in the 3 * 3 */
    icS15Fixed16Number
e21;
/* e21 in the 3 * 3 */
    icS15Fixed16Number
e22;
/* e22 in the 3 * 3 */
    icUInt16Number
inputEnt;/* Number of input table entries */
    icUInt16Number
outputEnt;/* Number of output table entries */
    icUInt16Number
data[icAny];/* Data follows see spec for size */
/*
 *  Data that follows is of this form
 *
 *  icUInt16Number
inputTable[inputChan][icAny];* The input table
 *  icUInt16Number
clutTable[icAny];* The clut table
 *  icUInt16Number
outputTable[outputChan][icAny];* The output table
 */
} icLut16;
/* lut8, input & output tables are always 256 bytes in length */
typedef struct {
    icUInt8Number
inputChan;/* Number of input channels */
    icUInt8Number
outputChan;/* Number of output channels */
    icUInt8Number
clutPoints;/* Number of clutTable grid points */
    icInt8Number
pad;
    icS15Fixed16Number
e00;
/* e00 in the 3 * 3 */
    icS15Fixed16Number
e01;
/* e01 in the 3 * 3 */
    icS15Fixed16Number
e02;
/* e02 in the 3 * 3 */
    icS15Fixed16Number
e10;
/* e10 in the 3 * 3 */
    icS15Fixed16Number
e11;
/* e11 in the 3 * 3 */
    icS15Fixed16Number
e12;
/* e12 in the 3 * 3 */
    icS15Fixed16Number
e20;
/* e20 in the 3 * 3 */
    icS15Fixed16Number
e21;
/* e21 in the 3 * 3 */
    icS15Fixed16Number
e22;
/* e22 in the 3 * 3 */
    icUInt8Number
data[icAny];/* Data follows see spec for size */
/*
 *  Data that follows is of this form
 *
 *  icUInt8Number
inputTable[inputChan][256];* The input table
 *  icUInt8Number
clutTable[icAny];* The clut table
 *  icUInt8Number
outputTable[outputChan][256];* The output table
 */
} icLut8;

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
/* Measurement Data */
typedef struct {
    icStandardObserver
stdObserver;/* Standard observer */
    icXYZNumber
backing;/* XYZ for backing material */
    icMeasurementGeometry
geometry;/* Measurement geometry */
    icMeasurementFlare
flare;
/* Measurement flare */
    icIlluminant
illuminant;/* Illuminant */
} icMeasurement;
/* Named color */
/*
 * icNamedColor2 takes the place of icNamedColor, approved at the
 * SIGGRAPH 95, ICC meeting.
 */
typedef struct {
    icUInt32Number
vendorFlag;/* Bottom 16 bits for IC use */
    icUInt32Number
count;
/* Count of named colors */
    icUInt32Number
nDeviceCoords;/* Number of device coordinates */
    icInt8Number
prefix[32];/* Prefix for each color name */
    icInt8Number
suffix[32];/* Suffix for each color name */
    icInt8Number
data[icAny];/* Named color data follows */
/*
 *  Data that follows is of this form
 *
 * icInt8Number
root1[32];* Root name for first color
 * icUInt16Number
pcsCoords1[icAny];* PCS coordinates of first color
 * icUInt16Number
deviceCoords1[icAny];* Device coordinates of first
color
 * icInt8Number
root2[32];* Root name for second color
 * icUInt16Number
pcsCoords2[icAny];* PCS coordinates of first color
 * icUInt16Number
deviceCoords2[icAny];* Device coordinates of first
color
 *
:
 *
:
 * Repeat for name and PCS and device color coordinates up to (count-1)
 *
 * NOTES:
 * PCS and device space can be determined from the header.
 *
 * PCS coordinates are icUInt16 numbers and are described in
 * the ICC spec. Only 16 bit L*a*b* and XYZ are allowed. The number of
 * coordinates is consistent with the headers PCS.

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
 *
 * Device coordinates are icUInt16 numbers where 0x0000 represents
 * the minimum value and 0xFFFF represents the maximum value.
 * If the nDeviceCoords value is 0 this field is not given.
 */
} icNamedColor2;
/* Profile sequence structure */
typedef struct {
    icSignature
deviceMfg;/* Device Manufacturer */
    icSignature
deviceModel;/* Decvice Model */
    icUInt64Number
attributes;/* Device attributes */
    icTechnologySignature
technology;/* Technology signature */
    icInt8Number
data[icAny];/* Descriptions text follows */
/*
 *  Data that follows is of this form, this is an icInt8Number
 *  to avoid problems with a compiler generating  bad code as
 *  these arrays are variable in length.
 *
 * icTextDescription
deviceMfgDesc;* Manufacturer text
 * icTextDescription
modelDesc;* Model text
 */
} icDescStruct;
/* Profile sequence description */
typedef struct {
    icUInt32Number
count;
/* Number of descriptions */
    icUInt8Number
data[icAny];/* Array of description struct */
} icProfileSequenceDesc;
/* textDescription */
typedef struct {
    icUInt32Number
count;
/* Description length */
    icInt8Number
data[icAny];/* Descriptions follow */
/*
 *  Data that follows is of this form
 *
 * icInt8Number
desc[count]* NULL terminated ascii string
 * icUInt32Number
ucLangCode;* UniCode language code
 * icUInt32Number
ucCount;* UniCode description length
 * icInt16Number
ucDesc[ucCount];* The UniCode description
 * icUInt16Number
scCode; * ScriptCode code
 * icUInt8Number
scCount;* ScriptCode count

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
 * icInt8Number
scDesc[67];* ScriptCode Description
 */
} icTextDescription;
/* Screening Data */
typedef struct {
    icS15Fixed16Number
frequency;/* Frequency */
    icS15Fixed16Number
angle;
/* Screen angle */
    icSpotShape
spotShape;/* Spot Shape encodings below */
} icScreeningData;
typedef struct {
    icUInt32Number
screeningFlag;/* Screening flag */
    icUInt32Number
channels;/* Number of channels */
    icScreeningData
data[icAny];/* Array of screening data */
} icScreening;
/* Text Data */
typedef struct {
    icInt8Number
data[icAny];/* Variable array of characters */
} icText;
/* Structure describing either a UCR or BG curve */
typedef struct {
    icUInt32Number
count;
/* Curve length */
    icUInt16Number
curve[icAny];/* The array of curve values */
} icUcrBgCurve;
/* Under color removal, black generation */
typedef struct {
    icInt8Number
data[icAny];/* The Ucr BG data */
/*
 *  Data that follows is of this form, this is a icInt8Number
 *  to avoid problems with a compiler generating  bad code as
 *  these arrays are variable in length.
 *
 * icUcrBgCurve
ucr;
* Ucr curve
 * icUcrBgCurve
bg;
* Bg curve
 * icInt8Number
string; * UcrBg description
 */
} icUcrBg;
/* viewingConditionsType */

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
typedef struct {
    icXYZNumber
illuminant;/* In candelas per metre sq’d */
    icXYZNumber
surround;/* In candelas per metre sq’d */
    icIlluminant
stdIluminant;/* See icIlluminant defines */
} icViewingCondition;
/*------------------------------------------------------------------------*/
/*
 * Tag Type definitions
 */
/*
 * Many of the structures contain variable length arrays. This
 * is represented by the use of the convention.
 *
 *
typedata[icAny];
 */
/* The base part of each tag */
typedef struct {
    icTagTypeSignature
sig;
/* Signature */
    icInt8Number
reserved[4];/* Reserved, set to 0 */
} icTagBase;
/* curveType */
typedef struct {
    icTagBase
base;
/* Signature, “curv” */
    icCurve
curve;
/* The curve data */
} icCurveType;
/* dataType */
typedef struct {
    icTagBase
base;
/* Signature, “data” */
    icData
data;
/* The data structure */
} icDataType;
/* dateTimeType */
typedef struct {
    icTagBase
base;
/* Signature, “dtim” */
    icDateTimeNumber
date;
/* The date */
} icDateTimeType;

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
/* lut16Type */
typedef struct {
    icTagBase
base;
/* Signature, “mft2” */
    icLut16
lut;
/* Lut16 data */
} icLut16Type;
/* lut8Type, input & output tables are always 256 bytes in length */
typedef struct {
    icTagBase
base;
/* Signature, “mft1” */
    icLut8
lut;
/* Lut8 data */
} icLut8Type;
/* Measurement Type */
typedef struct {
    icTagBase
base;
/* Signature, “meas” */
    icMeasurement
measurement;/* Measurement data */
} icMeasurementType;
/* Named color type */
/* icNamedColor2Type, replaces icNamedColorType */
typedef struct {
    icTagBase
base;
/* Signature, “ncl2” */
    icNamedColor2
ncolor; /* Named color data */
} icNamedColor2Type;
/* Profile sequence description type */
typedef struct {
    icTagBase
base;/* Signature, “pseq” */
    icProfileSequenceDesc
desc;/* The seq description */
} icProfileSequenceDescType;
/* textDescriptionType */
typedef struct {
    icTagBase
base;/* Signature, “desc” */
    icTextDescription
desc;
/* The description */
} icTextDescriptionType;
/* s15Fixed16Type */
typedef struct {
    icTagBase
base;
/* Signature, “sf32” */
    icS15Fixed16Array
data;
/* Array of values */
} icS15Fixed16ArrayType;

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
typedef struct {
    icTagBase
base;
/* Signature, “scrn” */
    icScreening
screen; /* Screening structure */
} icScreeningType;
/* sigType */
typedef struct {
    icTagBase
base;
/* Signature, “sig” */
    icSignature
signature;/* The signature data */
} icSignatureType;
/* textType */
typedef struct {
    icTagBase
base;
/* Signature, “text” */
    icText
data;
/* Variable array of characters */
} icTextType;
/* u16Fixed16Type */
typedef struct {
    icTagBase
base;
/* Signature, “uf32” */
    icU16Fixed16Array
data;
/* Variable array of values */
} icU16Fixed16ArrayType;
/* Under color removal, black generation type */
typedef struct {
    icTagBase
base;
/* Signature, “bfd “ */
    icUcrBg
data;
/* ucrBg structure */
} icUcrBgType;
/* uInt16Type */
typedef struct {
    icTagBase
base;
/* Signature, “ui16” */
    icUInt16Array
data;
/* Variable array of values */
} icUInt16ArrayType;
/* uInt32Type */
typedef struct {
    icTagBase
base;
/* Signature, “ui32” */
    icUInt32Array
data;
/* Variable array of values */
} icUInt32ArrayType;
/* uInt64Type */
typedef struct {

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
    icTagBase
base;
/* Signature, “ui64” */
    icUInt64Array
data;
/* Variable array of values */
} icUInt64ArrayType;
/* uInt8Type */
typedef struct {
    icTagBase
base;
/* Signature, “ui08” */
    icUInt8Array
data;
/* Variable array of values */
} icUInt8ArrayType;
/* viewingConditionsType */
typedef struct {
    icTagBase
base;
/* Signature, “view” */
    icViewingCondition
view;
/* Viewing conditions */
} icViewingConditionType;
/* XYZ Type */
typedef struct {
    icTagBase
base;
/* Signature, “XYZ” */
    icXYZArray
data;
/* Variable array of XYZ numbers */
} icXYZType;
/*------------------------------------------------------------------------*/
/*
 * Lists of tags, tags, profile header and profile strcuture
 */
/* A tag */
typedef struct {
    icTagSignature
sig;
/* The tag signature */
    icUInt32Number
offset; /* Start of tag relative to
 * start of header */
    icUInt32Number
size;
/* Size in bytes */
} icTag;
/* A Structure that may be used independently for a list of tags */
typedef struct {
    icUInt32Number
count;
/* Number of tags in the profile */
    icTag
tags[icAny];/* Variable array of tags */
} icTagList;
/* The Profile header */

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
typedef struct {
    icUInt32Number
size;
/* Profile size in bytes */
    icSignature
cmmId;
/* CMM for this profile */
    icUInt32Number
version;/* Format version number */
    icProfileClassSignature
deviceClass;/* Type of profile */
    icColorSpaceSignature
colorSpace;/* Color space of data */
    icColorSpaceSignature
pcs;
/* PCS, XYZ or Lab only */
    icDateTimeNumber
date;
/* Date profile was created */
    icSignature
magic;
/* icMagicNumber */
    icPlatformSignature
platform;/* Primary Platform */
    icUInt32Number
flags;
/* Various bit settings */
    icSignature
manufacturer;/* Device manufacturer */
    icUInt32Number
model;
/* Device model number */
    icUInt64Number
attributes;/* Device attributes */
    icUInt32Number
renderingIntent;/* Rendering intent */
    icXYZNumber
illuminant;/* Profile illuminant */
    icSignature
creator;/* Profile creator */
    icInt8Number
reserved[44];/* Reserved for future use */
} icHeader;
/*
 * A profile,
 * we can’t use icTagList here because its not at the end of the structure
 */
typedef struct {
    icHeader
header; /* The header */
    icUInt32Number
count;
/* Number of tags in the profile */
    icInt8Number
data[icAny];/* The tagTable and tagData */
/*
 * Data that follows is of the form
 *
 * icTag
tagTable[icAny];* The tag table
 * icInt8Number
tagData[icAny];* The tag data
 */
} icProfile;
/*------------------------------------------------------------------------*/
/* Obsolete entries */
/* icNamedColor was replaced with icNamedColor2 */
typedef struct {
    icUInt32Number
vendorFlag;/* Bottom 16 bits for IC use */
    icUInt32Number
count;
/* Count of named colors */

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex C : C Header File Example
    icInt8Number
data[icAny];/* Named color data follows */
/*
 *  Data that follows is of this form
 *
 * icInt8Number
prefix[icAny];* Prefix for the color name, max = 32
 * icInt8Number
suffix[icAny];* Suffix for the color name, max = 32
 * icInt8Number
root1[icAny];* Root name for first color, max = 32
 * icInt8Number
coords1[icAny];* Color coordinates of first color
 * icInt8Number
root2[icAny];* Root name for first color, max = 32
 * icInt8Number
coords2[icAny];* Color coordinates of first color
 *
:
 *
:
 * Repeat for root name and color coordinates up to (count-1)
 */
} icNamedColor;
/* icNamedColorType was replaced by icNamedColor2Type */
typedef struct {
    icTagBase
base;
/* Signature, “ncol” */
    icNamedColor
ncolor; /* Named color data */
} icNamedColorType;
#endif /* ICC_H */

Annex C : C Header File Example
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex D : PostScript Level 2 Tags
Annex D :  PostScript Level 2 Tags
The PostScript Level 2 tags are provided in order to control exactly the
PostScript Level 2 operations that should occur for a given profile. These tags
are only valid for PostScript Level 2 (and conceivably future versions of
PostScript) devices, and are not generally supported in PostScript Level 1
devices. In addition, some of the tags may correspond to PostScript operations
that are not supported in all PostScript Level 2 devices. Using such tags requires
first checking for the available operators. All operators described in the
PostScript Language Reference Manual, second edition, are available on all
PostScript Level 2 devices. Documentation for extensions to PostScript Level 2
are available through Adobe's Developer Support Organization. In addition,
guidelines for PostScript compatibility with this profile format are available. For
details of such operator support, compatibility guidelines, the PostScript Level 2
device independent color model, or other PostScript-related issues contact
Adobe's Developer Support Organization.
        In general, there is a straightforward relationship between the
profile's header fields and tags, and these PostScript tags. It is anticipated that
the various CMSs that support this profile format will also provide support for
these optional PostScript tags. To verify such support contact the CMS vendors
directly. In cases where such support is provided, and the desired model of
operations is the same for PostScript processing as it is for CMS processing,
these tags can be omitted, since all necessary information is in the profile itself.
In the case where such CMS support is in question or processing different than
that provided by an arbitrary CMS is desired, these tags can be populated to
provide exact control over the PostScript processing. For example, if private tags
are used in the profile to achieve a non-public type of processing on certain
CMSs, such processing can be achieved on a PostScript device by populating the
appropriate PostScript tags.
        Some of the PostScript tags have a tag type of textType or uInt8Type.
This choice is provided in order to match the properties of the communications
channel to the data in these tags. Encoding the data in uInt8Type form is
recommended to save memory and/or reduce transmission times. Applications
and drivers may convert it to ASCII Coded PostScript, Binary Coded PostScript,
or Token Binary Coded PostScript or leave it in binary format to match the
requirements of the communications channel. Applications and drivers are
responsible for this potential conversion from binary data to channel compatible
data. The data should be encoded in textType in those cases where the amount
of data is relatively small or where the conversion from binary to channel
compatible data is not available.
        The PostScript contained in these tags is not self evaluating - it
simply provides operands. These operands must be followed by operators like

Annex D : PostScript Level 2 Tags
November 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
setcolorspace, setcolorrendering, and findcolorrendering.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex D : PostScript Level 2 Tags

Annex E : Proﬁle Connection Space ExplanationNovember 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
Annex E :  Proﬁle Connection Space Explanation
E.1  Introduction
This Appendix is intended to clarify certain issues of interpretation in the ICC
Profile Format.
The goal of color management is to provide the capability of maintaining
control over color rendering among various devices and media that may be
interconnected through a computer system or network. To achieve this goal, the
color characteristics of each device are determined and encapsulated in a device
profile, which is a digital representation of the relation between device
coordinates and a device-independent specification of color.
By device coordinates we mean the numerical quantities through which a
computer system communicates with a color peripheral—such as the digital
code values used to drive a monitor or printer, or the digital signals received
from a scanner. These quantities are usually labeled RGB (or CMYK), but the
labels identify the channels of the device rather than specific visual colors; the
quantities are often encoded as unsigned 8-bit integers for each channel in the
typical digital interface.
The device-independent specification is best given in a color space based on
human visual experience. Thus, a device profile provides a means of translating
(or transforming) color image data from device coordinates into a visual color
space or vice versa.
Furthermore, if the various profiles available to a color-management
system are referenced to the same visual color space, the system can translate
data from one device’s coordinates to another’s—while maintaining color
consistency—by (conceptually) passing through the intermediary of the visual
color space; the latter, then, constitutes a standard interface for color
communication, allowing profiles to be connected together in a meaningful
sequence. A color space used in this way may be termed a Profile Connection
Space (PCS). For example, the transformation of a color image from a scanner
into monitor coordinates can be described as a transformation into the PCS (via
the scanner’s device profile) followed by a transformation out of the PCS (via the
monitor’s device profile). In practice, these successive transformations may be
implemented in a variety of ways, and the image may never actually be
represented in the PCS on disk or in computer memory. Thus, the PCS is to be
regarded as a convenient reference for the definition of profiles—as an
intermediate, or virtual, stage of the image processing—, in contrast to an
interchange or exchange color space, which is an encoding for the storage and
transmission of color images. The issues regarding the choice or design of a PCS
are somewhat different from those related to an interchange space; this

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex E : Proﬁle Connection Space Explanation
Appendix is concerned only with PCS issues.
A PCS consists of a coordinate system for color space and an
interpretation of the data represented in that coordinate system. In fact, multiple
coordinate systems can easily be supported in the same or different color-
management systems, as long as they share a common interpretation, since it is
usually a well-defined and relatively simple mathematical task to transform
from one coordinate system to another. However, if the interpretation of the
represented colors is different, there may be no satisfactory way of translating
the data from one to another.
The purpose of this paper is to present an unambiguous interpretation for
the PCS implicit in the ICC Profile Format. It is especially important in the
heterogeneous environments currently found on desktop platforms and
networks to establish this interpretation in an open, non-proprietary
specification, so that different color-management systems can communicate with
each other and exchange profiles within and across platforms and operating
systems.
E.2  Colorimetry and Its Interpretation
The issue of interpretation has received little attention in the recent past, because
it has been widely believed that the choice of a suitable coordinate system—
preferably one founded on CIE colorimetry, a system of measurement and
quantification of visual color stimuli created and promoted by the Commission
Internationale de l’Éclairage—would suffice to guarantee device independence.
The notion was that colorimetric matching of the renderings on various media
was the key to satisfactory color reproduction, and that interpretation was not
needed. However, although colorimetry can be an essential element of a
successful approach to color management, it is usually necessary to modify the
colorimetric specification for renderings on different media.
Different media require different physical color stimuli, in certain cases,
because they will be viewed in different environments—e.g., different surround
conditions or illuminants; the observers, therefore, will experience different
adaptive effects. In order to preserve the same color appearance in these different
environments, the colorimetry must be corrected to compensate for the
adaptation of the human visual system and for physical differences in the
viewing environments, such as flare. Although color appearance is still an active
research topic, the most common forms of adaptation are understood reasonably
well, so that the required corrections in the colorimetry for different viewing
conditions can be modeled with sufficient accuracy.
There are other reasons why the colorimetry may be altered for specific
media. For instance, hard-copy media—even those intended for the same viewing
conditions—differ considerably in their dynamic range and color gamut. A well-

Annex E : Proﬁle Connection Space ExplanationNovember 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
crafted rendering of an image on a specific medium will take advantage of the
capabilities of that medium without creating objectionable artifacts imposed by
its limitations. For instance, the tone reproduction of the image should provide
sufficient contrast in the midtones without producing blocked-up shadows or
washed-out highlights. The detailed shape of the tone curve will depend on the
minimum and maximum densities (Dmin and Dmax) attainable in the medium.
Clearly, there is considerable art involved in shaping the tone-reproduction and
color-reproduction characteristics of different media, and much of this art is
based on subjective, aesthetic judgments. As a result, the substrate (paper,
transparency material, etc.) and the colorants used in a medium will be
exploited to impart a particular “personality” to the reproduction that is
characteristic of the medium.
Furthermore, the desired behavior of a color-management system
depends strongly on artistic intent. If the output medium is identical to the input
medium—say, 35-mm slides—, the desired behavior is typically to create a
duplicate of the original. But if the two media are different, it is not so obvious
what the default behavior should be. In some cases, the intent may be to retain
all or part of the personality of the original; in other cases, it may be more
important to remove the personality of the original and replace it with a fresh
rendering that has the full personality of the output medium. Sometimes the
simulation of a third medium may be important—as when an image is
displayed on a monitor to preview a rendering on a dye-diffusion printer,
retaining (as well as possible) the personality of an original image scanned from
a photographic print! It is essential to the success of color-management systems
that a broad range of options be kept open. The interpretation of the PCS merely
defines the particular default behavior that will be facilitated by the system
without explicit intervention by the application or user. Alternative behaviors
are not excluded by this choice; they simply will not be the default and will
require more work.
With this context in mind, we present the following interpretation:
The PCS represents desired color appearances.
Here, the term desired is used to indicate that the interpretation is oriented
towards colors to be produced on an output medium. It also is used to imply
that these colors are not restricted by the limitations of any particular output
medium. It is helpful here to conceptualize a “reference reproduction medium”,
with a large gamut and dynamic range, as the target medium for the desired
colors. Consequently, it is the responsibility of the output device profiles to clip
or compress these colors into the gamut of the actual output media. And, of
course, “desired” also implies the expression of artistic intent.
The term color appearance is used to imply that adaptive effects are taken
into account. Associated with the reference reproduction medium is a “reference

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex E : Proﬁle Connection Space Explanation
viewing environment”. More precisely, therefore, the PCS represents the
“desired color appearances” in terms of the CIE colorimetry of the colors to be
rendered on the reference medium and viewed in the reference environment. Output
profiles for media that are viewed in different environments are responsible for
modifying the colorimetry to account for the differences in the observer’s state of
adaptation (and any substantial differences in flare light present in these
environments), so that color appearance is preserved. Similarly, input profiles
are responsible for modifying the colorimetry of the input media to account for
adaptation and flare; they also have the responsibility to account for the artistic
intent implicit in the word “desired”.
We define the reference reproduction medium as an idealized print, to be
viewed in reflection, on a “paper” that is a perfect, non-selective diffuser (i.e.,
Dmin = 0), with colorants having a large dynamic range and color gamut. We
define the reference viewing environment to be the standard viewing booth (ANSI
PH-2.30); in particular, it is characterized by a “normal” surround—i.e., where
the illumination of the image is similar to the illumination of the rest of the
environment—, and the adapting illuminant is specified to have the
chromaticity of D50 (a particular daylight illuminant).
E.3  Color Measurements
The PCS, so interpreted, represents colors for a hypothetical reference medium;
device profiles must relate these colors to those that can be measured on real
media. For consistency of results, these measurements must be made in
accordance with the principles of CIE colorimetry.
For one particular class of media (namely, those intended for the graphic-
arts), the colorimetry should conform to graphic-arts standards for color
measurement.1 Here, the illuminant is specified to be D50, so that no corrections
need to be applied for chromatic adaptation. The colorimetry standard is based
on a theoretical D50 illuminant, as defined by the CIE in the form of a tabulated
spectral distribution. However, the fluorescent D50 simulators found in typical
professional viewing booths have rather different spectral distributions, and the
color stimuli produced can be noticeably different.2 Often, better results can be
obtained by basing the colorimetry on the actual, rather than the theoretical,
illumination source; unfortunately, there is no standardized, practically
realizable source.
For other, non-graphic-arts media, the illuminant may be different from
1.IT8.7/3, “Graphic technology—Input data for characterization of 4-color process printing”, draft standard
of Subcommittee 4 (Color) of ANSI Committee IT8 (Digital Data Exchange Standards), 14 December 1992,
Paragraph 4.2.
2.D. Walker, “The Effects of Illuminant Spectra on Desktop Color Reproduction”, in Device-Independent
Color Imaging, R. Motta and H. Berberian, ed., Proc. SPIE, 1909, 1993, pp. 236–246.

Annex E : Proﬁle Connection Space ExplanationNovember 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
D50. In general, for best results, the actual illumination spectrum should be used
in the color measurements. And if the chromaticity of the illuminant is different
from that of D50, corrections for chromatic adaptation will be needed and will
be incorporated into the device-profile transforms. This aspect of the PCS
interpretation provides flexibility to the color-management system. For example,
it will be possible to transform data from a medium intended for tungsten
illumination to a medium intended for cool-white-fluorescent: the input profile
handles the adaptation from tungsten to D50, and the output profile handles the
adaptation from D50 to cool-white.
Since substantial flare (perhaps 2–3%) may be present in an actual
viewing environment,1 the colorimetry is defined in an ideal, flareless
measurement environment; in this way, difficult telescopic color measurements
in the viewing environment can be avoided, and simple contact instruments
and/or controlled laboratory conditions can be used instead. (Corrections
should be applied to the data for any appreciable flare in the actual
measurement environment and instruments.)
E.4  Colorimetry Corrections and Adjustments in Output Proﬁles
The implications of this interpretation should be emphasized: the creator of a
profile is obliged to correct and adjust the PCS data for various effects. Since the
PCS is interpreted with an output orientation, we will first examine the nature of
these corrections and adjustments for output profiles. Then, in the next section,
we will discuss the consequences for input profiles.
Let us look at a number of possible output paths:
E.5  Output to reﬂection print media
Included here are computer-driven printers, off-press proofing systems, offset
presses, gravure printing, photographic prints, etc. These are generally intended
for “normal” viewing environments; but corrections may be needed—e.g., for
chromatic adaptation, if the illuminant’s chromaticity is other than that of D50.
In the simplest scenario, the user desires to reproduce colors
colorimetrically (aside from adaptive corrections) so as to attain an appearance
match. A distinction can be made between “absolute” and “relative” colorimetry
in this context. Absolute colorimetry coincides with the CIE system: color stimuli
are referenced to a perfectly reflecting diffuser. All reflection print media have a
reflectance less than 1.0 and cannot reproduce densities less than their particular
Dmin. In a cross-rendering task, the choice of absolute colorimetry leads to a
close appearance match over most of the tonal range, but, if the Dmin of the
1.R.W.G. Hunt, The Reproduction of Colour, Fourth Edition, Fountain Press, 1987, pp. 52–53.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex E : Proﬁle Connection Space Explanation
input medium is different from that of the output medium, the areas of the
image that are left blank will be different. This circumstance has led to the use of
relative colorimetry, in which the color stimuli are referenced to the paper (or
other substrate). This choice leads to a cross-rendering style in which the output
image may be lighter or darker overall than the input image, but the blank areas
will coincide. Both capabilities must be supported, since there are users in both
camps. However, the default chosen for ICC is relative colorimetry.
This can be made more precise: the default “colorimetric” transform will
effectively apply a scaling operation in the CIE 1931 XYZ color space:
Xa= (Xmw / Xi) Xr
(E1)
Ya = (Ymw / Yi) Yr
(E2)
Za = (Zmw / Zi) Zr
(E3)
where XYZr are the coordinates of a color in the PCS, (XYZ)a are the
coordinates of the corresponding color to be produced on the output medium,
(XYZ)i are the coordinates of the lightest neutral represented in the PCS
(namely, one with the chromaticity of D50 and a luminance of 1.0), and
(XYZ)mw are the coordinates of the output paper (or other substrate) adapted to
the PCS illuminant (D50). Thus, the lightest neutral in the PCS will be rendered as
blank paper—regardless of the reflectance or color cast of the paper—; other
neutrals and colors will be rescaled proportionately and will be rendered darker
than the paper. Output on different reflection print media will then agree with
the PCS and with each other in relative colorimetry and, therefore, in relative
appearance.
In other cases, the preference may be for absolute colorimetry. This means
that, within the limitations of the output medium, the CIE colorimetry of the
output image should agree with values represented in the PCS. I.e., Xout = X,
Yout = Y, and Zout = Z. One way of achieving this result is to apply a separate
transformation to the PCS values, outside of the device profile (e.g., in
application or system software):
X’ = (XD50 / Xpaper) X
(E4)
Y’ = (YD50 / Ypaper) Y
(E5)
Z’ = (ZD50 / Zpaper) Z
(E6)
The relative values, X’ Y’ Z’, can then be processed through the default
colorimetric transform (i.e., they are effectively substituted for XYZr in
Equations 1–3) to achieve the desired result.
This capability depends on the availability to the color-management

Annex E : Proﬁle Connection Space ExplanationNovember 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
software of the colorimetry of the paper. The mediaWhitePointTag in the profile
can be used for this purpose and should represent the adapted, absolute
colorimetry of the lightest neutral that the device and/or medium can render
(usually the blank substrate).
In either case, it may happen that the dynamic range and/or color gamut
of the output medium is not sufficient to encompass all the colors encoded in the
PCS. Some form of clipping will then occur—in the highlights, in the shadows,
or in the most saturated colors. While an appearance match may be achieved
over much of a color space, there will be a loss of detail in some regions. If this is
objectionable, the operator should have an option for selecting a more explicit
form of gamut compression to be applied to the colors as part of the output
profile. ICC supports two styles of controlled gamut compression—“perceptual”
and “saturation”—in addition to the “colorimetric” option, which clips abruptly
at the gamut boundary. (An important case requiring explicit gamut
compression is that of input from a transparency, where the dynamic range,
even of the corrected colors, may exceed that of any reflection print medium.)
Note that an explicit compression maps colors from the dynamic range and
gamut of the reference medium to the range and gamut of the actual medium, so
that only (XYZ)D50—i.e., the lightest PCS neutral—will be rendered as blank
paper, just as in the relative-colorimetric case. This time, however, the entire
tone scale may be readjusted, to keep the shadows from blocking up and to
maintain proper midtones, and some in-gamut colors may be adjusted to make
room for out-of-gamut colors.
E.6  Output to transparency media
This category might include overhead transparencies and large-format color-
reversal media, as well as slide-production systems. Transparency materials are
normally intended to be viewed by projection (using a tungsten lamp) in a dim
or darkened room; in some cases, however, they are placed on a back-lit viewer
for display, and in others they are used as a graphic-arts input medium, in
which case they are examined on a light box or light table with the aid of a
loupe. Accordingly, there are several possible viewing conditions for
transparencies, requiring somewhat different corrections.
Typical color-reversal films have a much larger dynamic range than
reflection media and higher midscale contrast. Their tone-reproduction
characteristics have evolved empirically, but it may be plausible to explain them
as partially compensating for dark-surround adaptation and the flare conditions
typical in a projection room. The state of brightness adaptation in a projection
room is also different from that in a reflection environment. To the extent that
these explanations are valid, the colorimetry should be corrected for these
effects. Furthermore, in some of these environments the visual system is
partially adapted to a tungsten source, and chromatic corrections should be
applied for the difference between tungsten and D50.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex E : Proﬁle Connection Space Explanation
A “colorimetric” rendering, in this case, will actually produce an
appearance match to the colors in the PCS, rather than a colorimetric match—
i.e., the colors measured on the resulting transparency will differ from those
encoded in the PCS, but will appear the same when the transparency is viewed in
its intended environment as the PCS colors would if rendered on the reference
medium and viewed in reflection.
Note that the lightest neutral, (XYZ)D50,will be rendered at or near Dmin
of the transparency in the default (relative) colorimetric transform. An absolute-
colorimetric rendering can be generated in software, as described above for
reflection-print media.
Explicit gamut compression can be provided as an option; it normally
would not be needed for images input from photographic media, but it may be
useful for input from computer graphics, since some of the highly saturated
colors available on a computer color monitor fall outside the gamut of
transparency media.
E.7  Negative media
Here the target colors are those of a reflection print to be made from the
negative. No adaptive corrections are required, unless the print is intended to be
viewed under an illuminant other than D50. Explicit gamut compression is a
useful option, and both relative and absolute colorimetric matches can be
provided as in the case of direct-print media.
E.8  Monitor display
The viewing conditions of a CRT monitor may require some corrections to the
colorimetry, due to the effects of surround and flare. Also, if the monitor’s white
point is other than D50, chromatic adaptation must be accounted for. When
corrections for these effects are applied, the colors in the display should match
the appearance of those in the PCS and should provide accurate and useful
feedback to the operator.
In most cases, the rendering should be “colorimetric” (possibly including
adaptive corrections), in order to achieve this result. (As for reflection print
media, this would be “relative” by default, but “absolute” colorimetry is also
supported.) In other cases (video production, perhaps), it may be more
important to the user to create a pleasing image on the monitor (without having
out-of-gamut colors block up, for instance) than to preserve an appearance
match to the PCS; for that purpose, explicit gamut compression would be a
useful option.
In many scenarios, the monitor display is not the end product, but rather
a tool for an operator to use in controlling the processing of images for other

Annex E : Proﬁle Connection Space ExplanationNovember 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
renderings. For this purpose, it will be possible to simulate on the monitor the
colors that would be obtained on various other output media. The PCS colors
are first transformed into the output-device coordinates, using any preferred
style of gamut compression. Then they are transformed back to the PCS by using
the (colorimetric) inverse output transform. (These two steps can be replaced by
an equivalent “preview” transform.) Finally they are transformed
(colorimetrically) into monitor coordinates for previewing. The result of
compression to the output gamut should then be visible in the displayed image.
E.9  Colorimetry Corrections and Adjustments in Input Proﬁles
The purpose of an input profile is to transform an image into the PCS—i.e., to
specify the colors that are desired in the output. Since there are many possible
intentions that a user might have for these colors, we cannot impose many
restrictions on the nature of the transforms involved. Bearing in mind the
capabilities of the output profiles, as just outlined, we can suggest the
possibilities available to various classes of input profiles.
E.10  Scanned reﬂection prints
Here the intended viewing environment may be identical to the reference, but, if
not, adaptive corrections should be applied to the colorimetry. In the simplest
case, the profile may consist of a transformation from scanner signals to the
colorimetry of the medium. In this case, the personality of the input medium has
been preserved. If the output rendering is also “colorimetric”, the result will be
an appearance match to the original. Indeed, if the output medium is the same
as the input medium, the result should be a close facsimile or duplicate of the
original.
By default, the rendering is based on relative colorimetry, as discussed
above. Therefore, it should be remembered, when creating an input profile, that
the (XYZ)D50 point of the PCS will be mapped to the Dmin of the output
medium. This implies that the Dmin of the input medium must be mapped to
the (XYZ)D50 point of the PCS, in order to facilitate the duplication of an
original and a relative-colorimetry match when cross-rendering.
In order to enable the alternative of absolute colorimetry, the “white
point” field in the header of the input profile should be used to specify the
colorimetry of the paper. This allows the absolute colorimetry of the original to
be computed from relative colorimetry represented in the PCS, by analogy to
Equations 1–3 above. These absolute color stimuli can then be converted to
relative colorimetry for output by using the “white point” field of the output
profile in Equations 4–6.
There are other possibilities, however. The input profile could be
designed to remove some or all of the personality of the input medium, so that

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex E : Proﬁle Connection Space Explanation
the PCS encoding makes use of more of the gamut and dynamic range of the
reference medium. In these cases, it will probably be best to choose some form of
explicit gamut compression in the output profile. The result may differ in
appearance considerably from the original and will constitute a fresh rendering
tuned to the capabilities and limitations of the output medium.
In any case, a calibrated color monitor, if available, can be used to display
an accurate preview of the result.
E.11  Scanned transparencies
Since transparencies are intended for viewing in a variety of environments,
different kinds of adaptive corrections may be applied to the colorimetry of the
input medium to obtain colors in the PCS. For instance, the device profile might
transform scanner signals into the colorimetry of a reference print that would
have the same appearance in the reference environment as the transparency
produces in a projection environment. (Note that there may be no actual
reflection print medium that has sufficient dynamic range to reproduce all of
these color appearances). In this scenario, the personality of the color-reversal
film or other transparency material is retained, even though the colorimetry has
been modified for the PCS; still, this may be loosely termed a “colorimetric”
transform, since the only corrections are for flare and adaptation.
As in the case of input prints, there are other possibilities: some or all of
the personality of the input medium can be removed, according to artistic intent,
yielding different results, which also depend on the style of gamut compression
selected for output.
Normally, the Dmin of the input medium should be mapped to
(XYZ)D50 in the PCS. The absolute, adapted XYZ of the Dmin color is recorded
in the “medium white point” tag.
E.12  Scanned negatives
Photographic negatives, of course, are not intended for direct viewing.
Therefore, the colorimetry that is relevant here might be that of a hypothetical
reflection print made from the negative and intended for viewing in the
reference environment. No adaptive corrections should be applied. The
personality of the result is that of the negative-positive system as a whole.
Again, other possibilities exist, depending on artistic intent.
E.13  Computer graphics
Such imagery is usually synthesized in the RGB space of a display monitor that
provides visual feedback to the operator. Thus, adaptive corrections may need

Annex E : Proﬁle Connection Space ExplanationNovember 20, 1995

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2
to be applied to the colorimetry of the monitor to define the colorimetry of a
reference print having the same appearance.
The personality here is that of the synthetic image on the monitor screen.
E.14  Scene capture
This pathway refers to video cameras, electronic still cameras, and other
technologies (such as Photo CD™) that provide a capability of approximately
determining the colorimetry of objects in a real-world scene. In most cases, the
tone scale must be adjusted to provide enough contrast for viewing the reference
medium in the reference environment; the colorfulness of the image should also
be enhanced somewhat for that environment. The personality of the result, of
course, depends on the nature of these adjustments.
E.15  Colorimetric input
In some cases, input colors are specified that are intended to be processed
colorimetrically, without any tone shaping or chromatic enhancement. This
might be the case, for instance, when a scene-capture device is used to record the
colorimetry of real-world objects for scientific reasons, rather than for creating a
pleasing reproduction. It may also be the case when particular spot colors are
specified in colorimetric terms. In these cases, the specified colorimetric values
are left intact in the transformation to the PCS; no adaptive corrections or
adjustments are applied. The PCS values should be represented in relative
colorimetry, and the “white point” tag specifies the reference point for the
scaling. In some cases this reference point will have a luminance of 1.0, and there
will be no difference between relative and absolute colorimetry. In other cases
the reference point will have the colorimetry of (say) the paper stock used in a
spot-color sample book or of a particular light neutral in a scene. In most of
these cases, the preferred output rendering will also be “colorimetric”. By
default, as before, this will entail relative colorimetry; absolute colorimetry can
be achieved, outside of the default transforms, by taking account of the “white
point” tags of the input and output profiles and converting appropriately.
An image of this kind can be said to have no personality.
As can be inferred from some of these examples, the user may have a
choice of input profiles having different intents, as well as a choice among
output transforms having different intents. The end result depends on both of
these choices, which, for the most predictable color reproduction, should be
made in coordination. To aid in this coordination, there are profile tags that
specify the rendering intent and that distinguish between input transforms that
are colorimetric (aside from possible corrections for flare and adaptation) and
those that have applied adjustments to the colorimetry.

© International Color Consortium
ICC Proﬁle Format Speciﬁcation
Version 3.2

November 20, 1995
Annex E : Proﬁle Connection Space Explanation
E.16  Techniques for Colorimetry Corrections
As we have seen, if the viewing conditions of the medium are different from the
reference (e.g., projected slides or video viewed in dim or dark surround),
corrections to the colorimetry of the reproduction should be applied.1 These
should be designed to correct for differences in the flare light present in these
environments, as well as the effects of non-normal surround, brightness
adaptation to the absolute radiant flux of the illumination, and any other effects
that are found to be significant. And if the medium was intended to be viewed
under an illuminant of different chromaticity than that of D50, the profile should
incorporate corrections for chromatic adaptation; these can simply be based on a
linear scaling in XYZ (which happens automatically in the CIELAB system);
alternatively, it can be based on the linear Von Kries transformation2 (or, if
preferred, a more sophisticated, nonlinear model of color appearance, such as
that of Hunt3 or Nayatani4).
If the creators of device profiles universally apply these corrections to
their colorimetric data, the PCS will have a universal, unambiguous
interpretation, and images rendered “colorimetrically” will evoke (as nearly as
possible) the same appearance, regardless of the medium and viewing
environment of the reproduction. In this way, the same image can be rendered
on photographic transparency material, various reflective print media, CRT’s,
etc., and will, by and large, appear similar to the viewer. This goal cannot be
achieved simply by matching the colorimetry of the reproductions. Various
forms of explicit gamut compression and input effects can be made available for
situations where other goals are important; the recommended PCS
interpretation does not limit these possibilities in any way: it merely facilitates
the default behavior of the color-management system.
1.Hunt, op. cit., pp. 56–61.
2.R.W.G. Hunt, Measuring Color, Ellis Horwood, pp. 70–71.
3.Ibid., pp. 146–173.
4.Y. Nayatani, K. Takahama, and H. Sobagaki, “Prediction of color appearance under various adapting con-
ditions”, Color Res. Appl., 11, 62 (1986).