"""
main.py

Main application for Water Disease Detection AIML project.

Features:
- Loads AIML knowledge base from ./aiml_files (if available) and runs an interactive chatbot loop.
- Provides a simple random sample generator for water quality parameters.
- Implements a rule-based classifier (SAFE / CONTAMINATED) with explainable reasons.
- CSV import/export helpers to work with sample datasets.
- CLI entry points for common tasks: chat, generate, classify, classify-csv, interactive.

No external packages required besides 'aiml' if you want the AIML chatbot functionality.

Usage examples:
  python main.py chat                # start AIML chatbot (if aiml files present)
  python main.py interactive         # interactive sample entry (manual / random)
  python main.py generate 10 --out samples.csv
  python main.py classify-csv example_samples.csv
  python main.py sample "ph=7.2,turbidity=2,bacteria=no"

"""

import argparse
import csv
import glob
import os
import random
import sys
from dataclasses import dataclass, asdict
from typing import List, Optional, Tuple

# Try to import AIML; if not available, we still keep core functionality
try:
    import aiml
    AIML_AVAILABLE = True
except Exception:
    AIML_AVAILABLE = False


@dataclass
class WaterSample:
    ph: float
    turbidity: float  # NTU
    bacteria: bool
    temperature_c: Optional[float] = None


# ---------------------- Sample generation & classifier ----------------------

def generate_random_sample(profile: str = "mixed") -> WaterSample:
    """Generate a realistic random water sample.

    profile: 'safe', 'contaminated', or 'mixed'.
    """
    if profile == "safe":
        ph = round(random.uniform(6.6, 8.2), 2)
        turbidity = round(random.uniform(0.0, 3.0), 2)
        bacteria = False if random.random() < 0.98 else True
    elif profile == "contaminated":
        ph = round(random.choice([
            random.uniform(3.0, 5.9),   # acidic contamination
            random.uniform(8.6, 11.0)   # alkaline contamination
        ]), 2)
        turbidity = round(random.uniform(8.0, 120.0), 2)
        bacteria = True if random.random() < 0.85 else False
    else:  # mixed/random
        if random.random() < 0.7:
            return generate_random_sample("safe")
        else:
            return generate_random_sample("contaminated")
    temp = round(random.uniform(10.0, 35.0), 2)
    return WaterSample(ph=ph, turbidity=turbidity, bacteria=bacteria, temperature_c=temp)


def classify_sample(sample: WaterSample) -> Tuple[str, List[str]]:
    """Simple rule-based classification with reasons.

    Returns (label, reasons) where label is 'SAFE' or 'CONTAMINATED'.
    """
    reasons: List[str] = []
    if not (6.5 <= sample.ph <= 8.5):
        reasons.append(f"pH out of safe range (6.5-8.5): {sample.ph}")
    if sample.turbidity > 5.0:
        reasons.append(f"Turbidity too high (>5 NTU): {sample.turbidity}")
    if sample.bacteria:
        reasons.append("Bacteria present")
    label = "SAFE" if len(reasons) == 0 else "CONTAMINATED"
    return label, reasons


# ---------------------- CSV helpers ----------------------

def save_samples_to_csv(samples: List[WaterSample], path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["ph", "turbidity", "bacteria", "temperature_c"])
        writer.writeheader()
        for s in samples:
            row = asdict(s)
            row["bacteria"] = "yes" if row["bacteria"] else "no"
            writer.writerow(row)
    print(f"Saved {len(samples)} samples to {path}")


def load_samples_from_csv(path: str) -> List[WaterSample]:
    samples: List[WaterSample] = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            try:
                ph = float(r["ph"])
                turbidity = float(r["turbidity"])
                bacteria = str(r.get("bacteria", "")).strip().lower() in ["yes", "true", "1", "y"]
                temp = None
                if r.get("temperature_c"):
                    try:
                        temp = float(r["temperature_c"])
                    except Exception:
                        temp = None
                samples.append(WaterSample(ph=ph, turbidity=turbidity, bacteria=bacteria, temperature_c=temp))
            except Exception as e:
                print(f"Skipping row (parse error): {r} -> {e}")
    return samples


