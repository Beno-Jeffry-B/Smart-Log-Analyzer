"""
import matplotlib.pyplot as plt

def plot_events(df, anomalies=None):
    if "line" in df.columns:
        error_count = sum("error" in str(l).lower() for l in df["line"])
        normal_count = len(df) - error_count
        labels = ["Normal", "Fehler"]
        values = [normal_count, error_count]
        plt.figure(figsize=(5,3))
        plt.bar(labels, values)
        plt.title("Fehler-Ereignisse im Log")
        plt.show()

"""

"""
Analyzer module
Contains logic to identify anomalies in log data
"""
"""
Analyzer module
Contains logic to identify anomalies in log data
"""
"""
Visualizer module
Provides graphical insights from log analysis
"""

import matplotlib.pyplot as plt
import pandas as pd


def visualize_events(df: pd.DataFrame, anomalies=None):
    """
    Display a bar chart comparing normal vs error log entries
    """
    if "log_line" not in df.columns:
        return

    anomalies = anomalies or []

    error_count = len(anomalies)
    normal_count = len(df) - error_count

    labels = ["Normal Events", "Error Events"]
    values = [normal_count, error_count]

    plt.figure(figsize=(6, 3))
    plt.bar(labels, values)
    plt.title("Log Event Distribution")
    plt.xlabel("Event Type")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()
