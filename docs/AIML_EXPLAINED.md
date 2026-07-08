# AIML Explained — docs/AIML_EXPLAINED.md

AIML (Artificial Intelligence Markup Language) is a simple XML-based language for creating rule-based chatbots. In this project we include a minimal AIML knowledge base under aiml_files/ to provide friendly guidance and instructions.

How to extend:
1. Add new <category> elements with <pattern> and <template>.
2. Use wildcards '*' to capture free-text; AIML processors provide captured values as <star/> in templates.
3. To integrate with Python, you can extend the Kernel with custom predicates or actions; the simple approach used here is to instruct users to call main.py for running the classifier.

Limitations:
- AIML cannot run arbitrary Python functions by default; bridging requires extensions or a custom wrapper.

