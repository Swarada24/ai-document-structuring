# src/excel_writer.py
import pandas as pd
from typing import List, Dict

def write_excel(rows: List[Dict], out_path: str = "Output.xlsx"):
    """
    rows: list of dicts with keys: key, value, comments
    """
    df = pd.DataFrame(rows)
    # Ensure columns order
    cols = ["key", "value", "comments"]
    for c in cols:
        if c not in df.columns:
            df[c] = ""
    df = df[cols]
    df.columns = ["Key", "Value", "Comments"]  # capitalized to match expected output style
    df.to_excel(out_path, index=False)
    return out_path
