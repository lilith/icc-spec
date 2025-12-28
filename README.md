# ICC Specification Text Extraction

This repository contains extracted and organized text from the ICC (International Color Consortium) profile specifications.

## Source Documents

| File | Version | Description |
|------|---------|-------------|
| `ICC.1-2022-05.pdf` | v4.4 | Current ICC.1:2022 specification |
| `ICC.1-2004-10.pdf` | v2 | Legacy ICC.1:2001-04 specification |

## Directory Structure

```
icc-spec/
├── pdfs/               # Original PDF files
├── extracted/          # Raw extracted text
│   ├── *.txt          # Full text extraction per PDF
│   └── *_toc.txt      # Table of contents
├── organized/          # Sections organized into separate files
│   ├── ICC.1-2022-05/ # v4.4 sections
│   │   ├── INDEX.md   # Section index
│   │   └── *.md       # Individual sections
│   └── ICC.1-2004-10/ # v2 sections
└── extract.py         # Extraction script
```

## Usage

To re-extract the specifications:

```bash
pip install pymupdf
python extract.py
```

## Sources

- [ICC.1:2022 Specification](https://www.color.org/specification/ICC.1-2022-05.pdf)
- [ICC.1:2001-04 Specification](https://www.color.org/icc32.pdf)
- [ICC Official Website](https://www.color.org/)

## License

The ICC specifications are copyright International Color Consortium. This repository contains extracted text for reference purposes.
