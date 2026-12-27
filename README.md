# Custom Metadata Generator: Regex Metadata Extraction in Python for RAG Chunks

A small Python extractor that scans one text chunk and returns structured metadata: email addresses and ISO dates found by regex, plus the five most frequent keywords after a small stopword filter. Built for learning how chunk metadata works in a RAG ingestion pipeline, with no LLM, no entity model, and no third party dependencies in the extractor itself.

Full write-up: https://muhammadrauf.com/metadata-extraction-python-rag-chunks/

## Features

- Email extraction with a compiled regex, plus addressing and subdomains supported
- ISO date extraction for the YYYY-MM-DD format
- Keyword extraction by word frequency, lowercased, tokens longer than two characters, fourteen stopwords removed
- Empty, whitespace, and None input returns the same dictionary shape with empty lists
- Duplicate emails and dates deduplicated
- Demo in the module main block, five unit tests

## Installation

```bash
git clone https://github.com/muhammadrauf786/Custom-Metadata-Generator.git
cd Custom-Metadata-Generator
python src/metadata_extractor.py
python -m unittest discover -s tests -v
```

Python 3.9 or newer. The extractor uses only the standard library. requirements.txt pins pytest for testing, but the tests are unittest based and run without it. There is no packaging metadata, so import from the repository root as src.metadata_extractor or copy the file into your project.

## Usage

```python
from src.metadata_extractor import MetadataExtractor

extractor = MetadataExtractor()
metadata = extractor.extract(
    "Please contact us at support@example.com. "
    "The project started on 2023-01-15 and focuses on machine learning."
)
print(metadata)
# {"emails": ["support@example.com"], "dates": ["2023-01-15"], "keywords": [...]}
```

## Testing

```bash
python -m unittest discover -s tests -v
```

Five tests cover empty input, emails, dates, keyword ranking, and stopword filtering. All five passed in the 2026-12-27 check, along with manual probes of the edge cases listed under Limitations.

## Limitations

- Dates are pattern matched only: impossible dates such as 2023-13-45 pass, and every non-ISO format is missed. Validate with a date parser before using dates as filters.
- The email pattern contains a pipe inside the character class, so a@b.c|m is accepted, caps the top level domain at seven characters, so .technology addresses are missed, and allows double dots in domains.
- The stopword list has fourteen words, so are, you, they, have, and will rank as keywords.
- Tokens of two letters or fewer are deleted, so AI and ML never appear as keywords. Numbers and years do rank as keywords, and email fragments pollute the list.
- No stemming, phrases, TF-IDF, entities, summaries, language detection, or document level metadata.
- Deduplication uses a set, so email and date order is not document order.
- Patterns and stopwords are hardcoded, despite the PRD mentioning configurable rules and a mocked LLM API. Neither exists in the code.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Date validation, a corrected email pattern, and a real stopword list are clean first contributions, each with tests.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related RAG and AI automation work: https://muhammadrauf.com/ai-solutions/
