from flask import Flask
from textblob import TextBlob
# from gingerit.gingerit import GingerIt
# import language_tool_python
from spellchecker import SpellChecker
import requests

class SpellCheckerModule:
    def __init__(self):
        # Use pyspellchecker for spelling
        self.spell_checker = SpellChecker()
        # self.grammar_check = GingerIt()
        # LanguageTool public API endpoint and HTTP session
        self.lt_api_url = 'https://api.languagetool.org/v2/check'
        self.session = requests.Session()
        self.request_timeout_seconds = 8.0
   
    def correct_spell(self, text):
        # Correct spelling using pyspellchecker
        if not text or not text.strip():
            return ""
        corrected_words = []
        for token in text.split():
            suggestion = self.spell_checker.correction(token)
            if suggestion is None:
                corrected_words.append(token)
                continue
            # Preserve capitalization pattern for simple cases
            if token.istitle():
                corrected_words.append(suggestion.title())
            elif token.isupper():
                corrected_words.append(suggestion.upper())
            else:
                corrected_words.append(suggestion)
        return " ".join(corrected_words)
 
    def correct_grammar(self, text):
        # Check grammar using LanguageTool Public HTTP API and return readable issues
        if not text or not text.strip():
            return []
        try:
            response = self.session.post(
                self.lt_api_url,
                data={
                    'text': text,
                    'language': 'en-US'
                },
                timeout=self.request_timeout_seconds
            )
            response.raise_for_status()
            payload = response.json()
        except Exception as e:
            return [f"Grammar service unavailable: {str(e)}"]

        matches = payload.get('matches', [])
        found_mistakes = []
        for m in matches:
            offset = m.get('offset', 0)
            length = m.get('length', 0)
            snippet = text[offset:offset + length]
            replacements = m.get('replacements', [])
            top_suggestions = ", ".join([r.get('value', '') for r in replacements[:3] if r.get('value')])
            message = m.get('message', 'Grammar issue')
            shown_snippet = snippet if snippet else "(no specific substring)"
            if top_suggestions:
                found_mistakes.append(f"'{shown_snippet}' -> {top_suggestions} ({message})")
            else:
                found_mistakes.append(f"'{shown_snippet}' ({message})")
        return found_mistakes

    def correct_grammar_text(self, text):
        # Return the text corrected by applying first suggested replacement for each match
        if not text or not text.strip():
            return ""
        try:
            response = self.session.post(
                self.lt_api_url,
                data={
                    'text': text,
                    'language': 'en-US'
                },
                timeout=self.request_timeout_seconds
            )
            response.raise_for_status()
            payload = response.json()
        except Exception:
            return text

        matches = payload.get('matches', [])
        # Build replacements as (start, end, replacement)
        replacements = []
        for m in matches:
            offset = m.get('offset', 0)
            length = m.get('length', 0)
            repl_list = m.get('replacements', [])
            if not repl_list:
                continue
            replacement_value = repl_list[0].get('value', '')
            replacements.append((offset, offset + length, replacement_value))
        # Apply replacements from left to right adjusting indices
        if not replacements:
            return text
        replacements.sort(key=lambda t: t[0])
        result_parts = []
        cursor = 0
        for start, end, repl in replacements:
            if start < cursor:
                # Overlapping/changed earlier; skip to avoid index drift
                continue
            result_parts.append(text[cursor:start])
            result_parts.append(repl)
            cursor = end
        result_parts.append(text[cursor:])
        return "".join(result_parts)

if __name__ == '__main__':
    obj = SpellCheckerModule()
    message = "Hello World. i like maschine learning.appple"
    print(obj.correct_spell(message))
    print(obj.correct_grammar(message))
    print(obj.correct_grammar_text(message))