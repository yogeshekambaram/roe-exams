---
name: roe-dev-tasks
description: Hands-on developer-tool tasks in TDS ROE with an exactly checked artifact — shell file reorganisation + sha256 hash ("Reorganize Files with Shell Commands"), VS Code Rename Symbol refactors ("Refactor Python Code", camelCase→snake_case), fixing a broken/corrupted JSON file, asciinema terminal recordings (session.cast with a session marker), GitHub deliverables (GitHub Actions matrix builds with artifacts, repo URL checks), 'GitHub Copilot' generated functions graded by running them, and live API endpoints the server calls (FastAPI /stats with caching + X-Cache + CORS, POST endpoints that receive base64 audio and must return exact JSON). Use when a question asks for a hash, refactored code, fixed JSON, a .cast file, or an endpoint URL.
---

# Developer-tool tasks

These are checked exactly (hash, parse, exact JSON, live HTTP calls). Save the question to `qNN-<slug>/spec.md` and downloads to `data/`. Work on copies, never on the only download.

## A. Shell file reorganisation → hash
Typical spec: each `.txt` has `category: X` on its first matching line; move to `{category}/{path-with-dashes}-{filename}`; submit the hash of `find . -type f | LC_ALL=C sort | sha256sum`.
1. Unzip into a fresh empty dir, run from INSIDE that dir (the hash includes `./` paths).
2. Robust script (handles spaces, CRLF, unicode):
   ```bash
   find . -type f -name '*.txt' -print0 | while IFS= read -r -d '' f; do
     cat=$(grep -m1 '^category:' "$f" | cut -d' ' -f2- | tr -d '\r')
     rel=${f#./}; new=$(printf '%s' "$rel" | tr '/' '-')
     mkdir -p "$cat" && mv "$f" "$cat/$new"
   done
   find . -type d -empty -delete
   find . -type f | LC_ALL=C sort | sha256sum
   ```
- ⚠ `LC_ALL=C sort`, never a plain `sort`. ⚠ FIRST matching line only (`grep -m1`). ⚠ Strip `\r`. ⚠ Collect the file list BEFORE moving (the `-print0` stream above is fine, because moved files land in new dirs, but avoid re-processing files already moved into category dirs that also end in `.txt`: run the find on the original top-level dirs, or snapshot the list to a file first).
- ⚠ The hash covers **paths only** (the output of `find`), not contents, so the exact names matter. Run on Linux/WSL/Git Bash. Windows `find` is a different command, so check `which find`.
- ⚠ "64 hex chars for SHA256, or 32 for the hash used by this system": submit exactly what the command prints (first field).

## B. Refactor names (VS Code Rename Symbol)
- Rename only the listed symbols (e.g. `currentIndex→current_index`, `parseResponse→parse_response`). Don't touch classes (PascalCase), CONSTANTS, **strings, comments, or look-alike names** (e.g. `currentIndexMap`, `myparseResponse`, dict keys `"currentIndex"`, attribute names on other objects).
- Do it as a symbol rename, not find-replace: in Python use `rope` or a token-level rename, `tokenize`-based, renaming only `NAME` tokens that exactly equal the old name, then review the diff. Or have the user press F2 in VS Code.
- Verify: `python -m py_compile`, the diff shows only the intended renames, the old names are gone from code but still present in strings/comments if they were there originally.
- Submit the **complete** file.

## C. Fix broken JSON (~N syntax errors, keep all records)
1. Loop: `json.loads` → read `e.lineno, e.colno, e.msg` → print ±2 lines of context → fix that ONE error → repeat.
2. Usual errors: missing/extra comma, trailing comma, single quotes, unquoted keys, missing/extra brace or bracket, `]` vs `}`, stray characters, unescaped quotes inside strings, NaN/undefined.
3. ⚠ Only fix syntax, never change values. Afterwards verify the record count (e.g. 600), the key set per record, and spot-check values against the broken file.
4. Don't "auto-repair" blindly (json5/demjson) without diffing, because they can silently drop data.
5. Output: the minified or pretty JSON. Check the size limit of the paste box; if large, write `fixed.json` and tell the user to paste it from the file.

