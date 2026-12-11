"""Helper for using a chat interface (no API key).
  python src/chat_helper.py export                      -> writes 16 prompt files to chat_prompts/
  python src/chat_helper.py save L6 S1 reply.txt MODEL  -> wraps a pasted reply into outputs/chat_MODEL/L6_S1_run1.json
Workflow: paste chat_prompts/L6_S1.txt into the chat, copy the reply into reply.txt, run 'save'."""
import sys, json, pathlib, datetime
from prompts import STRATEGIES, source_text

LECTURES = ["L6", "L8", "L10", "L11"]

def export(n=10):
    out = pathlib.Path("chat_prompts"); out.mkdir(exist_ok=True)
    for lec in LECTURES:
        slides = json.loads(pathlib.Path(f"data/slides/{lec}.json").read_text(encoding="utf-8"))
        src = source_text(slides)
        for st, fn in STRATEGIES.items():
            system, user = fn(src, n)
            text = (f"{system}\n\n" if system else "") + user
            (out / f"{lec}_{st}.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(LECTURES) * len(STRATEGIES)} prompts to {out}/ (use a NEW chat for each prompt)")

def save(lec, st, reply_file, model):
    raw = pathlib.Path(reply_file).read_text(encoding="utf-8")
    d = pathlib.Path(f"outputs/chat_{model}"); d.mkdir(parents=True, exist_ok=True)
    meta = dict(lecture=lec, strategy=st, run=1, provider="chat", model=model,
                time=datetime.datetime.now().isoformat(timespec="seconds"))
    (d / f"{lec}_{st}_run1.json").write_text(json.dumps({"meta": meta, "raw": raw}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("saved", d / f"{lec}_{st}_run1.json")

if __name__ == "__main__":
    if sys.argv[1] == "export": export()
    elif sys.argv[1] == "save": save(*sys.argv[2:6])
    else: sys.exit(__doc__)
