# Scoring rubric (manual, per question)

Fill the blank columns in `scoring/manual_scores.csv` (open in Excel/Sheets). Check each item against the cited slide.

| Column | Scale | Meaning |
|---|---|---|
| accuracy | 0 / 1 | 1 = the marked key is correct according to the slides AND exactly one option is correct |
| grounded | 0 / 1 | 1 = everything the question and key rely on is stated in the slides (no outside facts) |
| distractors | 1-5 | 1 = absurd/obviously wrong; 3 = acceptable; 5 = plausible misconceptions |
| clarity | 1-5 | 1 = ambiguous/ungrammatical; 5 = clear, well-formed, appropriate difficulty |
| notes | text | Record striking failures here, you will quote 2-3 in the report |

Tips: score all items of one lecture in one sitting; score strategies blind if possible
(sort the sheet by `id` random order); write down any ambiguity rule you use and report it.

## Automatic metrics (`python src/analyze.py auto`)
- `schema_valid_rate`: share of items with valid JSON structure (4 options A-D, valid key)
- `evidence_verified_rate`: share whose quoted evidence really appears on the cited slide (hallucination proxy)
- `correct_is_longest_rate`: how often the key is the longest option (chance = 0.25; high = test-wiseness bias)
- `ans_A..ans_D`: key position distribution
- `dup_pairs`: near-duplicate question pairs
