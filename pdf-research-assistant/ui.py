from pathlib import Path
import tempfile

import streamlit as st

from app.services.pdf_service import PDFService
from app.services.research_service import ResearchService

st.set_page_config(
    page_title="PDF Research Assistant",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Enterprise PDF Research Assistant")

pdf_service = PDFService()
research_service = ResearchService()

# ----------------------------
# Sidebar
# ----------------------------

st.sidebar.title("Documents")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDF Files",
    type=["pdf"],
    accept_multiple_files=True,
)

# ----------------------------
# Upload PDFs
# ----------------------------

if uploaded_files:

    for uploaded_file in uploaded_files:

        with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
        ) as tmp:

            tmp.write(uploaded_file.read())

            temp_path = Path(tmp.name)

        response = pdf_service.ingest_pdf(
            pdf_path=temp_path,
            original_filename=uploaded_file.name
        )

        st.sidebar.success(
            f"{uploaded_file.name} : {response.message}"
        )

# ----------------------------
# Load Documents
# ----------------------------

results = pdf_service.vector_store_service.collection.get(
    include=["metadatas"]
)

documents = sorted(
    list(
        {
            meta["document_name"]
            for meta in results["metadatas"]
        }
    )
)

selected_document = st.sidebar.selectbox(
    "Search In",
    ["All Documents"] + documents
)

document_name = None

if selected_document != "All Documents":
    document_name = selected_document

# ----------------------------
# Chat History
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ----------------------------
# User Question
# ----------------------------

question = st.chat_input(
    "Ask anything about your PDFs..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        placeholder = st.empty()

        answer = ""

        for token in research_service.ask_stream(
                question=question,
                document_name=document_name,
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
        document_name=document_name,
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

            st.code(
                chunk.content
            )

            st.divider()