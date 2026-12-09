# Dhruv Surana · Portfolio (Streamlit)

## Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit entry point (main file) |
| `portfolio_template.html` | The full portfolio page (design, effects, content) |
| `assets/Dhruv_Surana_resume.docx` | Resume used by the Download Resume buttons |
| `requirements.txt` | Python dependencies |
| `.streamlit/config.toml` | Dark theme and minimal toolbar |

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a new GitHub repository and upload everything in this folder (keep the same structure).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app** and choose your repository and branch.
4. Set **Main file path** to `app.py` and click **Deploy**.

## Editing later
- Text, skills, projects, links: edit `portfolio_template.html`.
- Resume: replace `assets/Dhruv_Surana_resume.docx` (keep the same file name).
- Commit to GitHub and Streamlit redeploys automatically.
