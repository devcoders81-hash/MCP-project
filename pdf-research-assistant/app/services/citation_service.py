class CitationService:

    @staticmethod
    def format_sources(chunks):

        sources = []

        seen = set()

        for chunk in chunks:

            key = (

                chunk.document_name,

                chunk.page_number

            )

            if key in seen:

                continue

            seen.add(key)

            sources.append(

                {

                    "document": chunk.document_name,

                    "page": chunk.page_number

                }

            )

        return sources