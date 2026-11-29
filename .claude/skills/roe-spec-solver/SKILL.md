---
name: roe-spec-solver
description: Solve TDS ROE "deterministic certificate" questions — a long exact spec plus a private data artifact, answered as strict JSON (often with an FNV-1a hash). Use for cache simulations, Unicode/ledger forensics, raster+routing tasks, log reconstruction, or any "produce a certificate" question. Short one-number data questions (CSV sums, SQL, MST, shortest path, region) → roe-data-analysis.
---

# ROE spec solver

These questions are graded by machine, exactly. The spec in the question is the ONLY source of truth. Never apply real-world knowledge (real RFC behaviour, real Unicode quirks) where the spec says otherwise.

## Workflow (always follow)

1. **Save inputs to files first.** Put the full question text in `spec.md` and every downloaded artifact in `data/`. Do not paraphrase the spec from memory.
2. **Extract a rule list.** Write `rules.md`: one numbered line per rule, quoting the exact phrase. Mark every edge-case phrase with ⚠ (see checklist below).
3. **Write one Python script** `solve.py` that reads `data/` and prints the final JSON. Pure stdlib unless the task needs images (Pillow/numpy) or graphs (networkx is fine, but hand-written Dijkstra is safer for time-dependent rules).
4. **Log every step.** For simulations, print a trace table (time, request, decision, reason) so the user can spot-check 3–5 rows by hand.
5. **Validate the output** against the required schema: exact keys, no extra keys, correct types, required ordering, size limit.
6. **Give the user the JSON** in a code block, ready to paste, plus the 3 riskiest assumptions.

## Edge-case checklist (the traps these questions set)

- Comparisons: `<` vs `<=`. "fresh exactly when age < lifetime" means equality is stale.
- Time windows: half-open `[start, end)` unless stated. "Effective before a request at the same second" means `<=`.
- Order of operations: apply steps in the documented order (e.g. replay removal → revision selection → tie-break → eligibility → dedup). Reordering changes the answer.
- Tie-breaks: implement exactly as written (lowest ID, latest revision, lexical order by code unit).
- Case: header names case-insensitive, values case-sensitive; ETags compared opaquely, quotes included.
- Missing values: e.g. a missing header equals `""`.
- Big integers: never use float. Python `int` is fine; parse JSON numbers carefully (`json.loads(..., parse_int=int)`), and treat amounts stored as strings as `int(s)`.
- Sorting: "ASCII/code-unit order" means plain Python `sorted()` on str (fine for BMP/ASCII). Sort on the exact key string the spec builds.
- Directed graphs: edges are one-way unless stated. Respect turn restrictions (track the previous edge in the state), mandatory checkpoints (state = (node, visited_checkpoint)), and optional waiting.
- Counting: count exactly what the spec says (e.g. forwarded GETs + unsafe requests, NOT cache hits).

## Standard helpers

### FNV-1a 32-bit (matches JavaScript Math.imul version)
```python
def fnv1a32(s: str) -> str:
    h = 2166136261
    for b in s.encode("utf-8"):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return f"fnv1a32:{h:08x}"
```

### JSON exactly like JavaScript JSON.stringify (compact)
```python
import json
def js_stringify(x):
    return json.dumps(x, separators=(",", ":"), ensure_ascii=False)
```
Build dicts in the key order the spec lists (Python preserves insertion order).

### Unicode canonicalisation pipeline (adapt the order to the spec)
```python
import unicodedata
def canon(s, ignorable: set[int], confusables: dict[str, str]):
    s = unicodedata.normalize("NFKC", s)
    s = s.lower()                      # locale-independent
    s = "".join(c for c in s if ord(c) not in ignorable)  # only the LISTED code points
    s = "".join(confusables.get(c, c) for c in s)         # ONE pass, no recursion
    return s
```
Check `unicodedata.unidata_version` against the version the spec pins (e.g. 15.1). If it differs, warn the user and say which characters might be affected.

### Affine pixel → world coordinates
`x = a*col + b*row + c`, `y = d*col + e*row + f` (world-file order a,d,b,e,c,f). Use pixel centres (`col+0.5`) only if the spec says so. Solve for unknown coefficients from control points with `numpy.linalg.lstsq`.

### Time-dependent earliest-arrival Dijkstra
State = `(node, prev_edge, checkpoint_done)`. When an edge is blocked at time t, compute the earliest t' >= t when it opens (if waiting is allowed) and push that instead. Return the edge sequence, not just the cost.

### HTTP shared-cache simulator skeleton
Entry key = `(uri, tuple((name.lower(), request_value) for name in vary))`. Per request: find the matching entry → fresh? (and no request no-cache) → hit. Else forward: conditional if the entry has an ETag → 304 (refresh stored_at, etag, lifetime) or 200 (remove old match, store unless no-store/private, and only if max-age/s-maxage is present; s-maxage overrides). Unsafe methods: 204, then invalidate all variants of that exact URI.

### Point-in-region, graphs, CSV/SQL one-number questions
These moved to the `roe-data-analysis` skill. Use that skill for them.

## Final answer format
```
<JSON in one code block>
Assumptions to double-check: 1) … 2) … 3) …
```
Remind the user to press **Check**, read which parts fail, and paste the feedback back so you can fix only those rules.
