from dataclasses import dataclass, field


@dataclass
class WordFrequency:
    lemma: str
    total_count: int = 0
    line_counts: list[int] = field(default_factory=list)

    def record_occurrence(self, line_index: int) -> None:
        self._ensure_line_exists(line_index)
        self.line_counts[line_index] += 1
        self.total_count += 1

    def _ensure_line_exists(self, line_index: int) -> None:
        while len(self.line_counts) <= line_index:
            self.line_counts.append(0)

    def pad_to_lines(self, total_lines: int) -> None:
        self._ensure_line_exists(total_lines - 1)

    @property
    def line_counts_csv(self) -> str:
        return ",".join(str(c) for c in self.line_counts)


@dataclass
class FrequencyReport:
    words: dict[str, WordFrequency] = field(default_factory=dict)
    total_lines: int = 0

    def record_word(
            self,
            lemma: str,
            line_index: int,
    ) -> None:
        if lemma not in self.words:
            self.words[lemma] = WordFrequency(lemma=lemma)
        self.words[lemma].record_occurrence(line_index)

    def finalize(self):
        for word_freq in self.words.values():
            word_freq.pad_to_lines(self.total_lines)

    def sorted_entries(self) -> list[WordFrequency]:
        return sorted(self.words.values(), key=lambda w: (-w.total_count, w.lemma))
