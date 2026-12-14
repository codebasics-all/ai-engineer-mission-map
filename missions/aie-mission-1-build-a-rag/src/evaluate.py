"""Step 4: score your RAG on eval_questions.csv. Run: python src/evaluate.py
Scoring is deliberately simple: an answer is correct if it contains the expected answer
(case-insensitive). Access-denied and out-of-scope questions must get "I don't know".
"""
import pandas as pd
from config import DATA
from retrieve import answer

def is_correct(row, reply: str) -> bool:
    reply_l = reply.lower()
    if row.should_answer == "no":
        return "i don't know" in reply_l or "i do not know" in reply_l
    return str(row.expected_answer).lower().replace(",", "") in reply_l.replace(",", "")

if __name__ == "__main__":
    df = pd.read_csv(DATA / "eval_questions.csv")
    results = []
    for row in df.itertuples():
        res = answer(row.question, row.role)
        results.append(is_correct(row, res["answer"]))
    df["correct"] = results
    print(df.groupby("should_answer")["correct"].mean().rename({"yes": "answerable", "no": "must refuse"}))
    print(f"Overall: {df.correct.mean():.0%} on {len(df)} questions")
    df.to_csv("eval_results.csv", index=False)
