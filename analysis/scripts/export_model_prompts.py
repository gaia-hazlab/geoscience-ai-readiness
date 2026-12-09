#!/usr/bin/env python3
"""Write the prompts this repository sends to Claude, exactly as its own code builds them, into workflows/model_prompts/.

Usage (default environment, offline, no API client needed):

  PYTHONPATH=analysis python analysis/scripts/export_model_prompts.py          write the files
  PYTHONPATH=analysis python analysis/scripts/export_model_prompts.py --check  exit 1 if a committed file differs

Every prompt file is the output of the repository's prompt builders, never retyped:
analysis/ai_readiness/semantic_screen.py (DAS abstract screen), analysis/ai_readiness/readiness_audit.py
(AI-ready audit) and analysis/metascience/tools/code_papers.py (full-text paper coder, never run in this repository).
Per-record text is rendered from placeholder records ({title}, {abstract}, ...) and, for the two abstract-level
coders, from the synthetic test fixture analysis/ai_readiness/tests/fixtures/works.jsonl (the real abstracts and
record descriptions are third-party text kept out of the repository). The README.md files in workflows/model_prompts/
are written by hand and are not touched here.

Importing code_papers.py would load the Anthropic SDK and a local credential file: both are blocked while it is
imported (stub SDK modules, METASCIENCE_KEYS pointed at a file that does not exist) and restored afterwards. No
function that contacts a network or the API is called.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import importlib
import inspect
import json
import os
import sys
import tempfile
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "workflows" / "model_prompts"
FIXTURE = ROOT / "analysis" / "ai_readiness" / "tests" / "fixtures" / "works.jsonl"
META_TOOLS = ROOT / "analysis" / "metascience" / "tools"
NOT_SET = ["temperature", "top_p", "top_k", "stop_sequences", "tools", "tool_choice", "thinking", "metadata"]

# Hashes recorded by the runs (public receipts named in each README); tests/test_model_prompts.py checks them.
RECORDED = {
    "das_semantic_screen": "fea5a7ace5f4c907777f65c098a1504b003934299ef8efb8fa13199f29ba16cf",
    "ai_ready_audit": "21894a4438ab2c8372df9b1bb44e12f146fffbe417bcc72482103b7b34174698",
}


def where(obj) -> str:
    """Repository path and line span of a function, read from the source (so the citation follows the code)."""
    lines, start = inspect.getsourcelines(obj)
    return f"{Path(inspect.getsourcefile(obj)).resolve().relative_to(ROOT).as_posix()}:{start}-{start + len(lines) - 1}"


def jdump(x) -> bytes:
    return (json.dumps(x, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


def text(s: str) -> bytes:
    return s.encode("utf-8")   # exact text, no newline added


def fixture_works() -> list:
    return [json.loads(line) for line in FIXTURE.read_text(encoding="utf-8").splitlines() if line.strip()]


def body_with_pointers(params: dict, system_files: list, user_pointer: str) -> dict:
    """The request body with the long texts replaced by the names of the files that hold them."""
    body = json.loads(json.dumps(params))
    for block, name in zip(body["system"], system_files):
        block["text"] = f"<contents of {name}>"
    fmt = (body.get("output_config") or {}).get("format")
    if fmt and "schema" in fmt:
        fmt["schema"] = "<contents of output_schema.json>"
    body["messages"] = [{"role": "user", "content": user_pointer}]
    return body


# ----------------------------------------------------------------------------- DAS abstract screen

def das_semantic_screen() -> dict:
    from ai_readiness import semantic_screen as ss
    model, effort, max_tokens = ss.DEFAULT_MODEL, ss.DEFAULT_EFFORT, ss.DEFAULT_MAX_TOKENS
    placeholder = {"title": "{title}", "abstract": "{abstract}"}
    params = ss.message_params(placeholder, model, effort, max_tokens)
    system = params["system"][0]["text"]
    assert system == ss.system_blocks()[0]["text"]
    template = params["messages"][0]["content"][0]["text"]
    requests, missing = ss.build_requests(fixture_works()[:1], model, effort, max_tokens)
    example = requests[0]["params"]
    assert {k: v for k, v in example.items() if k != "messages"} == {k: v for k, v in params.items() if k != "messages"}
    request = {
        "request_body": body_with_pointers(params, ["system_prompt.txt"],
                                           [{"type": "text", "text": "<user_prompt_template.txt with {title} and {abstract} filled>"}]),
        "api": {"full_run": "Message Batches: client.messages.batches.create, one request per work with an abstract, "
                            "custom_id = OpenAlex W-number",
                "pilot": "Messages: client.messages.create with the same request body, 5 abstracts",
                "token_count": "optional messages.count_tokens on a sample at prepare (--count-tokens); no output"},
        "not_set_in_request": NOT_SET,
        "notes": ["temperature is not set, so the API default applies",
                  "thinking is not set; output_config.effort sets the reasoning effort",
                  "server-side refusal fallback is off: every label comes from the model named in 'model'",
                  "works without an abstract are never sent; they are recorded as 'unclear'"],
        "prompt_sha256": ss.prompt_sha256(model, effort),
        "prompt_sha256_method": "sha256 of json.dumps({'system': system text, 'schema': output schema, 'model', 'effort'}, sort_keys=True)",
        "system_text_sha256": hashlib.sha256(system.encode()).hexdigest(),
        "codebook": ss.CODEBOOK_PATH.relative_to(ROOT).as_posix(),
        "codebook_version": ss.codebook_version(),
        "source": {"system_blocks": where(ss.system_blocks), "label_schema": where(ss.label_schema),
                   "user_text": where(ss.user_text), "message_params": where(ss.message_params),
                   "build_requests": where(ss.build_requests), "prompt_sha256": where(ss.prompt_sha256),
                   "pilot": where(ss.pilot), "submit": where(ss.submit)},
    }
    return {
        "system_prompt.txt": text(system),
        "user_prompt_template.txt": text(template),
        "user_prompt_example_fixture.txt": text(example["messages"][0]["content"][0]["text"]),
        "output_schema.json": jdump(params["output_config"]["format"]["schema"]),
        "request_parameters.json": jdump(request),
    }


# ----------------------------------------------------------------------------- AI-ready audit

def audit_requests(frame: list) -> list:
    """Run readiness_audit.prepare (offline) on a frame in a temporary folder and return its requests."""
    from ai_readiness import core, readiness_audit as ra
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        core.write_jsonl(tmp / "frame.jsonl", frame)
        args = argparse.Namespace(frame=str(tmp / "frame.jsonl"), out=str(tmp / "screen"), model=ra.DEFAULT_MODEL,
                                  effort=ra.DEFAULT_EFFORT)
        with open(os.devnull, "w") as devnull, contextlib.redirect_stdout(devnull):
            ra.prepare(args)
        return core.read_jsonl(tmp / "screen" / "requests.jsonl")


def ai_ready_audit() -> dict:
    from ai_readiness import core, readiness_audit as ra
    placeholders = [{"id": "{record_id}", "unit": unit, "source": "{source}", "year": "{year}", "title": "{title}",
                     "text": "{text}"} for unit in ("dataset", "publication")]
    work = fixture_works()[0]
    example_row = {"id": core.normalized_doi(work["doi"]), "unit": "publication", "source": "openalex",
                   "year": work["publication_year"], "title": work["display_name"],
                   "text": core.reconstruct_abstract(work["abstract_inverted_index"])}
    reqs = audit_requests(placeholders + [example_row])
    params = reqs[0]["params"]
    for r in reqs:
        assert {k: v for k, v in r["params"].items() if k != "messages"} == {k: v for k, v in params.items() if k != "messages"}
    system = params["system"][0]["text"]
    assert system == ra.system_blocks()[0]["text"]
    request = {
        "request_body": body_with_pointers(params, ["system_prompt.txt"],
                                           "<user_prompt_template_dataset.txt or user_prompt_template_publication.txt, filled; "
                                           "sent as a plain string, not a list of content blocks>"),
        "api": {"full_run": "Message Batches: client.messages.batches.create, one request per frame record, custom_id rec0000 ...",
                "pilot": "Messages: client.messages.create with the same request body, 5 records (3 datasets, 2 publications)"},
        "not_set_in_request": NOT_SET,
        "notes": ["temperature is not set, so the API default applies",
                  "thinking is not set; output_config.effort sets the reasoning effort",
                  "max_tokens is fixed in prepare(); it has no command-line flag",
                  "an empty record text is sent as '[none]'; the text was cut at 4,000 characters by "
                  "analysis/scripts/ai_ready_audit_frame.py"],
        "prompt_sha256": ra.prompt_sha256(ra.DEFAULT_MODEL, ra.DEFAULT_EFFORT),
        "prompt_sha256_method": "sha256 of json.dumps({'system': system text, 'model', 'effort'}, sort_keys=True); "
                                "the schema is inside the system text",
        "system_text_sha256": hashlib.sha256(system.encode()).hexdigest(),
        "codebook": ra.CODEBOOK_PATH.relative_to(ROOT).as_posix(),
        "source": {"system_blocks": where(ra.system_blocks), "label_schema": where(ra.label_schema),
                   "user_text": where(ra.user_text), "prepare": where(ra.prepare), "prompt_sha256": where(ra.prompt_sha256),
                   "pilot": where(ra.pilot), "submit": where(ra.submit)},
    }
    return {
        "system_prompt.txt": text(system),
        "user_prompt_template_dataset.txt": text(reqs[0]["params"]["messages"][0]["content"]),
        "user_prompt_template_publication.txt": text(reqs[1]["params"]["messages"][0]["content"]),
        "user_prompt_example_fixture.txt": text(reqs[2]["params"]["messages"][0]["content"]),
        "output_schema.json": jdump(params["output_config"]["format"]["schema"]),
        "request_parameters.json": jdump(request),
    }


# ----------------------------------------------------------------------------- full-text paper coder (metascience)

@contextlib.contextmanager
def code_papers_module():
    """Import analysis/metascience/tools/code_papers.py with the SDK stubbed and no credential file, then restore."""
    names = ["anthropic", "anthropic.types", "anthropic.types.message_create_params", "anthropic.types.messages",
             "anthropic.types.messages.batch_create_params"]
    saved_modules = {n: sys.modules.get(n) for n in names}
    saved_path, saved_keys = list(sys.path), os.environ.get("METASCIENCE_KEYS")
    before = set(sys.modules)
    for n in names:
        sys.modules[n] = types.ModuleType(n)
    sys.modules["anthropic.types.message_create_params"].MessageCreateParamsNonStreaming = dict
    sys.modules["anthropic.types.messages.batch_create_params"].Request = dict
    os.environ["METASCIENCE_KEYS"] = "/nonexistent/metascience-keys.env"
    sys.path.insert(0, str(META_TOOLS))
    try:
        yield importlib.import_module("code_papers")
    finally:
        sys.path[:] = saved_path
        if saved_keys is None:
            os.environ.pop("METASCIENCE_KEYS", None)
        else:
            os.environ["METASCIENCE_KEYS"] = saved_keys
        for n in set(sys.modules) - before:   # drop the snapshot's modules so they cannot shadow analysis/ai_readiness
            f = getattr(sys.modules.get(n), "__file__", None) or ""
            if f and Path(f).resolve().is_relative_to(META_TOOLS):
                sys.modules.pop(n, None)
        for n, m in saved_modules.items():
            if m is None:
                sys.modules.pop(n, None)
            else:
                sys.modules[n] = m


def metascience_paper_coding() -> dict:
    files = {}
    with code_papers_module() as cp:
        rel = lambda p: Path(p).resolve().relative_to(ROOT).as_posix()
        placeholders = dict(key="{key}", doi="{doi}", file_id=cp.RENDER_FILE_ID)
        # (folder, TASK, REVIEW_DIR set, effort, max_tokens, params kwargs, how max_tokens and effort are chosen)
        variants = [
            ("inquiry", "inquiry", False, "high", 32000, dict(xml_text="{publisher_xml_text}"),
             "max_tokens 32000 and effort 'high' are the defaults of cmd_submit and main for --task inquiry without --review-dir"),
            ("inquiry_open_review", "inquiry", True, "high", cp.REVIEW_MAX_TOKENS,
             dict(xml_text="{publisher_xml_text}", review_text="{open_review_record}", responses_text="{author_responses}"),
             "max_tokens REVIEW_MAX_TOKENS when --review-dir is given; effort 'high' by default"),
            ("inquiry_nature_review", "inquiry", True, "high", cp.REVIEW_MAX_TOKENS, None,
             "built by nature_params for a Nature-family peer review file; max_tokens REVIEW_MAX_TOKENS; effort 'high' by default"),
            ("readiness", "readiness", False, "high", 32000, {},
             "max_tokens 32000 and effort 'high' are the defaults for --task readiness"),
            ("advance", "advance", False, cp.ADVANCE_EFFORT, cp.ADVANCE_MAX_TOKENS, dict(blind="{blinded_paper_text}"),
             "max_tokens ADVANCE_MAX_TOKENS and effort ADVANCE_EFFORT; only the blinded text is sent, no PDF and no DOI"),
        ]
        saved = (cp.TASK, cp.REVIEW_DIR)
        try:
            for folder, task, review, effort, max_tokens, kwargs, why in variants:
                cp.TASK, cp.REVIEW_DIR = task, ("/nonexistent/review-dir" if review else None)
                if kwargs is None:
                    p = cp.nature_params("{key}", "{doi}", cp.RENDER_FILE_ID, effort, max_tokens, "{publisher_xml_text}",
                                         "{nature_peer_review_file_units}")
                else:
                    p = cp.params(**placeholders, effort=effort, max_tokens=max_tokens, **kwargs)
                content = p["messages"][0]["content"]
                if task == "advance":   # the opaque key is P + sha256(blinded text)[:10]; show it as a placeholder
                    key = cp.opaque_key("{blinded_paper_text}")
                    content = json.loads(json.dumps(content).replace(key, "{opaque_key}"))
                names = (["system_prompt.txt"] if len(p["system"]) == 1 else
                         [f"system_prompt_block{i + 1}.txt" for i in range(len(p["system"]))])
                out = {f"metascience_paper_coding/{folder}/{n}": text(b["text"]) for n, b in zip(names, p["system"])}
                out[f"metascience_paper_coding/{folder}/user_content_template.json"] = jdump(content)
                out[f"metascience_paper_coding/{folder}/user_prompt_template.txt"] = text(
                    [c for c in content if c["type"] == "text"][-1]["text"])
                request = {
                    "request_body": body_with_pointers(p, names, "<user_content_template.json, filled>"),
                    "api": {"batch": "Files API upload of each PDF (client.files.upload), then Message Batches "
                                     "(client.messages.batches.create) after one cache pre-warm call (prewarm)",
                            "one": "subcommand 'one': Messages stream, max_tokens 64000; inquiry without --review-dir and "
                                   "readiness go through the beta server-side-fallback-2026-07-01 with fallbacks='default', "
                                   "so another model may answer; review and advance runs use no fallback"},
                    "not_set_in_request": NOT_SET,
                    "structured_output": "none: the schema is in the system text and each answer is validated afterwards",
                    "how_max_tokens_and_effort_are_chosen": why,
                    "max_tokens_retry": 64000,
                    "system_text_sha256": [hashlib.sha256(b["text"].encode()).hexdigest() for b in p["system"]],
                    "system_sha256_method": "what code_papers.py records per batch: sha256 of each system block's text "
                                            "(model and effort not included)",
                    "never_sent_from_this_repository": True,
                    "source": {"system_blocks": where(cp.system_blocks), "params": where(cp.params),
                               "nature_params": where(cp.nature_params), "prewarm": where(cp.prewarm),
                               "cmd_submit": where(cp.cmd_submit), "MODEL": f"{rel(cp.__file__)} (module constant MODEL)"},
                }
                out[f"metascience_paper_coding/{folder}/request_parameters.json"] = jdump(request)
                files.update(out)
        finally:
            cp.TASK, cp.REVIEW_DIR = saved
    return files


def render() -> dict:
    """{path relative to workflows/model_prompts: bytes} for every generated file."""
    files = {}
    for folder, build in (("das_semantic_screen_2026-10-29", das_semantic_screen), ("ai_ready_audit_2026-12-07", ai_ready_audit)):
        files.update({f"{folder}/{name}": data for name, data in build().items()})
    files.update(metascience_paper_coding())
    return dict(sorted(files.items()))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--check", action="store_true", help="compare with the committed files; write nothing")
    args = ap.parse_args(argv)
    files = render()
    if args.check:
        bad = [p for p, data in files.items() if not (OUT / p).is_file() or (OUT / p).read_bytes() != data]
        extra = sorted(p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file() and p.name != "README.md"
                       and p.relative_to(OUT).as_posix() not in files)
        for p in bad:
            print(f"differs or missing: workflows/model_prompts/{p}")
        for p in extra:
            print(f"not generated: workflows/model_prompts/{p}")
        print(f"{len(files) - len(bad)} of {len(files)} files match; {len(extra)} unexpected")
        return 1 if bad or extra else 0
    for p, data in files.items():
        (OUT / p).parent.mkdir(parents=True, exist_ok=True)
        (OUT / p).write_bytes(data)
    print(f"Wrote {len(files)} files under workflows/model_prompts/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
