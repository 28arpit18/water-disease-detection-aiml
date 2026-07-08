# Python Basics used in this project — docs/PYTHON_BASICS.md

This file explains Python concepts used in main.py so non-experts can follow the code.

- dataclasses: Lightweight way to define classes for holding data. WaterSample is a dataclass.
- typing: Type hints like List[str], Optional[float] help readability but are not enforced at runtime.
- argparse: Standard library for building command-line interfaces with subcommands.
- csv: Reading and writing CSV files using DictReader and DictWriter.
- Exception handling: try/except blocks guard parsing and file operations to keep the program robust.

If you're new to Python, copy main.py and run small parts (like calling generate_random_sample()) from an interactive REPL to experiment.
