"""Checks that every language offered has every UI string, on the real i18n files (like test_docs.py): what
is tested is the repo itself, so no made-up data is needed.

Run: python -m unittest discover -s tests

A key missing from a language falls back to English on the site (SPEC §5), so a missing translation shows
no error: it only shows English to a player who chose another language. That is how `tag.hidden.hint` went
untranslated in Chinese for weeks. A key that exists only in another language is a leftover of a key renamed
or removed in `en.json`.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
I18N = ROOT / "i18n"

# Keys a language may lack on purpose, with the reason: key -> set of languages. Keep it short, ideally
# empty: each entry is English on the site.
MAY_BE_MISSING = {}


def load(lang):
    return json.loads((I18N / f"{lang}.json").read_text(encoding="utf-8"))


class UiStringsTest(unittest.TestCase):
    def setUp(self):
        self.languages = [lang for lang in json.loads((I18N / "languages.json").read_text(encoding="utf-8"))
                          if lang != "en"]
        self.english = load("en")

    def test_every_language_has_every_english_key(self):
        for lang in self.languages:
            with self.subTest(lang):
                missing = {k for k in set(self.english) - set(load(lang))
                           if lang not in MAY_BE_MISSING.get(k, set())}
                self.assertEqual(sorted(missing), [], f"i18n/{lang}.json lacks these keys of en.json")

    def test_no_language_has_keys_english_lacks(self):
        for lang in self.languages:
            with self.subTest(lang):
                extra = set(load(lang)) - set(self.english)
                self.assertEqual(sorted(extra), [], f"i18n/{lang}.json has keys that en.json does not")

    def test_exceptions_are_still_needed(self):
        for key, langs in MAY_BE_MISSING.items():
            self.assertIn(key, self.english, f"MAY_BE_MISSING lists {key}, which en.json no longer has")
            for lang in langs:
                self.assertNotIn(key, load(lang), f"{key} is in i18n/{lang}.json now: drop it from MAY_BE_MISSING")
