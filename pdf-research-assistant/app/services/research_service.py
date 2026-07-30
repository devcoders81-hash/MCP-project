from app.models.chat_response import ChatResponse
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService
from app.services.llm_service import LLMService
from app.services.reranker_service import RerankerService
from app.services.retrieval_service import RetrievalService
from app.services.hybrid_service import HybridService
from app.services.citation_service import CitationService
from app.services.memory_service import MemoryService

class ResearchService:

    def __init__(self):

        self.embedding_service = EmbeddingService()

        self.vector_store = VectorStoreService()
        self.reranker_service = RerankerService()
        self.retrieval = RetrievalService()
        self.hybrid = HybridService()
        self.llm = LLMService()
        self.citation_service = CitationService()
        self.memory_service = MemoryService()


    def ask(
            self,
            question: str,
            document_name:str|None = None,
    ) -> ChatResponse:
        retrieved_chunks = self.hybrid.retrieve(

            question=question,

            top_k=5,
            document_name=document_name
        )
        context = "\n\n".join(

            chunk.content

            for chunk in retrieved_chunks
        )
        print("=" * 100)
        print("QUESTION:")
        print(question)

        print("=" * 100)
        print("CONTEXT:")
        print(context)

        print("=" * 100)
        history=self.memory_service.get_history()
        answer = self.llm.generate(

            question=question,

            context=context,
            history=history,
        )
        self.memory_service.add_user_message(question)

        self.memory_service.add_assistant_message(answer)
        sources = self.citation_service.format_sources(
            retrieved_chunks
        )
        return ChatResponse(

            question=question,

            answer=answer,

            retrieved_chunks=retrieved_chunks,
            sources=sources
        )

    def ask_stream(
            self,
            question: str,
            document_name: str | None = None,
    ):
        history = self.memory_service.get_history()

        retrieved_chunks = self.hybrid.retrieve(
            question=question,
            top_k=20,
            document_name=document_name
        )

        retrieved_chunks = self.reranker_service.rerank(
            question=question,
            chunks=retrieved_chunks,
            top_k=5,
        )

        context = "\n\n".join(

            chunk.content

            for chunk in retrieved_chunks
        )

        answer = ""

        for token in self.llm.generate_stream(

                question=question,

                context=context,

                history=history,
        ):
            answer += token

            yield token

        self.memory_service.add_user_message(question)

        self.memory_service.add_assistant_message(answer)