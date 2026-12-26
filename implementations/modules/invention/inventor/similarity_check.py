from __future__ import annotations

import os

from sentence_transformers import SentenceTransformer, util


SIMILARITY_THRESHOLD = 0.98
SIMILARITY_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"


class SemanticSimilarityChecker:
    """Detect semantic duplicates among generated constraints."""

    def __init__(self) -> None:
        self.model = SentenceTransformer(SIMILARITY_MODEL)

    def find_duplicate(self, semantics: str, existing_semantics: list[str]) -> str | None:
        for existing in existing_semantics:
            if self._similarity(semantics, existing) > SIMILARITY_THRESHOLD:
                return existing
        return None

    def _similarity(self, candidate: str, existing: str) -> float:
        common_prefix = os.path.commonprefix([candidate, existing])
        candidate_suffix = candidate[len(common_prefix) :]
        existing_suffix = existing[len(common_prefix) :]

        overall_similarity = util.cos_sim(
            self.model.encode(candidate),
            self.model.encode(existing),
        ).item()
        if candidate_suffix and existing_suffix:
            suffix_similarity = util.cos_sim(
                self.model.encode(candidate_suffix),
                self.model.encode(existing_suffix),
            ).item()
        else:
            suffix_similarity = 1.0 if not candidate_suffix and not existing_suffix else 0.0

        average_length = (len(candidate) + len(existing)) / 2
        if average_length == 0:
            return 1.0
        average_suffix_length = (len(candidate_suffix) + len(existing_suffix)) / 2
        return (
            len(common_prefix) / average_length * overall_similarity
            + average_suffix_length / average_length * suffix_similarity
        )
