# Functional Requirements

## FR-1 Upload PDF

Description

Users should be able to upload one or more PDF documents.

Inputs

- PDF File

Outputs

- Document ID
- Upload Status

---

## FR-2 Extract PDF Content

Description

Extract readable text from every page.

Outputs

- Page Number
- Text Content

---

## FR-3 Extract Metadata

Extract:

- Title
- Author
- Number of Pages
- File Size
- Creation Date

---

## FR-4 Chunk Document

Split extracted text into semantic chunks.

Configurable:

- Chunk Size
- Chunk Overlap

---

## FR-5 Generate Embeddings

Convert every chunk into embedding vectors.

---

## FR-6 Store Embeddings

Persist vectors inside the vector database.

---

## FR-7 Semantic Search

Retrieve the most relevant chunks for a user query.

---

## FR-8 Generate Answer

Use retrieved context to answer the user's question.

---

## FR-9 Summarize PDF

Generate:

- Short Summary
- Detailed Summary

---

## FR-10 Compare PDFs

Compare multiple uploaded documents.

Example:

Compare Policy A and Policy B

Return:

- Similarities
- Differences

---

## FR-11 Citation Support

Every answer should include:

- Document Name
- Page Number
- Chunk ID

---

## FR-12 Conversation Memory

Maintain conversation history during the session.