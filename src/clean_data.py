from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw/helpdesk_tickets.csv")
OUT_PATH = Path("data/processed/clean_tickets.csv")


def load_and_clean(raw_path: Path = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(raw_path)

    # Standardize column names
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # Remove exact duplicate rows
    df = df.drop_duplicates().copy()

    # Example timestamp parsing (adjust column names to match your dataset)
    for col in ["created_at", "resolved_at", "closed_at"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df


if __name__ == "__main__":
    cleaned_df = load_and_clean()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned_df.to_csv(OUT_PATH, index=False)
    print(f"Saved cleaned data to {OUT_PATH} with shape {cleaned_df.shape}")