"""
import pandas as pd
import json
import os

def parse_log(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".csv":
        return pd.read_csv(filepath)
    elif ext == ".json":
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return pd.DataFrame(data)
    elif ext in [".log", ".txt"]:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
        df = pd.DataFrame({"line": lines})
        return df
    else:
        raise ValueError("Unbekanntes Dateiformat: %s" % ext)

"""

"""
Parser module
Responsible for loading log files of different formats
"""

import os
import json
import pandas as pd


def load_log_file(file_path: str) -> pd.DataFrame:
    """
    Load log data from supported file formats into a DataFrame
    Supported formats: CSV, JSON, TXT, LOG
    """
    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".csv":
        return _load_csv(file_path)

    if extension == ".json":
        return _load_json(file_path)

    if extension in [".log", ".txt"]:
        return _load_text(file_path)

    raise ValueError(f"Unsupported file format: {extension}")


def _load_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def _load_json(path: str) -> pd.DataFrame:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return pd.DataFrame(data)


def _load_text(path: str) -> pd.DataFrame:
    with open(path, encoding="utf-8") as file:
        lines = file.readlines()
    return pd.DataFrame({"log_line": lines})
