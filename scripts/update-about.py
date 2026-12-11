#!/usr/bin/env python3
"""Compatibility command: rebuild About using the shared standard-page layout."""
from pathlib import Path
from runpy import run_path
run_path(str(Path(__file__).with_name('generate-about.py')), run_name='__main__')
