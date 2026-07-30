class ConfidenceService:

    def calculate(self, chunks) -> tuple[float, str]:

        if not chunks:
            return 0.0, "Very Low"

        # ------------------------------
        # Cross Encoder Confidence
        # ------------------------------

        rerank_scores = [
            chunk.rerank_score
            for chunk in chunks
            if chunk.rerank_score != 0
        ]

        if rerank_scores:

            score = sum(rerank_scores) / len(rerank_scores)

        else:

            vector_scores = [
                chunk.vector_score
                for chunk in chunks
            ]

            score = sum(vector_scores) / len(vector_scores)

        # ------------------------------
        # Confidence Label
        # ------------------------------

        if score >= 0.90:
            label = "Very High"

        elif score >= 0.80:
            label = "High"

        elif score >= 0.65:
            label = "Medium"

        elif score >= 0.50:
            label = "Low"

        else:
            label = "Very Low"

        return round(score, 3), label