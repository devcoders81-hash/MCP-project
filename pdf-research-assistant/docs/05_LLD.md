# Low Level Design

## Services

PDFService

Functions

- upload_pdf()
- extract_text()
- extract_metadata()

---

ChunkService

Functions

- clean_text()
- split_chunks()

---

EmbeddingService

Functions

- generate_embedding()
- generate_batch_embeddings()

---

VectorStoreService

Functions

- create_collection()
- add_documents()
- search()
- delete()

---

RetrieverService

Functions

- retrieve()

---

GenerationService

Functions

- answer_question()
- summarize()
- compare_documents()

---

MCP Server

Tools

- upload_pdf
- search_pdf
- summarize_pdf
- compare_pdf

---

MCP Client

Functions

- connect()
- list_tools()
- call_tool()