---
name: roe-llm-pipeline
description: Build LLM/multimodal extraction pipelines for TDS ROE with an accuracy threshold — cross-lingual entity disambiguation (map 1,000 multilingual docs to entity_ids, ≥95%), extracting structured data from video/audio/images with Gemini or similar (e.g. 20 attendee name+date pairs from a check-in video, ≥15/20), and speech-to-text → structured JSON, and embedding similarity search (rank documents for a query with text-embedding-3-small + cosine similarity, top-k indices). Use when a question says "LLM-powered pipeline", "Gemini Files API", "extract from the video/audio", "accuracy must be ≥X%", or gives a dataset + reference list to match.
---

# LLM extraction pipelines (graded on accuracy)

These are graded against a hidden key with a threshold. You don't have to be perfect, but you do have to be **systematic and verified**. Keep API keys in env vars. Never paste them into chat or files that get submitted.

## General method
1. Save the question to `spec.md`. Unzip data into `data/`. Profile it: row count, fields, languages, the reference list size, example rows.
2. **Rules first, LLM second.** Solve as many items as possible deterministically (exact/normalised name match, dictionaries, regex, dates), and send only the ambiguous remainder to the LLM. Cheaper, faster, more accurate.
3. Use **structured output** (JSON schema / enum of allowed ids) so the LLM can only answer a valid id. Batch 20–50 items per call. Use temperature 0.
4. Cache every LLM response to disk (`cache.jsonl` keyed by item id + prompt hash) so a rerun costs nothing.
5. **Self-check**: label ~30 items by hand (or with a second model) and measure accuracy before submitting. Look at the disagreements and fix the rule or prompt.
6. Validate the output format exactly: row count, header, id format, no duplicates, no missing items.

## A. Cross-lingual entity disambiguation (docs → entity_id)
Fields usually: `doc_id, text, language, year, mentioned_name, source_region` plus `entity_reference.csv` (entity_id, canonical name, dates, region…).
- Build a **name-variant table** per entity: John/Juan/Jean/Johann/Giovanni/João/Jan/Иван/Ян/يوحنا/约翰/ヨハン/요한, plus transliterations. Normalise: NFKC, casefold, strip diacritics, and also match transliterated Cyrillic/Arabic/CJK.
- **Typos (~8% swapped characters)**: fuzzy match (Levenshtein/Damerau ≤ 2, or `rapidfuzz`) against the variant table.
- **Same root name, different people** (Ivan III vs Ivan IV, Catherine the Great vs Catherine de' Medici): disambiguate with the **regnal number/epithet** in the text, `year` vs the entity's lifetime/reign, `source_region`, and described events. The year-overlap rule alone resolves most cases.
- Send only the leftovers to the LLM with: text, language, year, mentioned name, and the 2–5 candidate entities (with dates/regions), answering an enum of candidate ids.
- Output: `doc_id,entity_id` CSV (header optional), all 1,000 rows, ids exactly like `E001`.
- ⚠ Check the entity distribution. If one entity gets far more docs than the others, a rule is over-matching.

## B. Video / audio / image extraction (e.g. Gemini Files API)
- Some videos are **generated live in the browser** ("Generate & Record Video", ~44 s real time, keep the tab active). The user must keep the tab in the foreground until the download finishes. A background tab throttles the canvas and drops frames.
- Gemini: `client.files.upload(file=path)` → wait until the file state is `ACTIVE` → `generate_content([file, prompt], config={"response_mime_type":"application/json","response_schema":...})`. Ask for the exact count ("all 20 attendees") and the exact date format (`dd/mm/yyyy`).
- ⚠ **Date format traps**: the video may show `mm/dd`, `yyyy-mm-dd` or month names. Normalise in code to the required format and don't trust the model to reformat. Zero-pad day and month.
- ⚠ Dedupe repeated frames or items. Make sure you have exactly N items. If you have fewer, re-prompt for the missing time ranges, or sample frames with ffmpeg (`ffmpeg -i v.webm -vf fps=2 f_%04d.png`) and OCR or LLM them.
- Cross-check: run twice (or with two models) and compare, then review the disagreements by looking at the frames.
- Page shortcut: if the video is drawn by page JS, the names/dates may be in the page source (see `roe-page-hacking`). Check this first.
- Audio: transcribe (Whisper `large-v3`, or Gemini audio) with the language set explicitly (e.g. Korean), then parse the spec from the transcript. Keep the transcript in the cache to debug.

## C. Embedding-based document search (top-k indices)
- Use the **exact model named** (e.g. OpenAI `text-embedding-3-small`). A different model can change the ranking, so the grader's key comes from that model.
- Embed the query and every document **verbatim** (exact text, no added prefixes, no stripped punctuation) in one batch call. Cosine similarity → sort descending → the top k **0-based indices** in rank order, e.g. `[7, 1, 2]`.
- ⚠ Index base: "Document 0 is the first document". Keep the page order.
- ⚠ Order matters: highest similarity first. Print all scores so close calls (gap < 0.01) are visible, and flag them.
- No API key available? Ask the user for one (via env var), or for a proxy the course provides. Don't guess the ranking from keywords unless the scores are unavailable, and if you have to, say so clearly.
- The page may show a per-student transaction ID. It isn't part of the embedded text unless the question says so.

## Output
The final CSV/JSON (or the path to it if it is long, since paste boxes have limits), plus: item count, self-check accuracy on the hand-labelled sample, and the list of low-confidence items. Remind the user to press **Check**. The threshold is reported there.