## D. asciinema recording (session.cast)
- The user must run it themselves (it is a real terminal session): `uvx asciinema rec session.cast`, type the commands **in the exact order, including the marker** (e.g. `echo 'SESSION_XXXX'`), then Ctrl+D.
- On Windows use WSL or Git Bash. asciinema needs a Unix pty. Make sure `python` resolves (in WSL `python` may be missing → `sudo apt install python-is-python3`).
- Newer asciinema writes cast **v3** (one header line plus event lines, i.e. NDJSON). The checker may expect v2 → record with `--format asciicast-v2` (asciinema ≥3) or use `pip install "asciinema<3"`. Submit the raw file content unmodified.
- Verify before submitting: `grep -c SESSION_ session.cast`, and check that each command and its output appear in order.

## E. "Paste the function" questions (GitHub Copilot data transformation)
- The grader **runs your JavaScript** on the test data, so the paste must be a complete, self-contained function declaration: `function countFrequency(arr) { … return result; }`. No `console.log`-only output, no `module.exports` required, no test code that throws.
- Return the conventional shape for the task (frequency count → a plain object `{"apple":3,"banana":2,"orange":1}`, insertion order kept). If the grader might expect a `Map` or a sorted array, Check with the object first.
- Test it locally with `node -e` on the given data before pasting. Copilot is optional for grading; the function just has to be correct.

## F. GitHub repo / Actions deliverables (submit a repo URL)
- Read the validation list literally and tick each item: e.g. **≥3 successful matrix jobs in the LATEST run**, **≥3 non-empty artifacts named with the exact prefix** (`build-<id>-<variant>`), a step whose name/run contains the identifier (`matrix-<id>`), `README.md` containing the user's email.
- Workflow skeleton: `on: [push, workflow_dispatch]`, `strategy.matrix` with ≥3 values, `actions/upload-artifact@v4` with `name: build-<id>-${{ matrix.x }}` (names must be unique per job, otherwise v4 fails on duplicates), and an artifact file with real content.
- ⚠ The identifier and prefix are per-student (`f914411` etc.). Copy them from the page.
- ⚠ The repo must be **public**, and the latest run must be green. A later failing run breaks the check. Verify with `gh run list --limit 1` and `gh api repos/OWNER/REPO/actions/artifacts`.
- ⚠ Putting the email in a public README publishes it, so confirm with the user before pushing. Creating the repo and pushing is an outward action the user must approve.

## G. Live API endpoints (server calls your URL)
- Footer rule: **"Save rechecks your answers, including live servers"**, so the endpoint must be UP when the user presses Save, not just at Check.
- Expose locally running servers with a tunnel: `cloudflared tunnel --url http://localhost:8000` or `ngrok http 8000`. Submit the public HTTPS URL **with the exact path** (`…/stats`). Free tunnels change URL on restart, so re-paste it after a restart.
- Always enable CORS for all origins (`CORSMiddleware(allow_origins=["*"], allow_methods=["*"], allow_headers=["*"], expose_headers=["X-Cache"])`). ⚠ Custom headers like `X-Cache` are invisible to a browser checker unless they are in `expose_headers`.
- **FastAPI /stats with caching** (seen in two exams; the test params differ per exam, e.g. `zone-a` vs `zone-b`, so never hard-code them): optional query params (`location`, `sensor`, `start_date`, `end_date`), filter, return `{"stats":{"count","avg","min","max"}}`. Cache key = normalised tuple of params. First call `X-Cache: MISS`, then repeated calls `X-Cache: HIT`. ⚠ Date filters: inclusive bounds? date vs datetime comparison. Parse timestamps once at startup. ⚠ Empty result → count 0 and avg/min/max null (not a 500).
- **POST endpoint receiving base64 audio** (`{"audio_id":"q0","audio_base64":"..."}`): decode → transcribe (Whisper / Gemini, see `roe-llm-pipeline`) → interpret the spoken spec (it may be in Korean or another language) → compute → return JSON with EXACTLY the required keys (`rows, columns, mean, std, variance, min, max, median, mode, range, allowed_values, value_range, correlation`). ⚠ "Strict match" means: population vs sample std (state which you use), rounding, key order inside dicts, int vs float, column order. Cache results by `audio_id` + hash so repeated checks are fast and deterministic. ⚠ Respond quickly: LLM/STT latency can hit the checker's timeout, so warm up and cache.
- Self-test with curl before submitting:
  ```bash
  curl -si "$URL?location=zone-b&sensor=temperature" | grep -iE "^(HTTP|x-cache|access-control)"
  curl -si -X POST "$URL" -H 'content-type: application/json' -d @sample.json
  ```

## Output
The exact thing to paste (hash / code / JSON / URL) in one code block, plus the verification you ran (hash command output, parse OK + record count, curl headers). Remind the user: Check, then keep servers running through **Save**.
