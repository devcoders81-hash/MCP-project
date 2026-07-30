from app.models.retrieved_chunk import RetrievedChunk


class RRFService:

    def __init__(
            self,
            k: int = 60,
    ):
        self.k = k

    def fuse(
            self,
            ranked_lists: list[list[RetrievedChunk]],
    ) -> list[RetrievedChunk]:

        scores = {}

        chunk_map = {}

        for retrieved in ranked_lists:

            for rank, chunk in enumerate(retrieved):

                key = (

                    chunk.document_name,

                    chunk.page_number,

                    chunk.chunk_index,

                )

                score = 1 / (self.k + rank + 1)

                scores[key] = scores.get(key, 0) + score

                chunk_map[key] = chunk

        ranked = sorted(

            scores.items(),

            key=lambda x: x[1],

            reverse=True,

        )

        results = []

        for key, score in ranked:

            chunk = chunk_map[key]

            chunk.similarity_score = round(score, 6)

            results.append(chunk)

        return results