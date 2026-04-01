from abc import ABC, abstractmethod


class LemmatizerPort(ABC):
    @abstractmethod
    def lemmatize(self, word: str) -> str:
        ...
