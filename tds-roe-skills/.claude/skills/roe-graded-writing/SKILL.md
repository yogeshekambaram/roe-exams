---
name: roe-graded-writing
description: Write TDS ROE answers graded offline against other students — AI-detection prompts, AI-opportunity memos from a data room, dataset insights (e.g. MoSPI MCP) as JSON, and "unusual" short essays. Use when a question says relative grading, distinctness, embedding distance, or offline evaluation.
---

# Relatively graded writing

These answers are scored against classmates, usually by an LLM or agent, often with **distinctness measured by embedding distance**. Generic, AI-sounding output scores near the bottom. Being specific, using real evidence, and choosing an unusual angle are what score well.

## Universal rules
1. Meet every hard constraint first: word/character limits, exact headings, exact JSON keys, number of items. Count with code (`len(text)`, `len(text.split())`) and report the counts.
2. Avoid AI tells: "delve", "tapestry", "in today's fast-paced world", "it's important to note", lists of three adjectives, symmetric hedged conclusions.
3. Ask the user for one personal or contrarian angle before drafting. Their own idea is what makes the answer distinct.
4. Every claim must be traceable to a source (filename + field/date/row, or dataset + table + filter).

## A. AI-content-detection prompt (5–500 characters)
Must define a rubric that: requires quoted evidence from the text; separates AI signals (generic hedging, uniform sentence rhythm, unsupported summary statements, made-up-looking citations) from ordinary formal style; outputs a calibrated likelihood rather than certainty; handles "few or no indicators" → "insufficient evidence". Count characters. Write it in an unusual structure so it doesn't land close to other students' prompts in embedding space.

## B. AI opportunity memo (data room → Markdown, ≤ 1,800 words)
- Load EVERY file in the data room first. Profile each dataset with pandas (row counts, date ranges, nulls, sudden changes, cohorts that disappear).
- Hunt for the **hidden signal**: gaps in dates, metrics whose definition changed, emails that contradict dashboards, missing teams, retention cohorts that look too good. Treat every metric as the output of a process that may be biased.
- Use the exact required headings and tables. In interview questions, cite `filename, field/date/passage` precisely.
- Rank use cases by value vs difficulty, and give each one a validation step.
- "Safest first action" = reversible, cheap, and it reduces uncertainty (e.g. an audit or a shadow-mode pilot), not "deploy a model".

## C. Dataset insights (e.g. MoSPI MCP, NSS rounds) → JSON array
- Connect to the MCP server and list its tools and datasets. Pull real numbers. Never invent statistics.
- Look for *surprising* findings: urban/rural or gender gaps that reverse, state outliers, ratios rather than raw totals.
- Schema: `[{"title": "≤8 words", "body": "≤100 words", "verification": "≤200 words, numbered steps naming the exact dataset, indicator, filters and expected value"}]` × exactly 3. Validate with `json.loads` and word counts.

## D. Unusual essay (e.g. 110–150 words on a shared topic)
- Brainstorm 8 unusual forms (a recipe, an obituary, a changelog, a court verdict, a letter from 2050, a job ad, error messages, a field guide). Pick the strangest one that still answers the topic clearly.
- Stay on topic, because the score subtracts distance from the topic. Count words exactly.
- Include no personal or identifying information (essays are public).

## Output
The final text in one code block, then: word/character counts, constraint checklist ✓, and one line on what makes it distinct.
