# 📄 AI Document Structuring (PDF → Excel Extractor)

This project extracts **structured Key:Value data** from PDF documents using:

- **Local LLM (Mistral) running through Ollama**
- **Python backend pipeline**
- **Streamlit-based frontend UI**

The system reads unstructured PDF text, chunks it, sends chunks to the local LLM, validates the extracted pairs, and outputs a clean Excel file.

---

## 🚀 Features

- Upload any PDF
- Extract raw text using PDFMiner
- Chunk large documents for LLM processing
- Use **Mistral (via Ollama)** to convert text → key:value pairs
- Validate missing fields & normalize keys
- Export clean data to Excel
- Streamlit UI for end-user interaction
- Optional sample PDF included

---

## 🗂️ Project Structure

ai-document-structuring/
│
├── demo_app/
│ ├── app.py # Streamlit frontend
│
├── src/
│ ├── extract_text.py # PDF text extraction
│ ├── chunker.py # Text chunking logic
│ ├── llm_extractor.py # Mistral (Ollama) calls + KV extraction
│ ├── validator.py # Key normalization + validation
│ ├── excel_writer.py # Excel export
│ ├── main.py # CLI pipeline runner
│
├── data/
│ ├── Data Input.pdf # Sample input PDF
│ ├── uploaded_input.pdf # User-uploaded file (runtime)
│
├── output/
│ ├── structured_output.xlsx # Excel output (runtime)
│
├── requirements.txt
├── README.md
├── .gitignore


---

## 🛠️ Installation

### 1️⃣ Clone this repository
git clone https://github.com/
<your-username>/ai-document-structuring.git
cd ai-document-structuring

### 2️⃣ Create & activate a virtual environment

python -m venv venv
venv\Scripts\activate # Windows


### 3️⃣ Install dependencies

pip install -r requirements.txt


---

## 🤖 Install & Run Mistral (Ollama)

1. Install Ollama:  
   https://ollama.com/download

2. Pull the Mistral model:

ollama pull mistral


3. Start the Ollama server:

ollama serve


Ollama will now run at:



http://localhost:11434

---

## ▶️ Run the Full Extraction Pipeline (CLI)

python -m src.main


This reads:

data/Data Input.pdf


and generates:

output/structured_output.xlsx


---

## 🎨 Run the Streamlit App (Frontend UI)

streamlit run demo_app/app.py


Features:

- Upload PDF
- View raw extracted text
- LLM-based key:value extraction
- Download Excel output

---
## 🌐 Deployment

This project is designed to run **locally** because it relies on a local LLM
(Mistral via Ollama). Cloud deployment is not required for this assignment.


