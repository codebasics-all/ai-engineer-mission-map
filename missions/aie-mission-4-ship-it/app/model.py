"""Plug your Mission 1, 2 or 3 system in here.
The stub below lets the service run and pass tests before you plug anything in.
"""
def predict(text: str) -> dict:
    # TODO: replace with your real model, e.g.
    #   from pipeline import classify   (Mission 3)
    #   return classify(text)
    label = "payment_failure" if "pay" in text.lower() else "info"
    return {"label": label, "layer": "stub", "cost_inr": 0.0}
