#!/usr/bin/env python3
"""Distill the agent transcripts of one Claude Code Workflow run into provenance tables that can be committed.

Usage: python workflows/distill_agent_transcripts.py RUN_DIR OUT_PREFIX [--prompts]
  RUN_DIR     the run's transcript folder, e.g. ~/.claude/projects/<project>/<session>/subagents/workflows/wf_dbc72a83-be6
  OUT_PREFIX  path prefix for the outputs, e.g. paper/.../review/rubric_elements (writes rubric_elements_agents.csv ...),
              or a folder ending in / (writes agents.csv, tool_calls.csv, prompts.jsonl.gz there)
Writes
  OUT_PREFIX_agents.csv      one row per agent: label, phase, model, start, end, minutes, turns, tokens, cost at API rates,
                             tool-call counts
  OUT_PREFIX_tool_calls.csv  one row per tool call: agent label, time, tool, target (URL, search query, file path or the
                             first 160 characters of a shell command), whether it returned an error
  OUT_PREFIX_prompts.jsonl.gz (with --prompts) the exact task text each agent received, verbatim
The transcripts themselves stay outside the repository: they hold full page text the agents read, which may be
copyrighted. Local paths are replaced by <repo>, <scratch>, <session> (the Claude Code session folder) and <home>.
Cost uses Anthropic API list prices per million tokens (claude-api skill table, cached 2026-11-03): Opus 5.5 input 4,
output 20, cache read 0.20, cache write 8 (1-hour cache, 2 x input); Haiku 5.5 0.10, 0.50, 0.01, 0.20.
"""
import csv
import gzip
import json
import re
import sys
from pathlib import Path

PRICE = {"claude-opus-5-5": (4, 20, 8, 0.20), "claude-haiku-5-5": (0.10, 0.50, 0.20, 0.01),
         "claude-fable-5-1": (10, 50, 20, 1.0), "claude-fable-5-2": (8, 40, 16, 0.20)}
HOME = str(Path.home())


def scrub(s):
    s = re.sub(r"/Users/[^/\s\"']+/GitHub/geoscience-ai-readiness", "<repo>", str(s))
    s = re.sub(r"/private/tmp/claude-\d+/s/\d+/scratchpad", "<scratch>", s)
    s = re.sub(r"/private/tmp/claude-\d+[^\s\"']*", "<tmp>", s)
    s = re.sub(r"/Users/[^/\s\"']+/\.claude/projects/[^/\s\"']+/[^/\s\"']+", "<session>", s)
    s = s.replace(HOME, "<home>")
    return re.sub(r"/Users/[A-Za-z0-9_.-]*", "<home>", s)


def target(name, inp):
    for k in ("url", "query", "file_path", "path", "pattern", "pages"):
        if k in inp:
            return scrub(f"{k}={inp[k]}")
    if "command" in inp:
        return "command=" + scrub(inp["command"])[:160]
    return scrub(json.dumps(inp))[:160]


def main(run_dir, prefix, prompts):
    global SEP
    SEP = "" if prefix.endswith("/") else "_"
    Path(prefix if prefix.endswith("/") else Path(prefix).parent).mkdir(parents=True, exist_ok=True)
    run = Path(run_dir).expanduser()
    labels = {}
    for line in open(run / "journal.jsonl"):
        d = json.loads(line)
        if d.get("type") == "started":
            labels[d["agentId"]] = (d.get("label", ""), d.get("phase", ""))
    agents, calls, texts = [], [], []
    for f in sorted(run.glob("agent-*.jsonl")):
        aid = f.stem.replace("agent-", "")
        label, phase = labels.get(aid, ("", ""))
        rows = [json.loads(l) for l in open(f, errors="ignore") if l.strip()]
        seen, tok, model, results = set(), [0, 0, 0, 0], "", {}
        stamps = [r["timestamp"] for r in rows if r.get("timestamp")]
        task = ""
        for r in rows:
            m = r.get("message") if isinstance(r.get("message"), dict) else {}
            if r.get("type") == "user" and isinstance(m.get("content"), str) and "computed task" in m["content"][:200]:
                task = m["content"]
            for c in m.get("content", []) if isinstance(m.get("content"), list) else []:
                if isinstance(c, dict) and c.get("type") == "tool_result":
                    results[c.get("tool_use_id")] = bool(c.get("is_error"))
            if r.get("type") != "assistant":
                continue
            u = m.get("usage") or {}
            if m.get("id") not in seen and u:
                seen.add(m.get("id"))
                model = m.get("model", model)
                tok = [tok[0] + u.get("input_tokens", 0), tok[1] + u.get("output_tokens", 0),
                       tok[2] + u.get("cache_creation_input_tokens", 0), tok[3] + u.get("cache_read_input_tokens", 0)]
            for c in m.get("content", []):
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    calls.append({"agent": label, "agent_id": aid, "time": r.get("timestamp", ""), "tool": c["name"],
                                  "target": scrub(target(c["name"], c.get("input") or {})), "id": c.get("id")})
        for c in calls:
            if c["agent_id"] == aid and "error" not in c:
                c["error"] = results.get(c.pop("id"), "")
        p = PRICE.get(model, PRICE["claude-opus-5-5"])
        cost = (tok[0] * p[0] + tok[1] * p[1] + tok[2] * p[2] + tok[3] * p[3]) / 1e6
        mine = [c for c in calls if c["agent_id"] == aid]
        count = lambda *names: sum(1 for c in mine if c["tool"] in names)
        start, end = (min(stamps), max(stamps)) if stamps else ("", "")
        from datetime import datetime
        mins = ((datetime.fromisoformat(end.replace("Z", "+00:00")) - datetime.fromisoformat(start.replace("Z", "+00:00"))).total_seconds() / 60) if stamps else 0
        agents.append({"label": label, "phase": phase, "agent_id": aid, "model": model, "start": start, "end": end,
                       "minutes": round(mins, 1), "turns": len(seen), "input_tokens": tok[0], "output_tokens": tok[1],
                       "cache_write_tokens": tok[2], "cache_read_tokens": tok[3], "cost_usd_api_rates": round(cost, 3),
                       "web_fetch": count("WebFetch"), "web_search": count("WebSearch"), "read": count("Read"),
                       "bash": count("Bash"), "other_tools": len(mine) - count("WebFetch", "WebSearch", "Read", "Bash", "StructuredOutput")})
        texts.append({"label": label, "agent_id": aid, "task": scrub(task)})
    agents.sort(key=lambda a: a["start"])
    with open(f"{prefix}{SEP}agents.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(agents[0]), lineterminator="\n"); w.writeheader(); w.writerows(agents)
    with open(f"{prefix}{SEP}tool_calls.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["agent", "agent_id", "time", "tool", "target", "error"], lineterminator="\n", extrasaction="ignore")
        w.writeheader(); w.writerows(sorted(calls, key=lambda c: (c["agent"], c["time"])))
    if prompts:
        with gzip.open(f"{prefix}{SEP}prompts.jsonl.gz", "wt") as fh:
            for t in texts:
                fh.write(json.dumps(t) + "\n")
    print(f"{len(agents)} agents, {len(calls)} tool calls, ${sum(a['cost_usd_api_rates'] for a in agents):.0f} at API rates")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--prompts" in sys.argv)
