#!/usr/bin/env python3

from tkinter import filedialog
import tkinter as tk

root = tk.Tk()
root.withdraw()  # Hide main window
files = filedialog.askopenfilenames(title="Select assets for pack")
