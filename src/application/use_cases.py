import re

from src.infrastructure.lemmatizer import PymorphyLemmatizer
from src.domain.entities import FrequencyReport

_WORD_RE = re.compile(r"[a-zA-Zа-яА-ЯёЁ]+")


def build_frequency_report(
    file_path: str,
) -> FrequencyReport:
    lemmatizer = PymorphyLemmatizer()
    report = FrequencyReport()
    line_index = 0

    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            tokens = _WORD_RE.findall(raw_line)
            for token in tokens:
                lemma = lemmatizer.lemmatize(token.lower())
                if lemma:
                    report.record_word(lemma, line_index)
            line_index += 1

    report.total_lines = max(line_index, 1)
    report.finalize()
    return report
