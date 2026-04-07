import unittest
from src.metadata_extractor import MetadataExtractor

class TestMetadataExtractor(unittest.TestCase):
    def setUp(self):
        self.extractor = MetadataExtractor()

    def test_empty_string(self):
        metadata = self.extractor.extract("")
        self.assertEqual(metadata["emails"], [])
        self.assertEqual(metadata["dates"], [])
        self.assertEqual(metadata["keywords"], [])

    def test_emails(self):
        text = "My email is test@test.com and secondary is admin@domain.co.uk."
        metadata = self.extractor.extract(text)
        self.assertIn("test@test.com", metadata["emails"])
        self.assertIn("admin@domain.co.uk", metadata["emails"])
        self.assertEqual(len(metadata["emails"]), 2)

    def test_dates(self):
        text = "Event dates: 2024-01-01 to 2024-02-15."
        metadata = self.extractor.extract(text)
        self.assertIn("2024-01-01", metadata["dates"])
        self.assertIn("2024-02-15", metadata["dates"])

    def test_keywords(self):
        text = "apple banana apple orange apple banana"
        metadata = self.extractor.extract(text)
        # Apple should be most common
        self.assertEqual(metadata["keywords"][0], "apple")
        self.assertEqual(metadata["keywords"][1], "banana")

    def test_stopwords_filter(self):
        text = "the and a an is in it of to for with on that this word"
        metadata = self.extractor.extract(text)
        self.assertIn("word", metadata["keywords"])
        self.assertNotIn("the", metadata["keywords"])

if __name__ == "__main__":
    unittest.main()
