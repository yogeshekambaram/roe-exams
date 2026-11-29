"""TDS-RFC9111-SUBSET-1 shared-cache simulator.  Usage: python -I solve.py data/timeline.json"""
import json, re, sys

def fnv1a32(s):
    h = 2166136261
    for b in s.encode("utf-8"):
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return f"fnv1a32:{h:08x}"

def pick(d, *names, default=None):
    low = {k.lower().replace("-", "_"): v for k, v in d.items()}
    for n in names:
        if n in low:
            return low[n]
    return default

def norm_headers(h):
    """dict / list of pairs / 'a: b; c: d' string -> {lowername: value}"""
    if h is None or h == "—" or h == "":
        return {}
    if isinstance(h, dict):
        return {k.lower(): str(v) for k, v in h.items()}
    if isinstance(h, list):
        out = {}
        for item in h:
            if isinstance(item, dict):
                out[str(pick(item, "name", "header")).lower()] = str(pick(item, "value"))
            else:
                out[str(item[0]).lower()] = str(item[1])
        return out
    out = {}
    for part in str(h).split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out

def parse_cc(cc):
    """Cache-Control (string or dict or list) -> {directive: value-or-True}"""
    if cc is None:
        return {}
    if isinstance(cc, dict):
        return {k.lower(): v for k, v in cc.items()}
    if isinstance(cc, list):
        cc = ",".join(cc)
    out = {}
    for part in str(cc).split(","):
        part = part.strip()
        if not part:
            continue
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip().lower()] = v.strip().strip('"')
        else:
            out[part.lower()] = True
    return out

def parse_vary(v):
    if v is None or v == "":
        return []
    if isinstance(v, list):
        return [x.strip().lower() for x in v]
    return [x.strip().lower() for x in str(v).split(",") if x.strip()]

def lifetime(cc):
    if "s-maxage" in cc and cc["s-maxage"] is not True:
        return int(cc["s-maxage"])
    if "max-age" in cc and cc["max-age"] is not True:
        return int(cc["max-age"])
    return None

def load(path):
    raw = json.load(open(path, encoding="utf-8"))
    reqs = sched = probes = None
    for k, v in raw.items():
        kl = k.lower()
        if isinstance(v, list) and v and isinstance(v[0], dict):
            keys = {x.lower() for x in v[0]}
            if "effective_at" in keys or "etag" in keys:
                sched = v
            elif "method" in keys or "uri" in keys:
                reqs = v
        if "probe" in kl and isinstance(v, list) and (not v or isinstance(v[0], str)):
            probes = v
    for key in ("origin", "origin_version_schedule"):  # {uri: [rows]} layout
        if isinstance(raw.get(key), dict):
            sched = [dict(r, uri=u) for u, rows in raw[key].items() for r in rows]
    if reqs is None or sched is None:
        print("Could not find requests/schedule. Top-level structure:")
        print(json.dumps({k: (v[:2] if isinstance(v, list) else v) for k, v in raw.items()}, indent=1)[:4000])
        sys.exit(1)
    return raw, reqs, sched, probes

