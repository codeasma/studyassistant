"""Four prompting strategies. All use the SAME output schema so results are comparable;
only the instructions differ."""

SCHEMA = """Return ONLY a JSON array. Each element must have exactly these keys:
"question" (string), "options" (object with keys "A","B","C","D"), "answer" ("A","B","C" or "D"),
"explanation" (string), "slide" (integer slide number the question is based on),
"evidence" (a verbatim quote of at most 20 words copied from that slide)."""

def source_text(slides):
    return "\n\n".join(f"[Slide {s['slide']}]\n{s['text']}" for s in slides if s["text"])

def s1_zero_shot(src, n):
    return None, f"Generate {n} multiple-choice questions from the lecture slides below.\n{SCHEMA}\n\nLECTURE SLIDES:\n{src}"

ROLE = "You are a university instructor writing exam questions for students of a Prompt Engineering & Generative AI course."
RULES = f"""Rules:
- Use ONLY information stated in the slides. Do not add outside facts.
- Write exactly {{n}} questions: 4 recall, 4 comprehension, 2 application/scenario questions.
- Exactly one option is correct; the three distractors must be plausible misconceptions, not absurd.
- All four options must be similar in length and grammatical form.
- Spread the correct answers across A, B, C and D.
- Cover different slides; do not repeat a concept."""

def s2_role_constraints(src, n):
    return ROLE, f"{RULES.format(n=n)}\n\n{SCHEMA}\n\nLECTURE SLIDES:\n{src}"

FEWSHOT = """Here are two examples of the style and quality expected (from a different course):
[{"question":"Which statement describes a stack?","options":{"A":"It removes the oldest element first","B":"It removes the most recently added element first","C":"It keeps elements sorted automatically","D":"It stores elements in key-value pairs"},"answer":"B","explanation":"A stack is last-in, first-out.","slide":3,"evidence":"A stack removes the most recently added element first"},
{"question":"A web server must handle requests strictly in arrival order. Which structure fits best?","options":{"A":"A stack","B":"A hash map","C":"A queue","D":"A binary tree"},"answer":"C","explanation":"A queue is first-in, first-out.","slide":5,"evidence":"A queue serves elements in the order they arrived"}]"""

def s3_few_shot(src, n):
    return ROLE, f"{RULES.format(n=n)}\n\n{FEWSHOT}\n\n{SCHEMA}\n\nLECTURE SLIDES:\n{src}"

def s4_self_check(src, n):
    user = f"""{RULES.format(n=n)}

Work in two phases.
Phase 1 - inside <analysis></analysis> tags, for each question: (a) find the slide and copy the supporting sentence, (b) draft the question and options, (c) answer your own question using ONLY the quoted evidence, (d) confirm exactly one option is supported and no distractor is also arguably correct. Rewrite any question that fails.
Phase 2 - inside <json></json> tags, output the final verified questions.

{SCHEMA}

LECTURE SLIDES:
{src}"""
    return ROLE, user

STRATEGIES = {"S1": s1_zero_shot, "S2": s2_role_constraints, "S3": s3_few_shot, "S4": s4_self_check}
NAMES = {"S1": "Zero-shot", "S2": "Role + constraints", "S3": "Few-shot", "S4": "Self-check (CoT)"}
