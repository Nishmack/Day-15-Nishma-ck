"""Capstone skeleton — full RAG pipeline added on Day 16."""

import streamlit as st

st.set_page_config(page_title="Course Q&A", page_icon="📚", layout="wide")

st.title("AI Engineering Course Q&A")
st.caption("Capstone Day 1 — spec and repo skeleton only.")

st.info(
    "🚧 Pipeline not built yet. See SPEC.md and ARCHITECTURE.md. "
    "Implementation starts on Capstone Day 2."
)

st.markdown("### Planned features")
st.markdown(
    "- Ask questions about course markdown in `data/`\n"
    "- Answers grounded in retrieved chunks with day citations\n"
    "- Prompt-injection guardrails from Day 12\n"
    "- Evaluation and deployment on later capstone days"
)
