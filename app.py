import json
import os
import streamlit as st

from src.extractor import extract_text_from_pdf
from src.memory import MEMORY_FILE, save_summary
from src.summarizer import summarize_paper


def load_history():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []


st.set_page_config(
    page_title="Kestrel AI Research Agent",
    page_icon="🦅",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom Modern UI/UX CSS
st.markdown(
    """
    <style>
        /* Background & Global Typography */
        .stApp {
            background: radial-gradient(circle at top left, #0f172a 0%, #020617 60%);
            color: #f1f5f9;
        }

        /* Hide default Streamlit chrome */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {background: transparent !important;}

        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #0b1120;
            border-right: 1px solid #1e293b;
        }

        /* Hero Banner */
        .hero-box {
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.2), rgba(15, 23, 42, 0.85));
            border: 1px solid rgba(59, 130, 246, 0.35);
            border-radius: 16px;
            padding: 24px 28px;
            margin-bottom: 24px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
        }
        .hero-title {
            font-size: 2.1rem;
            font-weight: 800;
            background: linear-gradient(90deg, #60a5fa, #a78bfa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
        }
        .hero-subtitle {
            color: #94a3b8;
            font-size: 1rem;
            margin-top: 6px;
            margin-bottom: 0;
        }

        /* Info / File Card */
        .file-card {
            background: rgba(15, 23, 42, 0.75);
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 14px 16px;
            margin-top: 12px;
            margin-bottom: 14px;
            font-size: 0.9rem;
            color: #cbd5e1;
        }

        /* Summary Result Card */
        .summary-card {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid #1e293b;
            border-left: 4px solid #3b82f6;
            border-radius: 14px;
            padding: 22px 26px;
            margin-top: 8px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
        }

        /* Primary Button */
        div.stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #2563eb, #4f46e5);
            color: #ffffff;
            border: none;
            border-radius: 10px;
            padding: 0.65rem 1.4rem;
            font-weight: 600;
            width: 100%;
            transition: all 0.2s ease;
        }
        div.stButton > button[kind="primary"]:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 20px rgba(37, 99, 235, 0.45);
        }

        /* File Uploader */
        [data-testid="stFileUploader"] {
            background: rgba(15, 23, 42, 0.6);
            border: 1px dashed #3b82f6;
            border-radius: 12px;
            padding: 12px;
        }

        /* Empty State Placeholder */
        .empty-state {
            background: rgba(15, 23, 42, 0.45);
            border: 1px dashed #334155;
            border-radius: 14px;
            padding: 40px 24px;
            text-align: center;
            color: #64748b;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: rgba(15, 23, 42, 0.7);
            border-radius: 8px 8px 0 0;
            padding: 10px 20px;
            color: #94a3b8;
        }
        .stTabs [aria-selected="true"] {
            background-color: rgba(37, 99, 235, 0.2) !important;
            color: #60a5fa !important;
            border-bottom: 2px solid #3b82f6 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

history = load_history()

# Sidebar
with st.sidebar:
    st.markdown("### 🦅 Kestrel Workspace")
    st.caption("AI Research Paper Assistant powered by Gemini.")
    st.divider()
    st.metric("Saved Summaries", len(history))

    if history:
        st.markdown("#### Recent Papers")
        for item in reversed(history[-5:]):
            st.caption(f"📄 {item['file_name']}")
    st.divider()
    st.caption("Persistent memory: `history.json`")

# Hero Header
st.markdown(
    """
    <div class="hero-box">
        <p class="hero-title">🦅 Kestrel AI Research Agent</p>
        <p class="hero-subtitle">Upload a research paper PDF • Extract structured insights • Save to persistent memory</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab1, tab2 = st.tabs(["📄 Analyze Paper", "🧠 Memory (History)"])

with tab1:
    col_left, col_right = st.columns([1.1, 2], gap="large")

    with col_left:
        st.markdown("#### Upload Document")
        uploaded_file = st.file_uploader(
            "Drag & drop a PDF research paper",
            type=["pdf"],
            label_visibility="collapsed",
        )

        if uploaded_file is not None:
            size_kb = uploaded_file.size / 1024
            st.markdown(
                f"""
                <div class="file-card">
                    <strong>File:</strong> {uploaded_file.name}<br/>
                    <strong>Size:</strong> {size_kb:.1f} KB
                </div>
                """,
                unsafe_allow_html=True,
            )
            generate_clicked = st.button("✨ Generate Summary", type="primary")
        else:
            generate_clicked = False
            st.caption("Supported format: PDF only.")

    with col_right:
        st.markdown("#### Structured Insights")
        if uploaded_file is not None and generate_clicked:
            temp_path = f"temp_{uploaded_file.name}"

            try:
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                with st.spinner("Extracting text and generating summary with Gemini..."):
                    paper_text = extract_text_from_pdf(temp_path)
                    summary = summarize_paper(paper_text)
                    save_summary(uploaded_file.name, summary)

                st.success("Summary generated and saved to history.json!")
                st.markdown('<div class="summary-card">', unsafe_allow_html=True)
                st.markdown(summary)
                st.markdown("</div>", unsafe_allow_html=True)

                st.download_button(
                    label="⬇️ Download Summary (.md)",
                    data=summary,
                    file_name=f"{os.path.splitext(uploaded_file.name)[0]}_summary.md",
                    mime="text/markdown",
                )

            except Exception as e:
                st.error(f"Error: {e}")

            finally:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
        else:
            st.markdown(
                """
                <div class="empty-state">
                    <p style="font-size: 1.05rem; margin-bottom: 4px;">No paper analyzed yet</p>
                    <p style="font-size: 0.9rem; margin: 0;">Upload a PDF on the left and click <strong>Generate Summary</strong>.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

with tab2:
    st.markdown("#### Saved Research Summaries")

    if history:
        search_query = st.text_input(
            "Search by filename",
            placeholder="Type a paper name to filter...",
        )
        filtered = [
            item
            for item in reversed(history)
            if search_query.lower() in item["file_name"].lower()
        ]

        if filtered:
            for item in filtered:
                with st.expander(f"📄 {item['file_name']} — {item['timestamp']}"):
                    st.markdown(item["summary"])
        else:
            st.info("No matching summaries found.")
    else:
        st.info("No history found yet. Analyze a PDF to get started.")