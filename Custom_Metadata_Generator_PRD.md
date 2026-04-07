# Product Requirements Document (PRD)

**Project Title:** Python Custom Metadata Extractor (Custom Metadata Generator)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** NLP Engineers, Data Scientists.

## 1. Executive Summary & Objective
RAG systems perform better when vectors are augmented with structured metadata (e.g., date, entities, intent). This project builds a custom Python metadata extractor that analyzes a chunk of text and uses rules (regex/heuristics) or an LLM API (mocked here) to extract structured JSON metadata (dates, emails, keywords) to accompany the text chunk.

## 2. Core Features & Capabilities
- **Regex Extraction:** Extracts standard entities like emails and dates from text.
- **Keyword Extraction:** Simple frequency-based keyword extraction.
- **JSON Output:** Formats the extracted entities into a clean JSON dictionary.
- **Configurable Rules:** Easy to add new regex patterns for custom metadata types.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `re`, `collections`, `json`

### 3.1 Required Directory Structure
```text
Custom_Metadata_Generator/
├── Custom_Metadata_Generator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── metadata_extractor.py
└── tests/
    └── test_metadata_extractor.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Python NLP Data processing.
- **Commit Strategy:** 
  - `init project for custom metadata generation`
  - `add regex and keyword extraction algorithms`
  - `implement tests for metadata fields`

## 5. Security & Edge Cases
- **Regex DoS:** Avoids complex nested regex to prevent catastrophic backtracking.
- **Empty Inputs:** Safely handles empty strings and returns empty metadata structures.
- **Noisy Text:** Correctly filters out stopwords from the keyword frequency counter.
