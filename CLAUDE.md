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
