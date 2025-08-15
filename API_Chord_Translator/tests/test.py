import unittest
from Chord_Translator.chord_translator import (
    get_semitone_offset, translate_chord)

class TestChordTranslatorAPI(unittest.TestCase):

    def test_get_semitone_offset(self):
        result = get_semitone_offset("C_standard")
        self.assertEqual(result, 4)
    
    def test_translate_chord(self):
        chords = ["C", "D", "E"]
        offset = 2
        result = translate_chord(chords, offset)
        expected = {"translated_chords": ["A#", "C", "D"]}
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()