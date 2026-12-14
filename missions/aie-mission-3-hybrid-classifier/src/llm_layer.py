"""Layer 3: the LLM. Smart but slow and costly. Only for the hard leftovers."""
from labels import LABELS

PROMPT = """You classify log lines and support notes into exactly one label.
Labels: {labels}
Reply with the label only.

Text: {text}
"""

def classify(line: str):
    prompt = PROMPT.format(labels=", ".join(LABELS), text=line)
    # TODO: call your LLM with temperature 0. If the reply is not one of LABELS, return ("info", 0.3).
    raise NotImplementedError
