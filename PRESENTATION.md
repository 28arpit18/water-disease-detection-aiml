# Presentation Guide — Water Disease Detection (Teacher Demo)

Goal: Demonstrate the system's ability to simulate water samples and classify them as SAFE or CONTAMINATED. Keep the demo short (5-10 minutes) and interactive.

1. Quick slide (1 minute)
   - Project name, purpose: "Detecting water contamination using simple rules and AIML-powered assistant."
   - What you'll show: random sample generation, interactive entry, CSV import, and AIML chat.

2. Demo setup (30 sec)
   - Repository contains main.py which provides CLI utilities.
   - Required: Python 3.8+; 'aiml' package is optional for chat.

3. Live demo steps (4-6 minutes)
   - Open terminal and show repository files.
   - Run: python main.py generate 5 --out data/generated_samples.csv
     - Explain what was generated (pH, turbidity, bacteria, temp).
   - Run: python main.py classify-csv data/generated_samples.csv
     - Show the classification results and highlight reasons for a contaminated sample.
   - Run interactive: python main.py interactive
     - Type 'random' a couple of times; show results.
     - Enter a manual sample: ph=4.5,turbidity=60,bacteria=yes and show it classifies CONTAMINATED with reasons.
     - Use 'save results.csv' to persist.

4. AIML demonstration (if aiml installed)
   - Run: python main.py chat
   - Ask the bot: "How do I test water for bacteria?" or "What causes high turbidity?"
   - Show example AIML responses.

5. Wrap-up (1 minute)
   - Explain that this is a demo baseline: rule-based classifier is interpretable but limited.
   - Next steps: add datasets for ML training, build a UI, connect to sensors for real data.

6. Q&A / Practical notes
   - If teacher asks about accuracy: explain rules are heuristics; training an ML model requires labeled data.
   - If asked about real tests: mention options (test kits, lab analysis) and show the README-water-samples.md guidance.

