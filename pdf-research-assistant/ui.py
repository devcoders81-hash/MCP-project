from pathlib import Path
import tempfile

import streamlit as st

from app.services.pdf_service import PDFService
from app.services.research_service import ResearchService

st.set_page_config(
    page_title="Enterprise PDF Research Assistant",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Enterprise PDF Research Assistant")

pdf_service = PDFService()
research_service = ResearchService()

# ============================================================
# Sidebar
# ============================================================

st.sidebar.header("Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Upload one or more PDF files",
    type=["pdf"],
    accept_multiple_files=True,
)

# ============================================================
# Upload PDFs
# ============================================================

if uploaded_files:

    progress = st.sidebar.progress(0)

    for index, uploaded_file in enumerate(uploaded_files):

        with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
        ) as tmp:

            tmp.write(uploaded_file.read())

            temp_path = Path(tmp.name)

        response = pdf_service.ingest_pdf(
            pdf_path=temp_path,
            original_filename=uploaded_file.name,
        )

        st.sidebar.success(
            f"{uploaded_file.name} : {response.message}"
        )

        progress.progress((index + 1) / len(uploaded_files))

# ============================================================
# Show Indexed Documents
# ============================================================

st.sidebar.divider()

results = pdf_service.vector_store_service.collection.get(
    include=["metadatas"]
)

documents = sorted(
    {
        meta["document_name"]
        for meta in results["metadatas"]
    }
)

st.sidebar.subheader("Indexed Documents")

if documents:

    for doc in documents:
        st.sidebar.write(f"📄 {doc}")

else:
    st.sidebar.info("No PDF uploaded.")

# ============================================================
# Chat History
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ============================================================
# User Question
# ============================================================

question = st.chat_input(
    "Ask a question about your documents..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        placeholder = st.empty()

        answer = ""

        for token in research_service.ask_stream(
                question=question,
        ):

            answer += token

            placeholder.markdown(answer + "▌")

        placeholder.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )

    response = research_service.ask(
        question=question,
    )

    with st.expander("Retrieved Sources"):

        for chunk in response.retrieved_chunks:

            st.markdown(
                f"""
**Document:** {chunk.document_name}

**Page:** {chunk.page_number}

**Chunk:** {chunk.chunk_index}

**Vector Score:** {chunk.vector_score:.4f}

**Rerank Score:** {chunk.rerank_score:.4f}
"""
            )

            st.code(chunk.content)

            st.divider()