# ---------------------- AIML support ----------------------

def load_aiml_bot(aiml_dir: str = "aiml_files", brain_file: str = "bot_brain.brn"):
    """Attempt to load AIML bot from aiml_files.

    If aiml is not installed or no .aiml files are found, returns None.
    """
    if not AIML_AVAILABLE:
        print("AIML package not available (install 'aiml'). Chat mode will be disabled.")
        return None
    if not os.path.isdir(aiml_dir):
        print(f"AIML directory '{aiml_dir}' does not exist. Create it and add .aiml files to enable chat.")
        return None

    kernel = aiml.Kernel()
    aiml_paths = sorted(glob.glob(os.path.join(aiml_dir, "*.aiml")))
    if not aiml_paths:
        print(f"No .aiml files found in {aiml_dir}. Chat mode will be disabled.")
        return None

    # If a brain file exists, try to load it for speed
    if os.path.exists(brain_file):
        try:
            kernel.loadBrain(brain_file)
            print(f"Loaded AIML brain from {brain_file}")
            return kernel
        except Exception:
            print("Failed to load brain file; will learn from .aiml files")

    # Learn all AIML files
    for p in aiml_paths:
        try:
            kernel.learn(p)
            print(f"Learned {p}")
        except Exception as e:
            print(f"Failed to learn {p}: {e}")

    # Save brain for next runs (best-effort)
    try:
        kernel.saveBrain(brain_file)
        print(f"Saved brain to {brain_file}")
    except Exception:
        pass

    return kernel


# ---------------------- Interactive modes ----------------------

def chat_loop(kernel) -> None:
    """AIML chat loop that also intercepts classification requests.

    If the user message contains 'ph=' or starts with 'classify', we'll try to parse a sample
    and run the classifier directly without sending to the AIML kernel.
    """
    print("Starting AIML chat. Type 'quit' to exit.")
    while True:
        try:
            user = input("You: ")
        except EOFError:
            break
        if not user:
            continue
        if user.lower() in ("quit", "exit"):
            break

        # Intercept classification requests like:
        # - classify ph=7.2,turbidity=2,bacteria=no
        # - ph=7.2,turbidity=2,bacteria=no
        text = user.strip()
        # Determine sample spec: if user starts with 'classify', strip that prefix
        spec = None
        if text.lower().startswith("classify "):
            spec = text[len("classify "):].strip()
        elif "ph=" in text.lower() or "turbidity=" in text.lower():
            spec = text

        if spec:
            # try to parse spec
            try:
                kv = dict(part.split("=", 1) for part in spec.split(",") if "=" in part)
                ph = float(kv.get("ph"))
                turbidity = float(kv.get("turbidity"))
                bacteria = kv.get("bacteria", "no").strip().lower() in ("yes", "y", "true", "1")
                temp = None
                if kv.get("temperature"):
                    temp = float(kv.get("temperature"))
                s = WaterSample(ph=ph, turbidity=turbidity, bacteria=bacteria, temperature_c=temp)
                label, reasons = classify_sample(s)
                print("Bot:", f"{label}")
                if reasons:
                    for r in reasons:
                        print(" -", r)
                else:
                    print(" - Meets simple safety thresholds.")
            except Exception:
                print("Bot: Could not parse sample. Use: ph=7.2,turbidity=2,bacteria=no")
            continue

        # Otherwise, pass to AIML kernel
        try:
            response = kernel.respond(user)
        except Exception:
            response = None
        if response:
            print("Bot:", response)
        else:
            print("Bot: (no AIML response) Try 'classify ph=7.2,turbidity=2,bacteria=no' or install AIML and add .aiml files.")


