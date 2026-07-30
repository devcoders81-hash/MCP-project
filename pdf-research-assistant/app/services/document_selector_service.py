from collections import Counter

from app.services.hybrid_service import HybridService


class DocumentSelectorService:

    def __init__(self):

        self.hybrid = HybridService()

    def select_document(
            self,
            question: str,
    ) -> str | None:

        chunks = self.hybrid.retrieve(

            question=question,

            top_k=15,

            document_name=None,
        )

        if not chunks:

            return None

        counter = Counter()

        for chunk in chunks:

            counter[chunk.document_name] += 1

        best_document = counter.most_common(1)[0][0]

        print("\nAuto Selected Document")

        print(best_document)

        return best_document