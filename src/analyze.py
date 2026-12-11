"""Step 3-5: automatic checks, manual scoring sheet, summary.
  python src/analyze.py auto    --dir outputs/<run_dir>
  python src/analyze.py sheet   --dir outputs/<run_dir> [--sample 5]
  python src/analyze.py summary --dir outputs/<run_dir>"""
import argparse, json, pathlib, re, random, difflib
import pandas as pd
from utils import extract_json, norm
from prompts import NAMES

FN = re.compile(r"^(L\d+)_(S\d|PILOT)_run(\d+)\.json$")

def load_runs(d):
    for f in sorted(pathlib.Path(d).glob("*.json")):
        m = FN.match(f.name)
        if m:
            raw = json.loads(f.read_text(encoding="utf-8"))["raw"]
            yield m.group(1), m.group(2), int(m.group(3)), extract_json(raw)

def slide_texts(lec):
    p = pathlib.Path(f"data/slides/{lec}.json")
    return {s["slide"]: norm(s["text"]) for s in json.loads(p.read_text(encoding="utf-8"))} if p.exists() else {}

def valid(q):
    o = q.get("options")
    return (isinstance(q.get("question"), str) and isinstance(o, dict) and set(o) == set("ABCD")
            and q.get("answer") in list("ABCD"))

def auto(d):
    rows = []
    for lec, st, run, qs in load_runs(d):
        if qs is None:
            rows.append(dict(lecture=lec, strategy=st, run=run, parsed=0)); continue
        sl, vq = slide_texts(lec), [q for q in qs if isinstance(q, dict) and valid(q)]
        ev = [norm(q.get("evidence", "")) in sl.get(q.get("slide"), "") for q in vq if q.get("evidence")]
        longest = [max(q["options"], key=lambda k: len(str(q["options"][k]))) == q["answer"] for q in vq]
        dist = {k: sum(q["answer"] == k for q in vq) for k in "ABCD"}
        qtxt = [norm(q["question"]) for q in vq]
        dup = sum(difflib.SequenceMatcher(None, a, b).ratio() > 0.8 for i, a in enumerate(qtxt) for b in qtxt[i + 1:])
        rows.append(dict(lecture=lec, strategy=st, run=run, parsed=1, n_questions=len(qs), n_valid=len(vq),
                         schema_valid_rate=len(vq) / max(len(qs), 1),
                         evidence_verified_rate=sum(ev) / len(ev) if ev else None,
                         correct_is_longest_rate=sum(longest) / max(len(vq), 1),
                         dup_pairs=dup, **{f"ans_{k}": v for k, v in dist.items()}))
    df = pd.DataFrame(rows)
    pathlib.Path("results").mkdir(exist_ok=True)
    df.to_csv("results/auto_metrics.csv", index=False)
    cols = [c for c in df.columns if c not in ("lecture", "run", "parsed")]
    print(df.groupby("strategy")[cols[1:]].mean(numeric_only=True).round(2).to_string())
    print("\nChance level for 'correct is longest' = 0.25")

def sheet(d, sample):
    rnd, rows = random.Random(42), []
    for lec, st, run, qs in load_runs(d):
        for i, q in enumerate(qs or [], 1):
            if isinstance(q, dict) and valid(q):
                rows.append(dict(id=f"{lec}-{st}-r{run}-q{i}", lecture=lec, strategy=st, run=run, qnum=i, slide=q.get("slide"),
                    question=q["question"], **{f"opt_{k}": q["options"][k] for k in "ABCD"}, key=q["answer"],
                    explanation=q.get("explanation", ""), evidence=q.get("evidence", ""),
                    accuracy="", grounded="", distractors="", clarity="", notes=""))
    df = pd.DataFrame(rows)
    if sample:
        df = pd.concat([g.sample(min(sample, len(g)), random_state=42) for _, g in df.groupby(["lecture", "strategy", "run"])])
    pathlib.Path("scoring").mkdir(exist_ok=True)
    df.to_csv("scoring/manual_scores.csv", index=False, encoding="utf-8-sig")
    print(f"wrote scoring/manual_scores.csv with {len(df)} rows")

def summary(csv="scoring/manual_scores.csv"):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    df = pd.read_csv(csv)
    for c in ["accuracy", "grounded", "distractors", "clarity"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    g = df.groupby("strategy")[["accuracy", "grounded", "distractors", "clarity"]].mean().round(2)
    g.insert(0, "n", df.groupby("strategy").size())
    g.index = [f"{s} {NAMES.get(s, '')}" for s in g.index]
    pathlib.Path("results/summary.md").write_text(g.to_markdown(), encoding="utf-8")
    ax = g.drop(columns="n").plot(kind="bar", figsize=(8, 4)); ax.set_ylabel("mean score")
    ax.set_title("Mean score per prompting strategy"); plt.xticks(rotation=15); plt.tight_layout()
    plt.savefig("results/summary.png", dpi=200); print(g.to_string())

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["auto", "sheet", "summary"])
    ap.add_argument("--dir", default=""); ap.add_argument("--sample", type=int, default=0)
    a = ap.parse_args()
    {"auto": lambda: auto(a.dir), "sheet": lambda: sheet(a.dir, a.sample), "summary": summary}[a.cmd]()
