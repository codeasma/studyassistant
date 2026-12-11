# Pilot review: LLM-generated MCQs on L6 (Vector Databases / FAISS)

Source: `data/pilot/L6_PILOT_run1.json` (10 questions; key checked against the L6 slides).
Reproduce: `python src/analyze.py auto --dir data/pilot`

| Check | Result |
|---|---|
| Key correct per slides | 10 / 10 |
| Schema valid (4 options, one key) | 10 / 10 |
| Correct option is the longest option | **10 / 10** (chance level 25%) |
| Key position distribution | A=3, B=4, C=3, **D=0** |
| Surface errors | Q6 starts lowercase ("which"); Q9 ends "create i?" (typo) |
| Distractor quality | Several absurd distractors (Q1 "convert every prompt into source code", Q4 "convert the prompt to an image and classify it") |
| Cognitive level | Recall / comprehension; none requires applying a concept to a new scenario |
| Slide traceability | None of the questions cites a slide or evidence |

**Takeaway:** factual accuracy is high, but the quiz can be gamed by picking the longest option and
never uses D as key. This motivates the main experiment (S2-S4 add length-balancing, answer spreading,
evidence citation and application questions) and the extra metrics.
