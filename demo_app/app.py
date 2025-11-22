# demo_app/app.py
import streamlit as st
import sys
import os
import pandas as pd

# Allow imports from src/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.extract_text import extract_text_from_pdf
from src.chunker import chunk_text
from src.llm_extractor import extract_from_chunks
from src.validator import ensure_coverage, normalize_keys
from src.excel_writer import write_excel

# ------------------------------
# Streamlit UI Setup
# ------------------------------
st.set_page_config(page_title="PDF → Excel Extractor", layout="wide")
st.title("AI-Powered PDF → Excel Extractor (Mistral via Ollama)")

# ------------------------------
# SESSION STATE FIX
# ------------------------------
if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = None

# ------------------------------
# File upload + sample button
# ------------------------------
uploaded = st.file_uploader("Upload PDF", type=["pdf"])
if st.button("Use sample file"):
    st.session_state.pdf_path = "data/Data Input.pdf"

# If a file is uploaded, save it correctly
if uploaded is not None:
    save_path = "data/uploaded_input.pdf"
    with open(save_path, "wb") as f:
        f.write(uploaded.getbuffer())
    st.session_state.pdf_path = save_path

# If no file chosen yet → stop
if not st.session_state.pdf_path:
    st.info("Upload a PDF or use the sample file.")
    st.stop()

pdf_path = st.session_state.pdf_path
st.write(f"📄 **Selected file:** `{pdf_path}`")

# ------------------------------
# RUN EXTRACTION BUTTON
# ------------------------------
if st.button("Run extraction"):
    # Step 1: Extract text
    with st.spinner("Extracting text from PDF..."):
        text = extract_text_from_pdf(pdf_path)

    st.subheader("Raw Extracted Text (Preview)")
    st.write(text[:4000] + ("..." if len(text) > 4000 else ""))

    # Step 2: Chunk text + run Mistral
    with st.spinner("Chunking text + calling Mistral (Ollama)..."):
        chunks = chunk_text(text, max_chars=900)
        items = extract_from_chunks(chunks)

        # Post-processing
        items = ensure_coverage(items, text)
        items = normalize_keys(items)

    # Step 3: Display results
    df = pd.DataFrame(items)
    if "comments" not in df.columns:
        df["comments"] = ""
    st.subheader("Extracted Key-Value Pairs")
    st.dataframe(df)

    # Step 4: Save to Excel
    out_file = write_excel(items, out_path="demo_Output.xlsx")
    st.success(f"Excel saved: {out_file}")

    with open(out_file, "rb") as f:
        st.download_button("Download Excel",
                           data=f,
                           file_name="Output.xlsx",
                           mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
