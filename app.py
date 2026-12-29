import json
import os
import streamlit as st

from src.extractor import extract_text_from_pdf
from src.memory import MEMORY_FILE, save_summary
from src.summarizer import summarize_paper

st.set_page_config(
    page_title="Kestrel AI Research Agent",
    page_icon="🦅",
    layout="wide",
)

st.markdown(
    """
    <style>
        .main-title {
            font-size: 2.2rem;
            font-weight: 700;
            color: #60A5FA;
            margin-bottom: 0.2rem;
        }
        .sub-title {
            font-size: 1rem;
            color: #9CA3AF;
            margin-bottom: 1.5rem;
        }
        .summary-box {
            background-color: #111827;
            border: 1px solid #1F2937;
            border-left: 4px solid #3B82F6;
            padding: 1.2rem;
            border-radius: 8px;
            margin-top: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">Kestrel AI Research Agent</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Upload a research paper PDF • Extract structured insights • Save to persistent memory</div>',
    unsafe_allow_html=True,
)

tab1, tab2 = st.tabs(["Analyze Paper", "Memory (History)"])

with tab1:
    uploaded_file = st.file_uploader("Upload a research paper (PDF)", type=["pdf"])

    if uploaded_file is not None:
        st.caption(f"Selected: **{uploaded_file.name}** ({uploaded_file.size / 1024:.1f} KB)")

        if st.button("Generate Summary", type="primary"):
            temp_path = f"temp_{uploaded_file.name}"

            try:
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                with st.spinner("Extracting text and generating summary with Gemini..."):
                    paper_text = extract_text_from_pdf(temp_path)
                    summary = summarize_paper(paper_text)
                    save_summary(uploaded_file.name, summary)

                st.success("Summary generated and saved to history.json!")
                st.markdown('<div class="summary-box">', unsafe_allow_html=True)
                st.markdown(summary)
                st.markdown("</div>", unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Error: {e}")

            finally:
                if os.path.exists(temp_path):
                    os.remove(temp_path)

with tab2:
    st.subheader("Saved Research Summaries")

    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            try:
                history = json.load(file)
            except json.JSONDecodeError:
                history = []

        if history:
            for item in reversed(history):
                with st.expander(f"{item['file_name']} — {item['timestamp']}"):
                    st.markdown(item["summary"])
        else:
            st.info("No summaries saved yet.")
    else:
        st.info("No history found yet. Analyze a PDF to get started.")