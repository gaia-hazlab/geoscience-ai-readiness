#!/usr/bin/env python3
"""Distill Claude Code session transcripts into a record for studying how this project was done (metascience).

Usage: python analysis/scripts/distill_session.py SESSION.jsonl [SESSION2.jsonl ...] --public DIR --private DIR
Public outputs (safe to commit; counts and identifiers only, no message text):
  DIR/activity_by_day.csv     per session and UTC day: main-loop turns, tokens, cost at API rates, tool calls by tool
  DIR/workflows.csv           every Workflow launch: time, script or name, run id, agent count and cost from the
                              run's transcript folder
  DIR/skills.csv              every Skill invocation: time, skill name
Private outputs (review before publishing; they hold the person's own words, which may mention unpublished work):
  DIR/messages.md             every message the person typed, verbatim, with its UTC time
Sessions are .jsonl files under ~/.claude/projects/<project>/. Cost uses Anthropic API list prices per million tokens
(claude-api skill table, cached 2026-11-03), with cache writes at the 1-hour rate (2 x input).
"""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

PRICE = {"claude-opus-5-5": (4, 20, 8, 0.20), "claude-haiku-5-5": (0.10, 0.50, 0.20, 0.01),
         "claude-fable-5-1": (10, 50, 20, 1.0), "claude-fable-5-2": (8, 40, 16, 0.20)}
SKIP = ("<", "Base directory for this skill", "[Workflow harness", "This session is being continued", "Caveat:")


def cost(model, u):
    p = PRICE.get(model, PRICE["claude-opus-5-5"])
    return (u.get("input_tokens", 0) * p[0] + u.get("output_tokens", 0) * p[1]
            + u.get("cache_creation_input_tokens", 0) * p[2] + u.get("cache_read_input_tokens", 0) * p[3]) / 1e6


def run_cost(folder):
    n, c, seen = 0, 0.0, set()
    for f in folder.glob("agent-*.jsonl"):
        n += 1
        for line in open(f, errors="ignore"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            m = d.get("message") if isinstance(d.get("message"), dict) else {}
            if d.get("type") == "assistant" and m.get("usage") and (f, m.get("id")) not in seen:
                seen.add((f, m.get("id")))
                c += cost(m.get("model", ""), m["usage"])
    return n, round(c, 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sessions", nargs="+")
    ap.add_argument("--public", required=True)
    ap.add_argument("--private", required=True)
    a = ap.parse_args()
    pub, priv = Path(a.public), Path(a.private)
    pub.mkdir(parents=True, exist_ok=True)
    priv.mkdir(parents=True, exist_ok=True)
    days, wfs, skills, msgs = defaultdict(lambda: Counter()), [], [], []
    for s in a.sessions:
        s = Path(s).expanduser()
        sid = s.stem[:8]
        seen, pending = set(), {}
        for line in open(s, errors="ignore"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            m = d.get("message") if isinstance(d.get("message"), dict) else {}
            ts = d.get("timestamp", "")
            day = (sid, ts[:10])
            if d.get("type") == "user":
                content = m.get("content")
                blocks = [content] if isinstance(content, str) else [c.get("text", "") for c in content or []
                                                                      if isinstance(c, dict) and c.get("type") == "text"]
                for t in blocks:
                    if t and not t.lstrip().startswith(SKIP) and "tool_use_id" not in t:
                        msgs.append((sid, ts, t.strip()))
                for c in content if isinstance(content, list) else []:
                    if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("tool_use_id") in pending:
                        text = json.dumps(c.get("content"))
                        rid = re.search(r"wf_[0-9a-f]{8}-[0-9a-f]{3}", text)
                        w = pending.pop(c["tool_use_id"])
                        w["run_id"] = rid.group(0) if rid else ""
                        w["launched"] = "yes" if rid else "no (" + text[:80].replace("\n", " ") + ")"
                        wfs.append(w)
            if d.get("type") != "assistant" or not m:
                continue
            if m.get("usage") and m.get("id") not in seen:
                seen.add(m.get("id"))
                u = m["usage"]
                days[day]["turns"] += 1
                for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"):
                    days[day][k] += u.get(k, 0)
                days[day]["cost_millicents"] += int(cost(m.get("model", ""), u) * 1e5)
            for c in m.get("content", []):
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    days[day]["tool:" + c["name"]] += 1
                    inp = c.get("input") or {}
                    if c["name"] == "Workflow":
                        pending[c["id"]] = {"session": sid, "time": ts, "script": Path(inp.get("scriptPath", "")).name or
                                            (re.search(r"name:\s*'([^']+)'", inp.get("script", "")) or [None, inp.get("name", "")])[1]}
                    if c["name"] == "Skill":
                        skills.append({"session": sid, "time": ts, "skill": inp.get("skill", "")})
        root = s.parent / s.stem / "subagents" / "workflows"
        for w in wfs:
            if w["session"] == sid and w.get("run_id") and (root / w["run_id"]).exists():
                w["agents"], w["cost_usd_api_rates"] = run_cost(root / w["run_id"])
    tools = sorted({k for c in days.values() for k in c if k.startswith("tool:")})
    rows = []
    for (sid, day), c in sorted(days.items()):
        rows.append({"session": sid, "day": day, "turns": c["turns"], "input_tokens": c["input_tokens"],
                     "output_tokens": c["output_tokens"], "cache_write_tokens": c["cache_creation_input_tokens"],
                     "cache_read_tokens": c["cache_read_input_tokens"], "cost_usd_api_rates": round(c["cost_millicents"] / 1e5, 2),
                     **{t[5:]: c[t] for t in tools}})
    with open(pub / "activity_by_day.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    with open(pub / "workflows.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["session", "time", "script", "run_id", "launched", "agents", "cost_usd_api_rates"],
                           lineterminator="\n", extrasaction="ignore"); w.writeheader(); w.writerows(wfs)
    with open(pub / "skills.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["session", "time", "skill"], lineterminator="\n"); w.writeheader(); w.writerows(skills)
    with open(priv / "messages.md", "w") as fh:
        fh.write("# Messages typed by the person, verbatim (private: review before publishing)\n\n")
        for sid, ts, t in msgs:
            fh.write(f"## {sid} {ts}\n\n{t}\n\n")
    print(f"{len(rows)} session-days, {len(wfs)} workflow launches, {len(skills)} skills, {len(msgs)} messages; "
          f"${sum(r['cost_usd_api_rates'] for r in rows):.0f} main-loop cost at API rates")


if __name__ == "__main__":
    main()