def main(path):
    raw, reqs, sched, probes = load(path)
    rows = []
    for r in sched:
        hdrs = norm_headers(pick(r, "headers", "response_headers", default={}))
        cc = pick(r, "cache_control", default=hdrs.get("cache-control"))
        vary = pick(r, "vary", default=hdrs.get("vary"))
        rows.append(dict(uri=pick(r, "uri", "path"), eff=int(pick(r, "effective_at")),
                         version=pick(r, "body_version", "version", "body"),
                         etag=pick(r, "etag", default=hdrs.get("etag")),
                         cc=parse_cc(cc), vary=parse_vary(vary)))

    def current(uri, t):
        c = [x for x in rows if x["uri"] == uri and x["eff"] <= t]
        if not c:
            raise SystemExit(f"no origin row for {uri} at {t}")
        return max(c, key=lambda x: x["eff"])

    cache = []  # entries: uri, vary (names), vary_values, body_version, etag, stored_at, life
    def match(uri, h):
        m = [e for e in cache if e["uri"] == uri and all(h.get(n, "") == v for n, v in e["vary_values"])]
        assert len(m) <= 1, m
        return m[0] if m else None

    origin = 0
    deliveries = {}
    probe_flags = set()
    print(f"{'ID':4} {'t':>10} {'meth':6} {'uri':34} decision")
    for q in reqs:
        rid = pick(q, "id", "request_id")
        t = int(pick(q, "t", "time", "at"))
        meth = pick(q, "method").upper()
        uri = pick(q, "uri", "path")
        h = norm_headers(pick(q, "headers", "request_headers", default={}))
        if pick(q, "probe", "is_probe", default=False):
            probe_flags.add(rid)
        if meth != "GET":
            origin += 1
            before = len(cache)
            cache[:] = [e for e in cache if e["uri"] != uri]
            print(f"{rid:4} {t:>10} {meth:6} {uri:34} 204, invalidated {before-len(cache)}")
            continue
        req_nc = "no-cache" in parse_cc(h.get("cache-control"))
        e = match(uri, h)
        if e and t - e["stored_at"] < e["life"] and not req_nc:
            src, ver, why = "cache", e["body_version"], f"fresh age={t-e['stored_at']}<{e['life']}"
        else:
            origin += 1
            cur = current(uri, t)
            if e and e["etag"] is not None and e["etag"] == cur["etag"]:
                e["stored_at"] = t
                e["etag"] = cur["etag"]
                e["life"] = lifetime(cur["cc"])
                src, ver, why = "origin-304", e["body_version"], f"etag {cur['etag']} equal"
            else:
                if e:
                    cache.remove(e)
                src, ver = "origin-200", cur["version"]
                life = lifetime(cur["cc"])
                stored = not ("no-store" in cur["cc"] or "private" in cur["cc"]) and life is not None
                if stored:
                    vv = [[n, h.get(n, "")] for n in cur["vary"]]
                    cache[:] = [x for x in cache if not (x["uri"] == uri and x["vary_values"] == vv)]
                    cache.append(dict(uri=uri, vary_values=vv, body_version=cur["version"],
                                      etag=cur["etag"], stored_at=t, life=life))
                why = ("miss" if not e else "stale/no-cache, etag differs") + (" -> stored" if stored else " -> not stored") + f" cc={cur['cc']}"
        deliveries[rid] = (ver, src)
        print(f"{rid:4} {t:>10} {meth:6} {uri:34} {src:10} {ver}  [{why}]")

    TABLE_PROBES = "R02 R05 R06 R08 R09 R10 R13 R14 R15 R16 R17 R20 R22 R24 R25 R28 R30 R31 R35".split()
    probe_ids = probes or [q for q in (pick(r, "id", "request_id") for r in reqs) if q in probe_flags] or TABLE_PROBES
    if probe_ids != TABLE_PROBES:
        print("WARNING: probe list from JSON differs from table:", probe_ids)
    out_entries = []
    for e in cache:
        out_entries.append({"uri": e["uri"], "vary_values": e["vary_values"], "body_version": e["body_version"],
                            "etag": e["etag"], "stored_at": e["stored_at"], "freshness_lifetime": e["life"]})
    out_entries.sort(key=lambda o: o["uri"] + " " + " ".join(n + ":" + v for n, v in o["vary_values"]))
    final = json.dumps(out_entries, separators=(",", ":"), ensure_ascii=False)
    print("\nFINAL CACHE:", final)
    ans = {"probe_deliveries": [{"request_id": p, "body_version": deliveries[p][0], "source": deliveries[p][1]} for p in probe_ids],
           "origin_request_count": origin, "final_cache_digest": fnv1a32(final)}
    assert len(probe_ids) == 19, f"expected 19 probes, got {len(probe_ids)}"
    s = json.dumps(ans, separators=(",", ":"))
    json.dump(ans, open("answer.json", "w"), indent=2)
    print("\nANSWER:\n" + s)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/timeline.json")
