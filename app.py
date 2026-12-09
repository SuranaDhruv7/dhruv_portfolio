import base64
import pathlib

import streamlit as st

st.set_page_config(
    page_title="Dhruv Surana | Data Analyst & Data Scientist",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE = pathlib.Path(__file__).parent
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"


def b64(rel_path: str) -> str:
    return base64.b64encode((BASE / rel_path).read_bytes()).decode()


html = (BASE / "portfolio_template.html").read_text(encoding="utf-8")
html = html.replace("__RESUME__", f"data:{DOCX};base64," + b64("assets/Dhruv_Surana_resume.docx"))

# Full-screen look: hide Streamlit chrome and let the portfolio fill the window
st.markdown(
    """
    <style>
    #MainMenu, header, footer {visibility: hidden; height: 0;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {height: 100vh !important; width: 100% !important; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

if hasattr(st, "iframe"):  # newer Streamlit versions
    st.iframe(html, height=900)
else:  # older Streamlit versions
    import streamlit.components.v1 as components

    components.html(html, height=900, scrolling=True)

# Backup download button (below the page) in case a browser blocks the in-page download
with open(BASE / "assets" / "Dhruv_Surana_resume.docx", "rb") as f:
    st.download_button("⬇ Download Resume", f, file_name="Dhruv_Surana_Resume.docx", mime=DOCX)
