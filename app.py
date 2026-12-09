import base64
import pathlib

import streamlit as st

st.set_page_config(
    page_title="Dhruv Surana | Data Analyst & Data Scientist",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE = pathlib.Path(__file__).resolve().parent
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"


def project_files():
    return [p for p in BASE.rglob("*") if p.is_file() and ".git" not in p.parts]


def find(filename):
    """Find a file by name (case-insensitive) anywhere inside the project folder."""
    for p in project_files():
        if p.name.lower() == filename.lower():
            return p
    return None


# ---- Load the portfolio page -------------------------------------------------
template = find("portfolio_template.html")
if template is None:
    st.error("`portfolio_template.html` was not found in your GitHub repository.")
    st.write("Files Streamlit can see:")
    st.code("\n".join(sorted(str(p.relative_to(BASE)) for p in project_files())))
    st.stop()

html = template.read_text(encoding="utf-8")

# ---- Resume (optional: the site still works if it is missing) ----------------
resume = find("Dhruv_Surana_resume.docx")
if resume is None:
    docs = [p for p in project_files() if p.suffix.lower() == ".docx"]
    resume = docs[0] if docs else None

if resume is not None:
    data = base64.b64encode(resume.read_bytes()).decode()
    html = html.replace("__RESUME__", f"data:{DOCX};base64,{data}")
else:
    html = html.replace("__RESUME__", "#")

# ---- Full-screen look: hide Streamlit chrome ---------------------------------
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

# ---- Backup download button (below the page) ---------------------------------
if resume is not None:
    st.download_button("⬇ Download Resume", resume.read_bytes(), file_name="Dhruv_Surana_Resume.docx", mime=DOCX)
else:
    st.warning("Resume file (.docx) not found. Upload it to the `assets` folder in your GitHub repo.")
