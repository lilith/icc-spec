# ICC Specification Text Extraction

Plain-text versions of ICC (International Color Consortium) profile specifications for easier searching, diffing, and integration with code editors and AI tools.

## Why Plain Text?

The ICC specs are published as PDFs, which makes them:
- Hard to search across multiple versions
- Impossible to diff between versions
- Inaccessible to grep, IDE search, and LLM context windows
- Difficult to reference from code comments

This repo extracts the specs into searchable plain text and organized markdown sections.

## Specifications Included

| Spec | Profile Version | Sections | Description |
|------|-----------------|----------|-------------|
| **ICC.1:2022-05** | v4.4.0.0 | 132 | Current standard - use this |
| **ICC.1:2010-12** | v4.3.0.0 | 215 | ISO 15076-1:2010 equivalent |
| ICC.1:2001-04 | v4.0.0.0 | 190 | First v4 spec |
| ICC.1:2004-10 | v2 (3.2) | 69 | Legacy v2 format |
| **ICC.2:2023** | v5.x (iccMAX) | 186 | Next-gen: spectral, BRDF, HDR |

Also includes Phil Green's presentation on differences between v2/v4/v5.

## Directory Structure

```
icc-spec/
├── pdfs/                    # Original PDFs (gitignored, fetch from color.org)
├── extracted/               # Full text extraction
│   ├── ICC.1-2022-05.txt           # Raw with page markers
│   ├── ICC.1-2022-05_clean.txt     # Cleaned (no headers/footers)
│   ├── ICC.1-2022-05_toc.txt       # Table of contents (if embedded)
│   └── ...
├── organized/               # Sections as markdown files
│   ├── ICC.1-2022-05/
│   │   ├── INDEX.md                # Section listing
│   │   ├── 7_2_Profile_header.md
│   │   ├── 9_2_Tag_listing.md
│   │   └── ...
│   ├── ICC.1-2010-12/
│   ├── ICC.2-2023/          # iccMAX
│   └── ...
├── extract.py               # Extraction script
└── README.md
```

## Quick Reference

### Key Sections (ICC.1:2022)
- **Section 7.2**: Profile header (128 bytes) - version, class, color space, PCS
- **Section 8**: Profile types (Input, Display, Output, DeviceLink, etc.)
- **Section 9**: Tag definitions (AToB, BToA, chromaticAdaptation, etc.)
- **Section 10**: Tag type definitions (curves, LUTs, matrices)
- **Annex D**: Profile Connection Space explanation
- **Annex E**: Chromatic adaptation (Bradford transform)

### iccMAX Additions (ICC.2:2023)
- Spectral PCS (not just D50 colorimetry)
- BRDF connection spaces
- Multiplex channels
- HDR-to-SDR transforms
- Calculator elements (stack-based processing)

## Usage

To re-extract (requires PDFs in `pdfs/` directory):

```bash
pip install pymupdf
python extract.py
```

To fetch PDFs:
```bash
cd pdfs/
curl -LO https://www.color.org/specification/ICC.1-2022-05.pdf
curl -LO https://www.color.org/specification/ICC1v43_2010-12.pdf
curl -LO https://www.color.org/specification/ICC.1-2001-04.pdf
curl -LO https://www.color.org/icc32.pdf
curl -LO https://www.color.org/specification/ICC.2-2023.pdf
```

## Sources

- [ICC.1:2022 (v4.4)](https://www.color.org/specification/ICC.1-2022-05.pdf)
- [ICC.1:2010 (v4.3)](https://www.color.org/specification/ICC1v43_2010-12.pdf)
- [ICC.2:2023 (iccMAX)](https://www.color.org/specification/ICC.2-2023.pdf)
- [ICC Official Website](https://www.color.org/)
- [Past Specifications](https://www.color.org/past_icc_specs.xalter)

## License

The ICC specifications are copyright International Color Consortium. This repository contains extracted text for reference and accessibility purposes.
