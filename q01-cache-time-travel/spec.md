# Q01 — Shared-cache time travel (TDS-RFC9111-SUBSET-1)

Incident: users swear an API served the past. You have the origin's version schedule and the exact request trace, but the shared-cache log was lost. Reconstruct what every marked probe delivered, how many requests reached origin, and the final cache state.

This is a deterministic protocol simulation, not a browser experiment. Use only the complete TDS-RFC9111-SUBSET-1 below. Times and ages are integer seconds; the cache starts empty; requests execute serially in timeline order with zero network delay. There is no heuristic freshness, clock skew, Age, stale serving, range handling, authorization rule, or rule not written here.

Rows shaded blue and labelled PROBE belong in your ordered delivery certificate. The artifact contains no delivery log, origin count, final cache state, digest, or answer key.

Download timeline JSON -> data/timeline.json
TDS-RFC9111-SUBSET-1 · 36 requests · 19 probes

| ID | t | method | URI | request headers | probe |
|---|---|---|---|---|---|
| R01 | 1794729727 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded | |
| R02 | 1794729728 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded | PROBE |
| R03 | 1794729729 | GET | /cache-lab/delta/briefing.json | accept-language: en-IN; x-view: expanded | |
| R04 | 1794729730 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: compact | |
| R05 | 1794729731 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded; cache-control: no-cache | PROBE |
| R06 | 1794729732 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded; cache-control: no-cache | PROBE |
| R07 | 1794729733 | GET | /cache-lab/kestrel/index.json | — | |
| R08 | 1794729734 | GET | /cache-lab/kestrel/index.json | — | PROBE |
| R09 | 1794729735 | GET | /cache-lab/aurora/pulse.json | — | PROBE |
| R10 | 1794729736 | GET | /cache-lab/helix/profile.json | — | PROBE |
| R11 | 1794729737 | GET | /cache-lab/aurora/pulse.json | — | |
| R12 | 1794729738 | GET | /cache-lab/helix/profile.json | — | |
| R13 | 1794729739 | GET | /cache-lab/delta/briefing.json | accept-language: en-IN; x-view: expanded | PROBE |
| R14 | 1794729740 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: compact | PROBE |
| R15 | 1794729741 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded | PROBE |
| R16 | 1794729742 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded | PROBE |
| R17 | 1794729743 | GET | /cache-lab/kestrel/index.json | cache-control: no-cache | PROBE |
| R18 | 1794729744 | GET | /cache-lab/kestrel/index.json | — | |
| R19 | 1794729745 | POST | /cache-lab/delta/briefing.json | content-type: application/json | |
| R20 | 1794729746 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded | PROBE |
| R21 | 1794729747 | GET | /cache-lab/delta/briefing.json | accept-language: en-IN; x-view: expanded | |
| R22 | 1794729748 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: expanded | PROBE |
| R23 | 1794729749 | PUT | /cache-lab/kestrel/index.json | content-type: application/json | |
| R24 | 1794729750 | GET | /cache-lab/kestrel/index.json | — | PROBE |
| R25 | 1794729751 | GET | /cache-lab/kestrel/index.json | — | PROBE |
| R26 | 1794729752 | GET | /cache-lab/aurora/pulse.json | — | |
| R27 | 1794729753 | GET | /cache-lab/helix/profile.json | — | |
| R28 | 1794729754 | GET | /cache-lab/delta/briefing.json | accept-language: de-DE | PROBE |
| R29 | 1794729755 | GET | /cache-lab/delta/briefing.json | accept-language: de-DE | |
| R30 | 1794729756 | GET | /cache-lab/delta/briefing.json | accept-language: de-DE; cache-control: no-cache | PROBE |
| R31 | 1794729757 | GET | /cache-lab/delta/briefing.json | accept-language: en-IN; x-view: expanded | PROBE |
| R32 | 1794729758 | GET | /cache-lab/delta/briefing.json | accept-language: en-IN; x-view: expanded | |
| R33 | 1794729759 | DELETE | /cache-lab/delta/briefing.json | — | |
| R34 | 1794729760 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: compact | |
| R35 | 1794729761 | GET | /cache-lab/delta/briefing.json | accept-language: ja-JP; x-view: compact | PROBE |
| R36 | 1794729762 | GET | /cache-lab/kestrel/index.json | — | |

## The exact cache machine
Origin schedule. For a GET at time t, its current representation is the row for that URI having the greatest effective_at <= t. A change is effective before a request at the same second. A normal origin GET returns that row as 200. An ETag comparison is opaque, case-sensitive, and includes the displayed quote characters.
Variant lookup. Header names are case-insensitive; values are exact and case-sensitive. A stored entry matches only when its URI matches and, for every lower-cased name in that entry's response Vary list, the current request value equals the value recorded when stored. A missing request header has value "". Vary order is the response's left-to-right order. The supplied trace never has two matching entries.
Freshness. In this shared cache, s-maxage=N overrides max-age=M. Otherwise max-age is used. The current age is t - stored_at; an entry is fresh exactly when age < freshness_lifetime, so equality is stale. A matching fresh entry is delivered without origin unless the request contains Cache-Control: no-cache.
Forwarding and validation. A miss, a stale match, or request no-cache sends one origin request. If a matching entry has an ETag, the cache conditionally validates it. Equal current and cached ETags produce 304: deliver the cached body, set stored_at=t, and refresh that entry's ETag and freshness lifetime from the current origin row. Unequal ETags (or no matching entry) produce 200 with the current origin body.
200 storage. Before handling a forwarded 200, remove the matching old entry, if any. A shared cache never stores a response containing no-store or private. Otherwise a GET 200 with explicit s-maxage or max-age is stored, replacing an entry with the same URI and Vary values. Request no-cache does not prohibit storing the response.
Unsafe methods. Every supplied POST, PUT, or DELETE goes to origin, receives 204, has no body delivery to report, and then invalidates all cached variants whose URI is exactly its URI. It does not alter the independently listed origin version schedule.
Sources and origin count. A probe's source is exactly cache for a fresh hit, origin-304 when validation returns 304, or origin-200 when the delivered body came from a 200. Count every forwarded GET and every unsafe request once; do not count cache hits.

## Final-cache digest
Objects with keys in order: {"uri","vary_values":[["header","value"]],"body_version","etag","stored_at","freshness_lifetime"}
vary_values in response-Vary order. Sort ascending by key uri + " " + vary_values.map(n+":"+v).join(" ").
Compact JSON.stringify; FNV-1a 32-bit over UTF-8; "fnv1a32:" + 8 lowercase hex.

Output: {"probe_deliveries":[{"request_id","body_version","source"}],"origin_request_count":int,"final_cache_digest":"fnv1a32:xxxxxxxx"}
All probe IDs in listed order. Scoring: deliveries 65%, origin count 20%, digest 15%.
