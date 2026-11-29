# TDS ROE workspace

This folder is for solving IITM TDS ROE (Remote Online Exam) questions.

- Pick the matching skill in `.claude/skills/` for each question:
  - roe-spec-solver: exact specs + data artifact → JSON certificate (cache, Unicode ledger, raster/routing, hashes)
  - roe-osint-geolocation: Street View "where is this?"
  - roe-graded-writing: prompts, memos, dataset insights, unusual essays (relatively graded)
  - roe-audio-hosting: audio URL questions (CORS hosting + talking points)
  - roe-formula-puzzle: hidden operator / AI tutor puzzle
- One folder per question: `q01-<slug>/` with `spec.md`, `data/`, `solve.py`, `answer.json`.
- Always paste the full question text into `spec.md` before solving. The spec overrides general knowledge.
- Print the final answer in a single code block, ready to paste into the exam, then list the assumptions to verify.
- Remind me to press Check and Save often. Only the last save counts.

## Exam workflow
When I give an exam link:
1. Open it in Chrome (I'm logged in). List every question with its marks.
2. Create one folder per question: <exam-name>/qNN-<slug>/
3. Save the full question text to spec.md and any downloads to data/.
4. Solve questions one by one, highest marks first, using the matching roe-* skill.
5. Save the final answer as answer.json (JSON answers) or answer.txt / answer.md (text answers).
6. After each question, tell me: folder, answer file, confidence, and what to double-check.
7. Keep a summary table in <exam-name>/STATUS.md: question, marks, status, answer file.
8. Never type into or submit the exam page. I paste answers and press Check/Save myself.
