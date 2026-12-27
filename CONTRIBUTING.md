# Contributing

Thanks for your interest in Custom Metadata Generator.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python -m unittest discover -s tests -v`

## Process

- Open an issue first for new metadata fields, pattern changes, or keyword method changes.
- Every behaviour change needs tests, including impossible dates, long top level domains, duplicate values, empty input, and stopword cases.
- Keep the naming honest: never describe regex output as validated metadata unless a parser or check actually validates it.
- Standard library only in the extractor unless a dependency is clearly justified.
- One focused change per pull request, with test output in the description.
