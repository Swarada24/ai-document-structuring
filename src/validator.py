# src/validator.py
import re
from typing import List, Dict

def split_sentences(text: str) -> List[str]:
    # lightweight sentence splitter; preserves original sentences as much as possible
    # split on punctuation followed by whitespace/newline
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return sentences

def ensure_coverage(extracted: List[Dict], original_text: str) -> List[Dict]:
    """
    Ensure every original sentence appears in either value or comments of extracted objects.
    If not present, append it into a special Unassigned row or add to comments of last item.
    """
    sentences = split_sentences(original_text)
    # create searchable combined text from extracted items
    combined_text = ""
    for it in extracted:
        combined_text += (it.get("value","") + " " + it.get("comments","") + " ")
    combined_text = combined_text.strip()

    missing = []
    for s in sentences:
        if s and s not in combined_text:
            missing.append(s)

    if not missing:
        return extracted

    # try to append missing sentences to a Comments field under "Missing Data" row
    missing_text = " ||| ".join(missing)
    extracted.append({
        "key": "Unassigned / Missing Sentences",
        "value": "",
        "comments": missing_text
    })
    return extracted

def normalize_keys(rows: List[Dict]) -> List[Dict]:
    """
    Basic normalization of key names to avoid duplicates.
    For this assignment we keep original keys but standardize minor variants.
    """
    mapping = {}
    normalized = []
    for r in rows:
        key = r.get("key","").strip()
        if not key:
            key = "Misc"
        k_norm = key.lower().replace(" ", "_")
        # If we've seen similar key, we can keep separate rows but avoid exact duplicates:
        if k_norm in mapping:
            # append index
            k_norm = f"{k_norm}_{mapping[k_norm]+1}"
            mapping[k_norm] = mapping.get(k_norm,0)+1
        else:
            mapping[k_norm] = 1
        r["key"] = r.get("key","").strip()
        normalized.append(r)
    return normalized
