"""Step 1: split each lecture PDF into per-slide text -> data/slides/<lecture>.json"""
import json, pathlib
from pypdf import PdfReader

RAW, OUT = pathlib.Path("data/raw"), pathlib.Path("data/slides")

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for pdf in sorted(RAW.glob("*.pdf")):
        pages = PdfReader(str(pdf)).pages
        slides = [{"slide": i + 1, "text": (p.extract_text() or "").strip()} for i, p in enumerate(pages)]
        (OUT / f"{pdf.stem}.json").write_text(json.dumps(slides, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{pdf.name}: {len(slides)} slides, {sum(len(s['text']) for s in slides)} chars")

if __name__ == "__main__":
    main()
