import re
from collections import Counter
import json
from typing import Dict, Any

class MetadataExtractor:
    def __init__(self):
        self.email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b')
        self.date_pattern = re.compile(r'\b\d{4}-\d{2}-\d{2}\b')
        self.stopwords = {"the", "and", "a", "an", "is", "in", "it", "of", "to", "for", "with", "on", "that", "this"}

    def extract_keywords(self, text: str, top_n: int = 5) -> list:
        # Simple word tokenization
        words = re.findall(r'\b\w+\b', text.lower())
        filtered_words = [w for w in words if w not in self.stopwords and len(w) > 2]
        
        counter = Counter(filtered_words)
        return [word for word, count in counter.most_common(top_n)]

    def extract(self, text: str) -> Dict[str, Any]:
        """
        Extracts metadata from a given text chunk.
        """
        if not text or not text.strip():
            return {
                "emails": [],
                "dates": [],
                "keywords": []
            }
            
        emails = self.email_pattern.findall(text)
        dates = self.date_pattern.findall(text)
        keywords = self.extract_keywords(text)

        # Deduplicate emails and dates
        emails = list(set(emails))
        dates = list(set(dates))

        return {
            "emails": emails,
            "dates": dates,
            "keywords": keywords
        }

if __name__ == "__main__":
    sample_text = (
        "Please contact us at support@example.com or admin@example.org. "
        "The project started on 2023-01-15 and will finish by 2023-12-31. "
        "This project is focused on machine learning and artificial intelligence, "
        "specifically learning from large datasets to build intelligence."
    )
    
    extractor = MetadataExtractor()
    metadata = extractor.extract(sample_text)
    
    print("Original Text:")
    print(sample_text)
    print("\nExtracted Metadata:")
    print(json.dumps(metadata, indent=2))
