'''def detect_anomalies(df):
    anomalies = []
    if "line" in df.columns:
        for idx, row in df.iterrows():
            if "error" in str(row["line"]).lower():
                anomalies.append(idx)
    return anomalies

'''


from typing import List
import pandas as pd


def find_anomalies(df: pd.DataFrame) -> List[int]:
    """
    Identify rows containing error-related keywords
    Returns a list of row indices considered anomalous
    """
    anomaly_indices = []

    if "log_line" not in df.columns:
        return anomaly_indices

    for index, row in df.iterrows():
        log_text = str(row["log_line"]).lower()
        if _contains_error(log_text):
            anomaly_indices.append(index)

    return anomaly_indices


def _contains_error(text: str) -> bool:
    error_keywords = ["error", "failed", "exception", "critical"]
    return any(keyword in text for keyword in error_keywords)
