---
name: roe-data-analysis
description: Short data questions in TDS ROE with one exact answer (a number, list or sequence) computed from a downloaded file or an on-page table — CSV/ZIP filter-and-sum ("Extract and Analyze CSV Sales Data"), DuckDB/SQL metric queries ("Service Uptime Window Analysis"), JSON three-way config merge conflicts, graph problems (minimum spanning tree cost, shortest path between cities with Haversine distance), and flat-Earth point-in-region ("Region Containing Point", franchisee regions). Use when a question gives data and asks for a total, count, SQL query, cost, path or region numbers.
---

# Short exact data questions

One answer, all-or-nothing. Values are **per-student**, so always use YOUR download or page table, never one from a past exam.

## Workflow
1. Save the question text to `qNN-<slug>/spec.md` and the files to `data/` (unzip into a fresh dir). If the data is an on-page table, copy it from the page (expand collapsed sections first, see `roe-page-hacking`) into `data/*.csv`.
2. Profile before computing: row count vs the question's stated count ("~133 rows", "19 nodes / 23 edges", "54 settings"), column names, value formats (dates, case, whitespace, currency).
3. Compute with one script. Print the intermediate rows (filtered rows, MST edges, path legs) so the user can spot-check.
4. Output exactly the requested form: integer only, `[a, b, c]`, `A,B,C`, etc.

## A. CSV / ZIP filter → sum
- ⚠ **Read the date format from the data**, not from the hint code. Hints like `df['date'].str.split('-').str[1] == 'Mar'` assume `dd-Mon-yyyy`. If dates are `2025-03-14`, month is `03`. Check a few raw rows.
- ⚠ Normalise the filter columns: `strip()`, case (`delhi` / `Delhi ` / `DELHI`), and city aliases (Bangalore/Bengaluru, Bombay/Mumbai) if they appear in the data. Count matches with and without normalisation. If the counts differ, report both and say which you used.
- ⚠ Numbers stored with `₹`, commas, or as strings → clean them. Quantity × price per row, THEN sum, THEN round (Python `round` is banker's rounding, so for .5 cases use `Decimal(...).quantize(0, ROUND_HALF_UP)` and mention it).
- ⚠ Duplicate header rows or blank lines inside the CSV: drop them.

## B. DuckDB SQL metric query
- Graded by running your query. "Check the console" shows the result. Return **exactly one row** with **exactly the named columns** (`uptime_percentage, avg_response_time, total_incidents, total_downtime_minutes`).
- Month window: `ts >= TIMESTAMP '2024-10-01' AND ts < TIMESTAMP '2024-11-01'` (half-open; never `BETWEEN … '2024-10-31'`, which drops the last day).
- Percentages: `ROUND(100.0 * SUM(CASE WHEN is_available THEN 1 ELSE 0 END) / COUNT(*), 2)`. ⚠ Integer division, so use `100.0`.
- Conditional average: `ROUND(AVG(response_time_ms) FILTER (WHERE is_available), 2)`.
- Overlapping incidents: `incident_start < month_end AND incident_end > month_start`. Clipped minutes: `SUM(date_diff('second', GREATEST(incident_start, month_start), LEAST(incident_end, month_end)) / 60.0)`. ⚠ NULL `incident_end` (still open) → treat as `month_end` only if the spec says so.
- ⚠ Filter both tables by service AND datacenter (exact case: `'US-WEST-2'`). Build the two aggregates as CTEs and `CROSS JOIN` them into one row.
- Test locally with `duckdb` on a small synthetic table if no data is provided.

## C. Three-way merge conflicts (base / branch_a / branch_b JSON)
- Conflict = `a != base AND b != base AND a != b`, comparing **only the `value` field**. Ignore `enabled` and `priority`.
- ⚠ Keys added or deleted in a branch: decide explicitly (a missing key counts as "changed" with value None). Report the count with and without such keys if any exist.
- ⚠ Compare with deep equality on parsed JSON (`1` vs `1.0` vs `"1"` are different JSON values. Say if this decides a case).

## D. Graphs
- **MST cost**: networkx `minimum_spanning_tree(G, algorithm='kruskal')`, sum the weights. ⚠ Duplicate edges between the same pair: `from_pandas_edgelist` on a plain `Graph` keeps the LAST one, so dedupe by keeping the MIN weight first. ⚠ Check that the graph is connected (nodes == stated count). Report the integer.
- **Shortest path with Haversine** (World Courier): edge weight = haversine(city coords) with R = 6371 km (the choice of R doesn't change the path). Dijkstra from source to target. Answer = city names joined by commas, including both endpoints.
  - ⚠ Are flights bidirectional? "can fly directly between" → treat as **undirected** unless the spec says otherwise. Compute both. If the paths differ, report both and flag it.
  - ⚠ Duplicate rows in the connection list are harmless. City names must match the coordinate table exactly (spelling, `Ho Chi Minh City`, `Nur-Sultan`).
  - ⚠ **Use coordinates exactly as printed**, even when southern latitudes are positive (Sydney 33.87, Buenos Aires 34.60, Cape Town 33.92, Lima 12.05). The grader computed with those numbers.

## E. Point-in-region ("Region Containing Point", franchisees)
- "Assume the Earth is flat" → 2-D geometry with **x = longitude, y = latitude**. No haversine, no ±180 wrap.
- ⚠ Same as above: southern latitudes are printed positive; use them as printed.
- ⚠ City list order may not form a simple polygon. Compute (a) the polygon in the listed order and (b) the **convex hull**. If they disagree for a point, report both (the convex hull is usually what's intended).
- ⚠ Regions overlap. List every containing region per point and pick using the question's rule (if none is given, report all and ask). If a point is in none, re-check the boundary (on-edge = inside) and the lat/lng order.
- Code: shapely `MultiPoint(pts).convex_hull.covers(Point(lng, lat))`, or stdlib ray-casting + monotone-chain hull.
- Output `20,9,12,12,3` in query-point order.

## Output
The answer in one code block, then 2–3 lines of evidence (matching row count, MST edge count = n−1, path with leg distances, regions found per point) and any assumption that could flip the answer.
