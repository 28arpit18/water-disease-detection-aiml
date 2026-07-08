# Code Explanation — main.py

This file explains the major sections of main.py and why they exist. It is not a literal line-by-line mapping but describes each function and module-level block so you can understand and maintain the code easily.

1. Top-level imports and AIML availability check
   - Imports: argparse, csv, glob, os, random, sys, dataclasses, typing.
   - The code attempts to import the third-party 'aiml' package and sets AIML_AVAILABLE accordingly. This allows the project to work without AIML installed while enabling chat features when present.

2. WaterSample dataclass
   - Simple container for sample fields: ph, turbidity, bacteria, and optional temperature_c.
   - Using dataclass makes construction, inspection, and conversion to dict straightforward.

3. generate_random_sample(profile)
   - Creates realistic random values for 'safe', 'contaminated', or 'mixed' profiles.
   - Uses explainable ranges (pH safe 6.6-8.2, turbidity safe 0-3) and probabilistic bacteria presence.
   - Returns WaterSample instances.

4. classify_sample(sample)
   - Implements rule-based thresholds (pH 6.5-8.5, turbidity <= 5 NTU, bacteria absent).
   - Returns a tuple (label, reasons) where reasons are human-readable explanations.
   - This simple rule engine is transparent and suitable for demonstrations and as a baseline for ML models.

5. CSV helpers: save_samples_to_csv, load_samples_from_csv
   - save_samples_to_csv: writes a list of WaterSample objects into CSV with human readable bacterium column (yes/no).
   - load_samples_from_csv: reads CSV and converts rows to WaterSample, skipping malformed rows and printing a warning.

6. AIML support: load_aiml_bot
   - Loads AIML files from ./aiml_files if available and optionally caches a brain file for faster startup.
   - If AIML is not installed or .aiml files are missing, returns None and leaves chat disabled.

7. Interactive modes: chat_loop, interactive_sample_mode
   - chat_loop: simple REPL that queries the AIML kernel.
   - interactive_sample_mode: lets the user enter samples manually, type 'random' to generate, or 'save <path>' to persist samples.

8. CLI entrypoint: main()
   - Uses argparse subparsers for commands: chat, interactive, generate, sample, classify-csv.
   - Each subcommand maps to the corresponding helper functions.

Maintenance tips
- To change thresholds, edit classify_sample.
- To add new sample fields (e.g., nitrates), update WaterSample, CSV helpers, and classification logic.
- To enable AIML chat, install 'aiml' and put .aiml files in ./aiml_files; restart the bot to let it learn.

