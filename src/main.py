# src/main.py
import os
from src.extract_text import extract_text_from_pdf
from src.chunker import chunk_text
from src.llm_extractor import extract_from_chunks
from src.validator import ensure_coverage, normalize_keys
from src.excel_writer import write_excel

# default file paths (use the ones already uploaded)
DATA_PDF = "data/Data Input.pdf"
EXPECTED_XLSX = "/mnt/data/Expected Output.xlsx"
OUTPUT_XLSX = "Output.xlsx"

def run_pipeline(pdf_path: str = DATA_PDF, out_xlsx: str = OUTPUT_XLSX):
    print(f"Reading PDF: {pdf_path}")
    text = extract_text_from_pdf(pdf_path)
    print("Chunking text...")
    chunks = chunk_text(text, max_chars=900)
    print(f"Generated {len(chunks)} chunks.")
    print("Extracting key:value pairs using local Mistral (Ollama)...")
    extracted = extract_from_chunks(chunks)
    print(f"LLM returned {len(extracted)} items.")
    print("Validating coverage and normalizing keys...")
    extracted = ensure_coverage(extracted, text)
    extracted = normalize_keys(extracted)
    print("Writing Excel...")
    out_path = write_excel(extracted, out_xlsx)
    print(f"Saved Excel to: {os.path.abspath(out_path)}")
    return out_path

if __name__ == "__main__":
    run_pipeline()