def interactive_sample_mode() -> None:
    print("Interactive water sample mode. Type 'quit' to exit.")
    prompt = "Enter sample as ph=<value>,turbidity=<value>,bacteria=yes/no or 'random' or 'save <path>': "
    saved: List[WaterSample] = []
    while True:
        raw = input(prompt).strip()
        if not raw:
            continue
        if raw.lower() in ("quit", "exit"):
            break
        if raw.lower().startswith("save "):
            path = raw.split(" ", 1)[1].strip()
            save_samples_to_csv(saved, path)
            continue
        if raw.lower() == "random":
            s = generate_random_sample("mixed")
        else:
            try:
                kv = dict(part.split("=", 1) for part in raw.split(",") if "=" in part)
                ph = float(kv.get("ph"))
                turbidity = float(kv.get("turbidity"))
                bacteria = kv.get("bacteria", "no").strip().lower() in ("yes", "y", "true", "1")
                temp = None
                if "temperature" in kv:
                    temp = float(kv.get("temperature"))
                s = WaterSample(ph=ph, turbidity=turbidity, bacteria=bacteria, temperature_c=temp)
            except Exception:
                print("Could not parse input. Example: ph=7.2,turbidity=2,bacteria=no")
                continue
        label, reasons = classify_sample(s)
        print(f"Sample -> {label}")
        if reasons:
            for r in reasons:
                print(" -", r)
        else:
            print(" - Meets simple safety thresholds.")
        saved.append(s)


# ---------------------- Command-line entry ----------------------

def main(argv=None):
    parser = argparse.ArgumentParser(description="Water Disease Detection - main application")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("chat", help="Start AIML chatbot (requires aiml and ./aiml_files/*.aiml)")
    sub.add_parser("interactive", help="Interactive sample entry and classification")

    g = sub.add_parser("generate", help="Generate N random samples")
    g.add_argument("n", type=int, help="Number of samples to generate")
    g.add_argument("--profile", choices=["safe", "contaminated", "mixed"], default="mixed")
    g.add_argument("--out", type=str, help="Write generated samples to CSV path")

    s = sub.add_parser("sample", help="One-off sample string: ph=7.2,turbidity=2,bacteria=no")
    s.add_argument("spec", type=str, help="Sample spec string")

    c = sub.add_parser("classify-csv", help="Classify samples from CSV file")
    c.add_argument("path", type=str, help="CSV path to classify")

    args = parser.parse_args(argv)

    if args.cmd == "chat":
        kernel = load_aiml_bot()
        if kernel is None:
            print("AIML chat not available. Install 'aiml' and add .aiml files in ./aiml_files to enable it.")
            return
        chat_loop(kernel)
        return

    if args.cmd == "interactive":
        interactive_sample_mode()
        return

    if args.cmd == "generate":
        samples = [generate_random_sample(args.profile) for _ in range(args.n)]
        if args.out:
            save_samples_to_csv(samples, args.out)
        else:
            for i, sitem in enumerate(samples, 1):
                label, reasons = classify_sample(sitem)
                print(f"{i}: {sitem} -> {label}")
                if reasons:
                    for r in reasons:
                        print("   -", r)
        return

    if args.cmd == "sample":
        spec = args.spec
        try:
            kv = dict(part.split("=", 1) for part in spec.split(",") if "=" in part)
            ph = float(kv.get("ph"))
            turbidity = float(kv.get("turbidity"))
            bacteria = kv.get("bacteria", "no").strip().lower() in ("yes", "y", "true", "1")
            temp = None
            if kv.get("temperature"):
                temp = float(kv.get("temperature"))
            s = WaterSample(ph=ph, turbidity=turbidity, bacteria=bacteria, temperature_c=temp)
            label, reasons = classify_sample(s)
            print(s)
            print("Result:", label)
            if reasons:
                for r in reasons:
                    print(" -", r)
        except Exception as e:
            print("Failed to parse sample string. Use: ph=7.2,turbidity=2,bacteria=no")
            print("Error:", e)
        return

    if args.cmd == "classify-csv":
        path = args.path
        if not os.path.exists(path):
            print("CSV file not found:", path)
            return
        loaded = load_samples_from_csv(path)
        for i, s in enumerate(loaded, start=1):
            label, reasons = classify_sample(s)
            print(f"{i}: {s} => {label}")
            if reasons:
                for r in reasons:
                    print("   -", r)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
