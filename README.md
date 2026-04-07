# Custom Metadata Generator

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a **Custom Metadata Extractor** from scratch in Python. It scans text chunks (e.g., from a RAG pipeline) and extracts structured metadata such as emails, dates, and top keywords using regex and heuristic tokenization.

> **White-Hat Educational Disclaimer:** This tool is purely for educational parsing and data-engineering demonstration. It complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Email & Date Extraction:** Safely identifies common standard formats without using catastrophically slow regex.
- **Keyword Generation:** Uses simple frequency counting while filtering out common English stopwords.
- **JSON Formatting:** Outputs metadata in a clean, easily indexable JSON format.

## Setup
1. Clone the repository.
2. Ensure you have Python 3.9+ installed.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the module to test the extraction logic:
```bash
python src/metadata_extractor.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
