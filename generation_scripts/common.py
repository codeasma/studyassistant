import json, pathlib
OUT = pathlib.Path("/home/claude/genai-study-assistant/outputs/claude-sonnet-5-5_inchat")
OUT.mkdir(parents=True, exist_ok=True)
PAT = {"S2": "BDACCADBAC", "S3": "DACBBCADCA", "S4": "CABDADBCDA"}
def place(o, k, t):
    i = "ABCD".index(k); c = o[i]; rest = [x for j, x in enumerate(o) if j != i]
    rest.insert("ABCD".index(t), c); return rest
def put(lec, st, qs, analysis=None):
    if st in PAT:  # spreading rule of S2-S4: correct answers spread over A-D
        qs = [(q, place(o, k, PAT[st][n % 10]), PAT[st][n % 10], s, ev, ex) for n, (q, o, k, s, ev, ex) in enumerate(qs)]
    arr = [{"question": q, "options": dict(zip("ABCD", o)), "answer": k, "explanation": ex, "slide": s, "evidence": ev}
           for (q, o, k, s, ev, ex) in qs]
    body = json.dumps(arr, ensure_ascii=False, indent=1)
    raw = f"<analysis>{analysis}</analysis>\n<json>{body}</json>" if analysis else body
    meta = dict(lecture=lec, strategy=st, run=1, provider="chat-session", model="claude-sonnet-5-5 (single in-session generation)")
    (OUT / f"{lec}_{st}_run1.json").write_text(json.dumps({"meta": meta, "raw": raw}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("saved", lec, st, len(arr))
