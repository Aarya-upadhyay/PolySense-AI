
import os
from pathlib import Path
import streamlit as st

# ---------------- PROJECT SETUP ----------------

PROJECT_ROOT = Path(__file__).resolve().parent
os.chdir(PROJECT_ROOT)

from main import ask_policy_question
from ingestion.process_policies import process_policies
from retrieval.policy_insights import (
    get_available_policies,
    get_policy_context
)
from generation.answer_generator import generate_answer


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="PolySense AI",
    page_icon="🛡️",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 2rem;
}

.hero {
    padding: 30px;
    border-radius: 15px;
    background: linear-gradient(120deg, #172554, #2563eb);
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
}

.hero p {
    color: #e0e7ff;
    font-size: 17px;
}

.chat-user {
    background-color: #dbeafe;
    padding: 15px;
    border-radius: 12px;
    margin: 10px 0;
}

.chat-assistant {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- SIDEBAR ----------------

st.sidebar.title("🛡️ PolySense AI")
st.sidebar.caption("Understand. Analyze. Compare.")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Upload Policies",
        "AI Policy Assistant",
        "Policy Quick Insights",
        "About Project"
    ]
)


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>PolySense AI</h1>
        <p>Your AI-powered Health Insurance Policy Intelligence Platform</p>
        <p>Understand policies. Analyze coverage. Make informed decisions.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Welcome to PolySense AI 👋")

    st.write(
        "PolySense AI helps users understand health insurance "
        "documents using Retrieval-Augmented Generation (RAG)."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("AI Model", "Qwen3 4B")

    with col2:
        st.metric("Embedding Model", "Nomic Embed")

    with col3:
        st.metric("Architecture", "RAG")

    st.divider()

    st.subheader("🚀 Key Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### 📄 Policy Upload
        Upload health insurance policy PDFs.

        ### 🤖 AI Policy Assistant
        Ask questions and receive answers based on policy documents.
        """)

    with col2:
        st.markdown("""
        ### 📊 Policy Quick Insights
        Generate structured summaries of important policy details.

        ### 🔍 Source References
        View the document and page number supporting an answer.
        """)


# ==================================================
# UPLOAD POLICIES
# ==================================================

elif page == "Upload Policies":

    st.title("📄 Upload Health Insurance Policies")

    st.write(
        "Upload your health insurance policy PDF documents "
        "to make them available for AI analysis."
    )

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        upload_folder = PROJECT_ROOT / "data" / "uploaded_policies"
        upload_folder.mkdir(parents=True, exist_ok=True)

        if st.button("Process Policy Documents", type="primary"):

            try:
                for uploaded_file in uploaded_files:

                    file_path = upload_folder / uploaded_file.name

                    with open(file_path, "wb") as file:
                        file.write(uploaded_file.getbuffer())

                with st.spinner("Processing policy documents..."):

                    process_policies(str(upload_folder))

                st.success("Policy documents processed successfully!")

            except Exception as e:
                st.error(f"An error occurred: {e}")


# ==================================================
# AI POLICY ASSISTANT
# ==================================================

elif page == "AI Policy Assistant":

    st.title("🤖 AI Policy Assistant")

    st.write(
        "Ask questions about your uploaded health insurance policies."
    )

    # Display previous chat messages

    for message in st.session_state.messages:

        if message["role"] == "user":

            st.markdown(
                f'<div class="chat-user">👤 <b>You:</b><br>{message["content"]}</div>',
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f'<div class="chat-assistant">🛡️ <b>PolySense AI:</b><br>{message["content"]}</div>',
                unsafe_allow_html=True
            )

            if message.get("citations"):

                with st.expander("📚 View Sources"):

                    for citation in message["citations"]:

                        st.write(
                            f"📄 {citation['source']} — Page {citation['page']}"
                        )

    question = st.chat_input("Ask something about your policy...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.spinner("Analyzing your question..."):

            try:

                answer, citations = ask_policy_question(question)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "citations": citations
                })

            except Exception as e:

                st.error(f"Error: {e}")

        st.rerun()

    if st.button("Clear Chat"):

        st.session_state.messages = []
        st.rerun()


# ==================================================
# POLICY QUICK INSIGHTS
# ==================================================

elif page == "Policy Quick Insights":

    st.title("📊 Policy Quick Insights")

    st.write(
        "Get an AI-generated summary of important details "
        "from your health insurance policy."
    )

    try:

        policies = get_available_policies()

        if not policies:

            st.warning(
                "No processed policies found. Please upload "
                "and process a policy first."
            )

        else:

            selected_policy = st.selectbox(
                "Select a Health Insurance Policy",
                policies
            )

            if st.button(
                "Generate Policy Insights",
                type="primary"
            ):

                context = get_policy_context(selected_policy)

                if not context.strip():

                    st.warning("No policy content found.")

                else:

                    prompt = f"""
You are PolySense AI, a health insurance policy analyst.

Analyze the following policy and extract these details:

1. Hospitalization Coverage
2. Initial Waiting Period
3. Pre-existing Disease Waiting Period
4. Room Rent Limit
5. Important Exclusions
6. Other Important Conditions

Rules:
- Use ONLY the provided policy content.
- Never invent policy details.
- If information is unavailable, write:
  "Not specified in the policy text."
- Mention page numbers wherever possible.
- Explain everything in simple language.
- Present the result with clear headings and bullet points.

Policy Document: {selected_policy}

Policy Content:
{context}
"""

                    with st.spinner(
                        "AI is analyzing your policy..."
                    ):

                        insights = generate_answer(
                            "Generate a structured summary of this policy.",
                            prompt
                        )

                    st.success("Policy analysis completed!")

                    st.divider()

                    st.subheader("📋 Policy Summary")

                    st.caption(
                        f"Document: {selected_policy}"
                    )

                    st.markdown(insights)

                    st.divider()

                    st.info(
                        "This summary is generated from the available "
                        "policy text. Always refer to the original "
                        "document for complete terms and conditions."
                    )

    except Exception as e:

        st.error(f"Unable to generate policy insights: {e}")


# ==================================================
# ABOUT PROJECT
# ==================================================

elif page == "About Project":

    st.title("ℹ️ About PolySense AI")

    st.markdown("""
    ## 🛡️ PolySense AI

    **Understand. Analyze. Compare.**

    PolySense AI is an AI-powered Health Insurance Policy
    Intelligence Platform that helps users understand complex
    insurance documents through Natural Language Processing
    and Retrieval-Augmented Generation (RAG).

    ### 🎯 Problem Statement

    Health insurance policies contain complex terms, waiting
    periods, exclusions, and coverage conditions. Understanding
    these documents can be difficult for ordinary users.

    ### 💡 Our Solution

    PolySense AI allows users to upload policy documents,
    ask questions in natural language, and receive answers
    grounded in the uploaded policy content.

    ### ⚙️ Technology Stack

    - Python
    - Streamlit
    - Ollama
    - Qwen3 4B
    - Nomic Embed Text
    - ChromaDB
    - Retrieval-Augmented Generation (RAG)
    - PyPDF

    ### 🔄 How It Works

    1. Upload a health insurance policy PDF.
    2. Extract text from the PDF.
    3. Divide the text into smaller chunks.
    4. Generate embeddings using Nomic Embed.
    5. Store embeddings in ChromaDB.
    6. Retrieve relevant information for user questions.
    7. Generate answers using the Qwen3 language model.

    ### 🚀 Current Features

    - PDF Policy Upload
    - RAG-based AI Question Answering
    - Multiple Policy Document Support
    - Source and Page References
    - Policy Quick Insights
    """)

    st.divider()

    st.caption(
        "PolySense AI | AI-Powered Health Insurance Policy Intelligence"
    )
