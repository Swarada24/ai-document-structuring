# src/chunker.py
import re
from typing import List

SECTION_KEYWORDS = [
    "born", "birth", "birthdate", "age", "national", "nationality", "citizen",
    "joined", "company", "salary", "role", "position", "education",
    "certification", "certified", "score", "score of", "skills", "proficien",
    "experience", "worked", "work"
]

def split_into_paragraphs(text: str) -> List[str]:
    # First split on double newlines
    paras = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]
    return paras

def chunk_text(text: str, max_chars: int = 1000) -> List[str]:
    """
    Convert large text into smaller chunks for LLM. Tries to keep paragraphs intact;
    splits long paragraphs by sentences.
    """
    paras = split_into_paragraphs(text)
    chunks = []
    for p in paras:
        if len(p) <= max_chars:
            chunks.append(p)
        else:
            # naive sentence split, preserving punctuation
            sentences = re.split(r'(?<=[.!?])\s+', p)
            cur = []
            for s in sentences:
                if sum(len(x) for x in cur) + len(s) + 1 <= max_chars:
                    cur.append(s)
                else:
                    chunks.append(" ".join(cur).strip())
                    cur = [s]
            if cur:
                chunks.append(" ".join(cur).strip())
    # optionally prioritize segments that contain section keywords (no reordering here)
    return chunks
