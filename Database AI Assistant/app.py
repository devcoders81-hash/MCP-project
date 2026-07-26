import time
import pandas as pd
import streamlit as st

from services.database_assistant import ask_database


# ---------------------------------------
# Page Configuration
# ---------------------------------------

st.set_page_config(
    page_title="Database AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# ---------------------------------------
# Session State
# ---------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "response" not in st.session_state:
    st.session_state.response = None


# ---------------------------------------
# Sidebar
# ---------------------------------------

with st.sidebar:

    st.title("🤖 Database AI Assistant")

    st.markdown("---")

    st.success("Database Connected")

    st.write("**Database:** PostgreSQL")
    st.write("**LLM:** Llama 3.3 (Groq)")

    st.markdown("---")

    st.subheader("Query History")

    if st.session_state.history:

        for item in reversed(st.session_state.history[-10:]):
            st.write(f"• {item}")

    else:
        st.caption("No queries yet.")


# ---------------------------------------
# Main Page
# ---------------------------------------

st.title("🤖 Database AI Assistant")

st.write(
    "Ask questions about your PostgreSQL database using natural language."
)


question = st.text_area(
    "Enter your question",
    placeholder="Example: Show top 10 employees by salary",
    height=100
)


# ---------------------------------------
# Button
# ---------------------------------------

if st.button("Generate Report", use_container_width=True):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        start = time.perf_counter()

        response = ask_database(question)

        execution_time = time.perf_counter() - start

        st.session_state.response = response

        st.session_state.execution_time = execution_time

        st.session_state.history.append(question)


# ---------------------------------------
# Show Results
# ---------------------------------------

if st.session_state.response is not None:

    response = st.session_state.response

    if not response["success"]:

        st.error(response["error"])

    else:

        result = response["result"]

        if not result["success"]:

            st.error(result["error"])

        else:

            df = pd.DataFrame(result["data"])

            # ----------------------------
            # Metrics
            # ----------------------------

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Rows Returned",
                    result["row_count"]
                )

            with col2:
                st.metric(
                    "Execution Time",
                    f"{st.session_state.execution_time:.2f} sec"
                )

            st.divider()

            # ----------------------------
            # Generated SQL
            # ----------------------------

            with st.expander("Generated SQL", expanded=False):

                st.code(
                    response["generated_sql"],
                    language="sql"
                )

            # ----------------------------
            # Result Table
            # ----------------------------

            st.subheader("Query Result")

            if df.empty:

                st.warning("No records found.")

            else:

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

                # ----------------------------
                # CSV Download
                # ----------------------------

                csv = df.to_csv(index=False)

                st.download_button(
                    label="⬇ Download CSV",
                    data=csv,
                    file_name="database_report.csv",
                    mime="text/csv",
                    use_container_width=True
                )