import pymorphy3

from src.domain.ports import LemmatizerPort


class PymorphyLemmatizer(LemmatizerPort):
    def __init__(self):
        self._morph = pymorphy3.MorphAnalyzer()

    def lemmatize(self, word: str) -> str:
        parsed = self._morph.parse(word)
        if parsed:
            return parsed[0].normal_form
        return word
