import re
from typing import AsyncIterator

from src.domain.entities import FrequencyReport
from src.domain.ports import LemmatizerPort


_WORD_RE = re.compile(r"[a-zA-Zа-яА-ЯёЁ]+")


async def build_frequency_report(
        lines: AsyncIterator[str],
        lemmatizer: LemmatizerPort,
):
    report = FrequencyReport()
    line_index = 0

    async for raw_line in lines:
        tokens = _WORD_RE.findall(raw_line)
        for token in tokens:
            lemma = lemmatizer.lemmatize(token.lower())
            if lemma:
                report.record_word(lemma, line_index)
        line_index += 1

    report.total_lines = max(line_index, 1)
    report.finalize()
    return report