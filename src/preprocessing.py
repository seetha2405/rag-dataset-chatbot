"""Clean records and turn each one into a searchable document."""
import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    missing = {"question", "answer"} - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {missing}")
    # Keep the file row number (header is row 1) so answers can be traced back.
    df["source_row"] = df.index + 2
    df = df.dropna(subset=["question", "answer"])
    for col in ("question", "answer"):
        df[col] = df[col].astype(str).str.strip()
    df = df[(df["question"] != "") & (df["answer"] != "")]
    df = df[~df[["question", "answer"]].apply(lambda s: s.str.lower()).duplicated()]
    return df.reset_index(drop=True)


def make_documents(df: pd.DataFrame) -> list[dict]:
    # FAQ records are short, so one record = one chunk.
    return [
        {"text": f"Question: {r.question} Answer: {r.answer}", "source_row": int(r.source_row)}
        for r in df.itertuples()
    ]
