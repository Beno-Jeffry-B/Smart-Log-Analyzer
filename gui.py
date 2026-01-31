'''
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
from parser import parse_log
from analyzer import detect_anomalies
from visualizer import plot_events

def start_gui():
    root = tk.Tk()
    root.title("Smart Log Analyzer")

    def open_file():
        file_path = filedialog.askopenfilename(
            title="Logdatei auswählen",
            filetypes=[("Alle Dateien", "*.*"), ("Logdateien", "*.log *.txt *.csv *.json")]
        )
        if not file_path:
            return
        try:
            df = parse_log(file_path)
            anomalies = detect_anomalies(df)
            show_table(df, anomalies)
            plot_events(df, anomalies)
        except Exception as e:
            messagebox.showerror("Fehler", str(e))

    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)

    label = ttk.Label(frame, text="Bitte wählen Sie eine Logdatei aus:")
    label.pack(pady=8)

    btn_open = ttk.Button(frame, text="Datei auswählen", command=open_file)
    btn_open.pack(pady=8)

    root.mainloop()

def show_table(df, anomalies):
    win = tk.Toplevel()
    win.title("Logdaten – Übersicht")
    tree = ttk.Treeview(win)
    tree.pack(fill="both", expand=True)
    tree["columns"] = list(df.columns)
    tree["show"] = "headings"
    for col in df.columns:
        tree.heading(col, text=col)
    for idx, row in df.iterrows():
        style = ""
        if idx in anomalies:
            style = "anomaly"
        tree.insert("", "end", values=list(row), tags=(style,))
    tree.tag_configure("anomaly", background="#ffcdd2")


    '''






"""
GUI module for Smart Log Analyzer
Handles user interaction and application workflow
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from parser import load_log_file
from analyzer import find_anomalies
from visualizer import visualize_events


def launch_app():
    root = tk.Tk()
    root.title("Smart Log Analyzer")
    root.geometry("420x200")

    def handle_file_selection():
        file_path = filedialog.askopenfilename(
            title="Select a log file",
            filetypes=[
                ("All Files", "*.*"),
                ("Log Files", "*.log *.txt *.csv *.json")
            ]
        )

        if not file_path:
            return

        try:
            data_frame = load_log_file(file_path)
            anomaly_rows = find_anomalies(data_frame)

            show_data_table(data_frame, anomaly_rows)
            visualize_events(data_frame, anomaly_rows)

        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    container = ttk.Frame(root, padding=20)
    container.pack(fill="both", expand=True)

    title = ttk.Label(
        container,
        text="Smart Log Analyzer",
        font=("Segoe UI", 12, "bold")
    )
    title.pack(pady=10)

    subtitle = ttk.Label(
        container,
        text="Choose a log file to analyze"
    )
    subtitle.pack(pady=5)

    open_button = ttk.Button(
        container,
        text="Open File",
        command=handle_file_selection
    )
    open_button.pack(pady=10)

    root.mainloop()


def show_data_table(df, anomalies):
    window = tk.Toplevel()
    window.title("Log Data Overview")
    window.geometry("800x400")

    table = ttk.Treeview(window, show="headings")
    table.pack(fill="both", expand=True)

    table["columns"] = list(df.columns)

    for column in df.columns:
        table.heading(column, text=column)
        table.column(column, width=150, anchor="w")

    for index, row in df.iterrows():
        tag = "anomaly" if index in anomalies else ""
        table.insert("", "end", values=list(row), tags=(tag,))

    table.tag_configure("anomaly", background="#f8d7da")
