# Netflix Dataset Analysis - Advanced Single-file Streamlit App

This project contains a single-file Streamlit app (`app.py`) that implements a Netflix-themed advanced dashboard with a top horizontal navigation bar (no Streamlit pages sidebar).

## Files
- `app.py` : Main Streamlit application (single file with all pages built-in)
- `Netflix Dataset.csv` : (Please place your dataset file in the same folder)
- `requirements.txt` : Python dependencies

## How to run (VS Code)
1. Open this folder in VS Code.
2. Create a virtual environment (optional but recommended):
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Make sure `Netflix Dataset.csv` is present in the folder (same name).
5. Run the app:
   ```bash
   streamlit run app.py
   ```
6. Open the Local URL shown in the terminal (usually http://localhost:8501).

## Notes on Streamlit API changes
- The app uses `width='stretch'` (replacement for `use_container_width=True`). If Streamlit issues warnings, follow the terminal guidance (use 'stretch' / 'content' mapping).
- If you see warnings about `use_column_width`, replace with `width='stretch'` (or explicit integer width).

