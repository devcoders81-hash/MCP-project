# High Level Design

## Architecture

                   User
                     │
                     ▼
              Streamlit UI
                     │
                     ▼
          Research Assistant
                     │
      ┌──────────────┼──────────────┐
      ▼                             ▼
 PDF Processing                 MCP Client
      │                             │
      ▼                             ▼
Embedding Service             MCP Server
      │                             │
      ▼                             ▼
 Vector Database            PDF Services
      │
      ▼
 Retriever
      │
      ▼
 LLM
      │
      ▼
 Response

---

## Components

### UI Layer

Responsible for:

- Upload PDF
- Ask Questions
- Display Answers

---

### PDF Service

Responsible for:

- Reading PDFs
- Metadata Extraction

---

### Chunk Service

Responsible for:

- Text Cleaning
- Chunk Generation

---

### Embedding Service

Responsible for:

- Embedding Generation

---

### Vector Store

Responsible for:

- Insert
- Search
- Delete

---

### Retrieval Service

Responsible for:

- Similarity Search

---

### Generation Service

Responsible for:

- Prompt Construction
- LLM Calls