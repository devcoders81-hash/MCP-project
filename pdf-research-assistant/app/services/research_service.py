from app.models.chat_response import ChatResponse

from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService
from app.services.llm_service import LLMService
from app.services.reranker_service import RerankerService
from app.services.retrieval_service import RetrievalService
from app.services.hybrid_service import HybridService
from app.services.citation_service import CitationService
from app.services.memory_service import MemoryService
from app.services.query_rewrite_service import QueryRewriteService
from app.services.query_expansion_service import QueryExpansionService
from app.services.rrf_service import RRFService
from app.services.document_selector_service import DocumentSelectorService
from app.services.context_compression_service import ContextCompressionService
from app.services.confidence_service import ConfidenceService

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
        self.query_rewriter = QueryRewriteService()
        self.query_expander = QueryExpansionService()
        self.rrf_service = RRFService()
        self.document_selector = DocumentSelectorService()
        self.context_compression = ContextCompressionService()
        self.confidence_service = ConfidenceService()

    # =====================================================
    # Private Pipeline
    # =====================================================

    def _prepare_context(
            self,
            question: str,
            document_name: str | None,
    ):

        if document_name is None:
            document_name = self.document_selector.select_document(
                question
            )

        history = self.memory_service.get_history()

        rewritten_question = self.query_rewriter.rewrite(
            question=question,
            history=history,
        )

        expanded_queries = self.query_expander.expand(
            rewritten_question
        )

        print("=" * 100)
        print("Original Question")
        print(question)

        print("\nRewritten Question")
        print(rewritten_question)

        print("\nExpanded Queries")

        for q in expanded_queries:
            print("-", q)

        retrieved_lists = []

        for q in expanded_queries:

            chunks = self.hybrid.retrieve(
                question=q,
                top_k=10,
                document_name=document_name,
            )

            retrieved_lists.append(chunks)

        retrieved_chunks = self.rrf_service.fuse(
            ranked_lists=retrieved_lists
        )

        retrieved_chunks = self.reranker_service.rerank(
            question=rewritten_question,
            chunks=retrieved_chunks,
            top_k=5,
        )
        confidence_score, confidence_level = (
            self.confidence_service.calculate(
                retrieved_chunks
            )
        )

        print("=" * 100)
        print("CONFIDENCE")
        print(confidence_score)
        print(confidence_level)
        print("=" * 100)


        context = self.context_compression.compress(
            question=rewritten_question,
            chunks=retrieved_chunks,
        )



        print("=" * 100)
        print("Context")
        print(context)
        print("=" * 100)
        if confidence_level == "Very Low":

            answer = (
                "I couldn't find enough evidence in the uploaded "
                "document(s) to answer this question confidently."
            )

        else:

            answer = self.llm.generate(

                question=question,

                context=context,

                history=history,
            )


        return (
            history,
            rewritten_question,
            context,
            retrieved_chunks,
            confidence_score,
            confidence_level
        )

    # =====================================================
    # Normal Chat
    # =====================================================

    def ask(
            self,
            question: str,
            document_name: str | None = None,
    ) -> ChatResponse:

        (
            history,
            rewritten_question,
            context,
            retrieved_chunks,
            confidence_score,
            confidence_level
        ) = self._prepare_context(
            question,
            document_name,
        )

        answer = self.llm.generate(
            question=rewritten_question,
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

            sources="",

            confidence_score=confidence_score,

            confidence_level=confidence_level,
        )

    # =====================================================
    # Streaming Chat
    # =====================================================

    def ask_stream(
            self,
            question: str,
            document_name: str | None = None,
    ):

        (
            history,
            rewritten_question,
            context,
            retrieved_chunks,
            confidence_score,
            confidence_level
        ) = self._prepare_context(
            question,
            document_name,

        )

        answer = ""

        for token in self.llm.generate_stream(
                question=rewritten_question,
                context=context,
                history=history,
        ):

            answer += token

            yield token

        self.memory_service.add_user_message(question)
        self.memory_service.add_assistant_message(answer)