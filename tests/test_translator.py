import unittest
from translator import translate_text


class TranslatorTests(unittest.TestCase):

    def test_translation_not_empty(self):
        result = translate_text("Bonjour", "fr", "en")
        self.assertTrue(len(result) > 0)

    def test_translation_changes_text(self):
        result = translate_text("Bonjour", "fr", "en")
        self.assertNotEqual(result.lower(), "bonjour")


if __name__ == "__main__":
    unittest.main()
