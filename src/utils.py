import json, re

def extract_json(raw: str):
    """Pull a JSON array out of a model reply (handles <json> tags and ``` fences). Returns list or None."""
    m = re.search(r"<json>(.*?)</json>", raw, re.S)
    text = m.group(1) if m else raw
    text = re.sub(r"```(?:json)?", "", text)
    start, end = text.find("["), text.rfind("]")
    if start == -1 or end == -1:
        return None
    try:
        data = json.loads(text[start:end + 1])
        return data if isinstance(data, list) else None
    except json.JSONDecodeError:
        return None

def norm(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", (s or "").lower())).strip()
