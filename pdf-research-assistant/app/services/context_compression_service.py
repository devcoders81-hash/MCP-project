import re

from app.models.retrieved_chunk import RetrievedChunk


class ContextCompressionService:

    def __init__(
            self,
            max_sentences_per_chunk: int = 3,
    ):
        self.max_sentences = max_sentences_per_chunk

    def compress(
            self,
            question: str,
            chunks: list[RetrievedChunk],
    ) -> str:

        question_words = set(
            question.lower().split()
        )

        selected_sentences = []

        seen = set()

        for chunk in chunks:

            sentences = self.split_sentences(
                chunk.content
            )

            scored = []

            for sentence in sentences:

                score = self.score_sentence(
                    sentence,
                    question_words,
                )

                scored.append(
                    (
                        score,
                        sentence,
                    )
                )

            scored.sort(
                reverse=True,
                key=lambda x: x[0]
            )

            count = 0

            for _, sentence in scored:

                clean = sentence.strip()

                if not clean:
                    continue

                if clean in seen:
                    continue

                seen.add(clean)

                selected_sentences.append(clean)

                count += 1

                if count >= self.max_sentences:
                    break

        return "\n\n".join(selected_sentences)

    @staticmethod
    def split_sentences(
            text: str,
    ) -> list[str]:

        return re.split(
            r"(?<=[.!?])\s+",
            text,
        )

    @staticmethod
    def score_sentence(
            sentence: str,
            question_words: set[str],
    ) -> int:

        words = set(
            sentence.lower().split()
        )

        return len(
            words.intersection(question_words)
        )