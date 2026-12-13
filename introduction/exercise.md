# ML Intermediate Course Introduction — Exercise
## The pre-course trust audit (set in the Introduction; completable before the repo exists)

Bring a model you already trust — from your own practice, a Beginners project, or a public tutorial you completed. Write a one-page audit (about 400 words, or one structured page) answering, for that model:

1. **The split.** How was the data split? Could the same entity (person, device, account, store, time period) appear on both sides? State the evidence, not the hope.
2. **The features.** For each feature, one line: when is this value first known, relative to the moment of prediction? Flag any feature whose timing you cannot state.
3. **The test set.** How many times has the test set influenced a choice (a feature kept, a threshold moved, a model selected)? If the honest count is more than a handful, say what that does to the number.
4. **The metric.** Why this metric for this decision? Name one way it could flatter the model on this data.
5. **The baseline.** What is the simplest model or rule this model must beat, and did it, on the same split?

## Self-check rubric (no submission; the audit is the learner's baseline artefact)
- Full marks pattern: every feature has a timing line; the entity-overlap question is answered with evidence; the test-set count is a number, not an adjective; the baseline is named and compared on the same split.
- The common failure this exercise exists to expose: answering question 1 or 2 from memory of the code rather than from the data's timing — the exact habit MLI 1.01 and 1.02 retrain.
- Keep the audit. Capstone 1's leakage audit memo is this same document, grown up: the Introduction exercise is deliberately the first draft of it (Transfer dimension of the benchmark).

Plagiarism gate: exercise is original to this course.
