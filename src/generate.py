"""Step 2: generate MCQs for every lecture x strategy x run.
Usage: python src/generate.py --provider anthropic --model <model-id> --runs 3
Keys via env: ANTHROPIC_API_KEY or OPENAI_API_KEY. --provider mock = pipeline dry run only (fake data!)."""
import argparse, json, os, pathlib, random, datetime
from prompts import STRATEGIES, source_text

def call_llm(provider, model, system, user, temperature):
    if provider == "anthropic":
        import anthropic
        r = anthropic.Anthropic().messages.create(model=model, max_tokens=8000, temperature=temperature,
            system=system or "You are a helpful assistant.", messages=[{"role": "user", "content": user}])
        return "".join(b.text for b in r.content if b.type == "text")
    if provider == "openai":
        from openai import OpenAI
        msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
        r = OpenAI().chat.completions.create(model=model, temperature=temperature, messages=msgs)
        return r.choices[0].message.content
    raise ValueError(provider)

def mock_llm(slides, n):
    rnd, pool = random.Random(0), [s for s in slides if len(s["text"]) > 40]
    out = []
    for i in range(n):
        s = rnd.choice(pool)
        out.append({"question": f"DRYRUN question {i+1}?", "options": {k: f"option {k}" for k in "ABCD"},
                    "answer": rnd.choice("ABCD"), "explanation": "dry run", "slide": s["slide"],
                    "evidence": " ".join(s["text"].split()[:8])})
    return json.dumps(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", default="anthropic", choices=["anthropic", "openai", "mock"])
    ap.add_argument("--model", default="")
    ap.add_argument("--lectures", nargs="+", default=["L6", "L8", "L10", "L11"])
    ap.add_argument("--strategies", nargs="+", default=list(STRATEGIES))
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--temperature", type=float, default=0.7)
    a = ap.parse_args()
    root = pathlib.Path("outputs_DRYRUN" if a.provider == "mock" else f"outputs/{a.provider}_{a.model}")
    root.mkdir(parents=True, exist_ok=True)
    for lec in a.lectures:
        slides = json.loads(pathlib.Path(f"data/slides/{lec}.json").read_text(encoding="utf-8"))
        src = source_text(slides)
        for st in a.strategies:
            for run in range(1, a.runs + 1):
                f = root / f"{lec}_{st}_run{run}.json"
                if f.exists():
                    continue  # resume support
                system, user = STRATEGIES[st](src, a.n)
                raw = mock_llm(slides, a.n) if a.provider == "mock" else call_llm(a.provider, a.model, system, user, a.temperature)
                meta = dict(lecture=lec, strategy=st, run=run, provider=a.provider, model=a.model,
                            temperature=a.temperature, n=a.n, time=datetime.datetime.now().isoformat(timespec="seconds"),
                            system=system, user_prompt_chars=len(user))
                f.write_text(json.dumps({"meta": meta, "raw": raw}, ensure_ascii=False, indent=1), encoding="utf-8")
                print("saved", f)

if __name__ == "__main__":
    main()
