# src/llm_extractor.py
import requests
import json
from typing import List, Dict

OLLAMA_API = "http://localhost:11434/api/generate"  # Ollama local endpoint
MODEL_NAME = "mistral"  # change if your Ollama model name differs (e.g., "mistral:7b")

PROMPT_TEMPLATE = """
You are an information extraction assistant. Extract *all* key:value pairs from the following text.
Rules:
- Do NOT summarize the text.
- Keep the exact original wording from the text for values (do not paraphrase).
- If a value is multi-line, preserve line breaks within the value.
- If a clear key name is not present, create a short meaningful key (like "Notes" or "Misc").
- Put any surrounding context or explanatory sentences into "comments".
- Return valid JSON only, in this exact schema (list of objects):

[
  {{
    "key": "<KEY>",
    "value": "<VALUE - exact original wording>",
    "comments": "<COMMENTS - any contextual notes or blank>"
  }},
  ...
]

Text:
"""
MAX_RETRIES = 2

def call_mistral_ollama(prompt: str, model: str = MODEL_NAME, temperature: float = 0.0) -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "temperature": temperature,
        "max_new_tokens": 1024,
        "stream": False
    }
    for attempt in range(MAX_RETRIES):
        resp = requests.post(OLLAMA_API, json=payload, timeout=300)
        if resp.status_code == 200:
            data = resp.json()
            # Ollama's response key differs by versions; try common possibilities
            if isinstance(data, dict):
                if "response" in data:
                    return data["response"]
                if "text" in data:
                    return data["text"]
                # try whole JSON string
                return json.dumps(data)
            else:
                return str(data)
        else:
            # simple retry
            continue
    resp.raise_for_status()

def extract_kv_from_chunk(chunk: str) -> List[Dict]:
    """
    Send chunk to Mistral (via Ollama) and parse returned JSON.
    Returns a list of dicts with keys: key, value, comments.
    """
    prompt = PROMPT_TEMPLATE + "\n\n" + chunk + "\n\n"
    raw = call_mistral_ollama(prompt)
    # Try to parse JSON out of the response text.
    # Some LLM responses may include leading/trailing text — attempt to find the JSON array.
    try:
        # find first '[' and last ']' to cut JSON array
        start = raw.find('[')
        end = raw.rfind(']') + 1
        json_text = raw[start:end]
        parsed = json.loads(json_text)
        # normalize to expected dicts
        out = []
        for obj in parsed:
            key = obj.get("key", "").strip()
            value = obj.get("value", "").strip()
            comments = obj.get("comments", "").strip()
            out.append({"key": key, "value": value, "comments": comments})
        return out
    except Exception as e:
        # If parsing fails, return a fallback item that preserves the chunk
        return [{"key": "Unparsed Chunk", "value": chunk.strip(), "comments": f"LLM parse error: {str(e)}"}]

def extract_from_chunks(chunks: List[str]) -> List[Dict]:
    all_items = []
    for ch in chunks:
        items = extract_kv_from_chunk(ch)
        # If LLM returns nothing, add chunk as Unassigned
        if not items:
            all_items.append({"key": "Unassigned", "value": ch.strip(), "comments": ""})
        else:
            all_items.extend(items)
    return all_items
