from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_data(file_path: str | Path) -> pd.DataFrame | None:
    """
    Load a CSV file into a pandas DataFrame.

    Args:
        file_path: Path to the CSV file (string or pathlib.Path).

    Returns:
        The loaded DataFrame on success, or None if loading fails.
    """
    path = Path(file_path)

    try:
        df = pd.read_csv(path)
        print(f"Successfully loaded {len(df)} rows from '{path}'.")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at '{path}'.")
    except pd.errors.EmptyDataError:
        print(f"Error: File is empty: '{path}'.")
    except Exception as exc:
        print(f"Error loading data from '{path}': {exc}")

    return None
