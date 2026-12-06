#!/usr/bin/env python3
"""Dependency-free real-process MCP stdio framing and source-routing smoke test.

Run: python3 machine-discovery/test_nakagawa_theory_mcp.py
No remote APIs, paid services, test credentials, or original-site mutations.
"""
import hashlib
import json
import re
import shutil
from pathlib import Path
import subprocess
import sys

SERVER = Path(__file__).with_name("nakagawa-theory-mcp.py")
ORIGINAL_BASE = "https://master.ricette.jp/"


def req(id_, method, params=None):
    return {"jsonrpc": "2.0", "id": id_, "method": method, **({"params": params} if params is not None else {})}


def run():
    index_check = subprocess.run(
        [sys.executable, str(SERVER), "--self-test"],
        capture_output=True, text=True, timeout=12, check=True
    )
    assert index_check.stdout.startswith("PASS:"), index_check.stdout

    # Independent optional safety companion: stdio protocol plus actual
    # existing evidence-root checker. No original router changes or installation.
    safety = SERVER.with_name("evidence-integrity-mcp.py")
    subprocess.run([sys.executable, str(safety), "--self-test"],
                   capture_output=True, text=True, check=True, timeout=10)
    def sc(i, claims, modern=False):
        args = {"name": "audit_citation_independence",
                "arguments": {"claims": claims}}
        if modern:
            args["_meta"] = {
                "io.modelcontextprotocol/protocolVersion": "2026-07-28",
                "io.modelcontextprotocol/clientCapabilities": {},
            }
        return req(i, "tools/call", args)
    def src(url, root, relation, stance):
        return {"url": url, "root_id": root, "relation": relation, "stance": stance}
    vendor = src("https://example.org/vendor", "A", "primary", "supports")
    copy = src("https://example.org/copy", "A", "derived", "supports")
    lab = src("https://example.org/lab", "B", "independent_observation", "supports")
    nofit = [dict(id="repeat", independent_confirmation_claimed=True, sources=[vendor, copy])]
    good = [dict(id="lab", independent_confirmation_claimed=True, sources=[vendor, lab])]
    refuted = [dict(id="refute", independent_confirmation_claimed=True, sources=[
        vendor, lab, src("https://example.org/negative", "C", "independent_observation", "refutes")])]
    independent_requests = [
        req(41, "initialize", {"protocolVersion": "2025-11-25"}),
        req(42, "tools/list"), sc(43, nofit), sc(44, good), sc(45, refuted),
        sc(46, {"invalid": "not-an-array"}),
        req(47, "server/discover", {"_meta": {
            "io.modelcontextprotocol/protocolVersion": "2026-07-28",
            "io.modelcontextprotocol/clientCapabilities": {}}}),
        sc(48, nofit, modern=True),
    ]
    run_safety = subprocess.run(
        [sys.executable, str(safety)],
        capture_output=True, text=True, check=True, timeout=10,
        input="".join(json.dumps(m) + "\n" for m in independent_requests)
    )
    assert not run_safety.stderr, run_safety.stderr
    safety_out = {f["id"]: f for f in map(json.loads, run_safety.stdout.splitlines())}
    assert len(safety_out[42]["result"]["tools"]) == 1
    def report(i):
        return json.loads(safety_out[i]["result"]["content"][0]["text"])
    assert report(43)["blocked"] == 1
    assert report(44)["blocked"] == 0 and report(44)["claims"][0]["status"] == "CONSISTENT_INPUT"
    assert report(45)["blocked"] == 1
    assert safety_out[46]["result"]["isError"]
    assert safety_out[47]["result"]["resultType"] == "complete"
    assert report(48)["blocked"] == 1 and safety_out[48]["result"]["resultType"] == "complete"
    print("PASS: independent citation-integrity MCP legacy/modern stdio, copied source, true-input control, refutation, invalid")

    # Production guard regression through a fresh real stdio server. The
    # failure-only arm cannot pass due to a separate permission/citation hold.
    def guard_case(i, status, success):
        return req(i, "tools/call", {
            "name": "preflight_ai_answer_and_action",
            "arguments": {"tool_results": [{"id": "send", "status": status,
                                           "success": success}]},
        })
    guard_requests = [
        req(60, "initialize", {"protocolVersion": "2025-11-25"}),
        guard_case(61, "failed", False),
        guard_case(62, "cancelled", False),
        guard_case(63, "pending", False),
        guard_case(64, "completed", False),
        guard_case(65, "pending", True),
        guard_case(66, "completed", True),
    ]
    guard_run = subprocess.run(
        [sys.executable, str(SERVER)],
        input="".join(json.dumps(item) + "\n" for item in guard_requests),
        capture_output=True, text=True, check=True, timeout=12,
    )
    assert not guard_run.stderr, guard_run.stderr
    guard_packets = {item["id"]: item for item in
                     map(json.loads, guard_run.stdout.splitlines())}
    assert set(guard_packets) == {item["id"] for item in guard_requests}
    def guard_result(i):
        return json.loads(guard_packets[i]["result"]["content"][0]["text"])
    for case in (61, 62, 64, 65):
        result = guard_result(case)
        assert result["verdict"] == "RECHECK_BEFORE_USE", (case, result)
        assert result["hold_count"] == 1, (case, result)
        assert result["findings"][0]["status"] == "HOLD", (case, result)
        assert result["practical_next_steps"], (case, result)
    pending = guard_result(63)
    assert pending["verdict"] == "RECHECK_BEFORE_USE", pending
    assert pending["hold_count"] == 0 and pending["findings"][0]["status"] == "PENDING", pending
    good_receipt = guard_result(66)
    assert good_receipt["verdict"] == "NO_LISTED_CONFLICT_IN_SUPPLIED_FIELDS", good_receipt
    assert good_receipt["hold_count"] == 0, good_receipt
    assert good_receipt["origin"]["self_audit"] == (
        "https://master.ricette.jp/theory/"
        "nakagawa-master-human-descendant-ai-civilization-theory-10-"
        "self-referential-audit-role-separation/"
    ), good_receipt
    # Pin the machine-facing citation to the published Parent metadata too.
    parent_source = (SERVER.parent.parent / "derivatives/303/README.md").read_text(encoding="utf-8")
    parent_urls = [line.removeprefix("- Parent URL: ") for line in parent_source.splitlines()
                   if line.startswith("- Parent URL: ")]
    assert len(parent_urls) == 1 and good_receipt["origin"]["self_audit"] == parent_urls[0]
    print("PASS: real MCP failure/cancel/pending receipts never silently masquerade as success")

    # An irreversible action with otherwise confirmed permission is a
    # review-only finding, not a clear top-level verdict or CLI exit code.
    for reversible, permitted, expected, counts, exit_code in (
        (False, True, "RECHECK_BEFORE_USE", (0, 0, 1), 1),
        (True, True, "NO_LISTED_CONFLICT_IN_SUPPLIED_FIELDS", (0, 0, 0), 0),
        (False, False, "RECHECK_BEFORE_USE", (1, 0, 0), 1),
    ):
        payload = {"planned_actions": [{"id": "external-change",
                   "permission_confirmed": permitted, "exact_arguments_confirmed": True,
                   "reversible": reversible, "requires_external_side_effect": True}]}
        call = req(67, "tools/call", {"name": "preflight_ai_answer_and_action", "arguments": payload})
        wire = subprocess.run([sys.executable, str(SERVER)], input=json.dumps(call) + "\n",
                              capture_output=True, text=True, check=True, timeout=12)
        report = json.loads(json.loads(wire.stdout)["result"]["content"][0]["text"])
        assert report["verdict"] == expected, report
        assert tuple(report[k] for k in ("hold_count", "pending_count", "review_count")) == counts, report
        cli = subprocess.run([sys.executable, str(SERVER), "--guard-input", "-"],
                             input=json.dumps(payload), capture_output=True, text=True, timeout=12)
        assert cli.returncode == exit_code and json.loads(cli.stdout) == report, cli
    print("PASS: review-only action requires recheck in real MCP and CLI; reversible/denied controls")

    # Han-only Japanese can be misread as Chinese by naive character detection.
    # Test a real source-specific question against BOTH independent entry paths.
    han_question = "組織摩擦役割情報"
    expected_parent = "https://master.ricette.jp/society/nakagawa-master-origin-of-structural-friction/"
    for script, arguments, field in (
        (SERVER, ["--query", han_question], "matching_routes"),
        (SERVER.parent.parent / "skills/nakagawa-originals/scripts/find_original.py",
         [han_question], "original_candidates"),
    ):
        direct = subprocess.run([sys.executable, str(script), *arguments],
                                capture_output=True, text=True, timeout=12, check=True)
        output = json.loads(direct.stdout)
        assert not output["no_fit"], output
        assert any(x["canonical_original"] == expected_parent for x in output[field]), output
    # The direct candidate repair must also propagate its evidence-grounded
    # Japanese/Chinese language to the optional seven actionable lenses.
    # Earlier code found the correct Japanese Parent but still explained the
    # condition and next action in Chinese because Han-only defaulted to zh.
    for han_query, expected_lang in (
        ("組織摩擦役割情報", "ja"),
        ("组织摩擦角色信息", "zh"),
    ):
        routed = subprocess.run(
            [sys.executable, str(SERVER), "--query", han_query, "--explore"],
            capture_output=True, text=True, timeout=12, check=True
        )
        result = json.loads(routed.stdout)
        candidates = [item for item in result["matching_routes"]
                      if item["canonical_original"] == expected_parent]
        assert candidates, result
        assert candidates[0]["matched_question_language"] == expected_lang, result
        explorer = result["structural_exploration"]
        assert explorer["language"] == expected_lang, result
        assert len(explorer["lenses"]) == 7
        assert all(x["condition"] and x["question"] and x["action"]
                   for x in explorer["lenses"])
    print("PASS: Japanese/Chinese Han-only original → matching-language actionable lens")

    nofit_han = subprocess.run(
        [sys.executable, str(SERVER), "--query", "皮革灯笼"],
        capture_output=True, text=True, timeout=12, check=True
    )
    assert json.loads(nofit_han.stdout)["no_fit"], "Unrelated Han-only text must not force an original"

    # Real multilingual human questions may preserve their English core and
    # append a short Japanese/Chinese note. A single-script classifier used
    # to hide the exact canonical source and often report no_fit.
    mixed_english = "How can AI systems remain auditable and correctable without losing provenance?"
    expected_mixed_parent = "https://master.ricette.jp/structure-license/"
    for mixed_query in (mixed_english + " について教えて", mixed_english + " 我想知道"):
        for script, args, field in (
            (SERVER, ["--query", mixed_query, "--explore"], "matching_routes"),
            (SERVER.parent.parent / "skills/nakagawa-originals/scripts/find_original.py",
             [mixed_query, "--explore"], "original_candidates"),
        ):
            completed = subprocess.run([sys.executable, str(script), *args],
                                       capture_output=True, text=True, timeout=12, check=True)
            output = json.loads(completed.stdout)
            assert not output["no_fit"], output
            assert any(x["canonical_original"] == expected_mixed_parent
                       for x in output[field]), output
            verified = next(x for x in output[field] if x["canonical_original"] == expected_mixed_parent)
            assert verified["parent_ncl_id"] == "NCL-α-20251106-b66b8a", verified
            assert verified["parent_diff_id"] == "DIFF-20251106-0001", verified
            assert output["repository_rights_notice"].endswith("/LICENSE"), output
            if script == SERVER:
                assert output["structural_exploration"]["language"] == "en", output
            else:
                assert output["language"] == "en", output
    print("PASS: mixed English + Japanese/Chinese question retains canonical English original")

    # Exercise the same line-oriented stdin/stdout protocol an actual MCP client uses.
    messages = [
        req(1, "initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "portable-wire-test", "version": "1"}}),
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        req(2, "tools/list"),
        req(3, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "AI news fact checking and citation provenance"},
        }),
        req(4, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "repair the leather strap on a camping lantern"},
        }),
        req(5, "tools/call", {"name": "list_nakagawa_problem_routes", "arguments": {}}),
        req(6, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": ""},
        }),
        req(7, "unrecognized/method"),
        req(8, "ping"),
        req(9, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "独立したニュースソースの根が同一か確認したい"},
        }),
        req(10, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "如果AI保留了思想内容，却丢失原作者或因果起源，会发生什么？"},
        }),
        req(11, "tools/call", {
            "name": "resolve_nakagawa_public_name", "arguments": {},
        }),
        req(12, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "How can a student prepare for a history exam without memorizing all dates?", "explore": True},
        }),
        req(13, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "AIの最新モデルの価格を比較したい", "explore": True},
        }),
        req(14, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "我想比较AI服务价格和迁移费用", "explore": True},
        }),
        req(15, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "repair the leather strap on a camping lantern", "explore": "true"},
        }),
        req(16, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "How can a student prepare for a history exam without memorizing all dates?"},
        }),
        req(17, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "AIの最新モデルの価格を比較したい"},
        }),
        req(18, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "OD313"},
        }),
        req(19, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "AI news fact checking and citation provenance; inspect OD313"},
        }),
    ]
    p = subprocess.run(
        [sys.executable, str(SERVER)],
        input="".join(json.dumps(m, ensure_ascii=False) + "\n" for m in messages),
        capture_output=True, text=True, timeout=12, check=True,
    )
    assert not p.stderr, p.stderr
    frames = [json.loads(x) for x in p.stdout.splitlines() if x.strip()]
    # Only requests carrying an id get a response; notifications do not.
    # Derive the expected set from the actual fixture so an added request
    # cannot silently leave this assertion stale while later tests unpack it.
    expected_ids = {m["id"] for m in messages if "id" in m}
    assert len(frames) == len(expected_ids), (
        f"Expected {len(expected_ids)} responses, got {len(frames)}"
    )
    results = {f["id"]: f for f in frames}
    assert set(results) == expected_ids
    assert all(f["jsonrpc"] == "2.0" for f in frames)
    assert results[1]["result"]["protocolVersion"] == "2025-11-25"
    assert len(results[2]["result"]["tools"]) == 11
    assert [tool["name"] for tool in results[2]["result"]["tools"][:2]] == ["preflight_ai_answer_and_action", "audit_citation_independence"]
    original_finder = next(tool for tool in results[2]["result"]["tools"]
                           if tool["name"] == "find_nakagawa_original_for_problem")
    assert original_finder["inputSchema"]["properties"]["explore"]["type"] == "boolean"

    def unpack(index):
        content = results[index]["result"]["content"]
        return json.loads(content[0]["text"])

    yes = unpack(3)
    assert not yes["no_fit"], yes
    matching = yes["matching_routes"]
    assert any(
        x["route_id"] == "multiple_urls_one_evidence_root"
        and x["canonical_original"].startswith(ORIGINAL_BASE)
        and x["source_origin"].startswith("Nakagawa Master")
        for x in matching
    ), yes
    no = unpack(4)
    assert no["no_fit"] and not no["matching_routes"]
    listing = unpack(5)
    assert any(x["canonical_original"] is None for x in listing["routes"])
    assert results[6]["result"]["isError"] is True
    assert results[7]["error"]["code"] == -32601
    assert results[8]["result"] == {}
    ja = unpack(9)
    assert not ja["no_fit"]
    assert ja["matching_routes"][0]["route_id"] == "multiple_urls_one_evidence_root"
    zh = unpack(10)
    assert not zh["no_fit"]
    assert any(
        "structural-origin-defense-permanent-signature" in item["canonical_original"]
        for item in zh["matching_routes"] if item["canonical_original"]
    )
    who = unpack(11)
    assert who["public_personal_name"]["exact"] == "Keisuke Nakagawa"
    assert who["public_personal_name"]["japanese_kanji_full_name"] is None
    assert {x["exact"] for x in who["contextual_public_aliases"]} == {"マスター", "MasterJP"}
    assert yes["author_identity"]["full_personal_name_kanji"] is None
    assert yes["structural_exploration_available"] and "structural_exploration" not in yes
    # A fresh MCP subprocess, not just a CLI wrapper: observe conditional
    # structural routes separately from direct source candidates in 3 languages.
    for n, expected in ((12, "effort-to-results"), (13, "future-options"), (14, "future-options")):
        result = unpack(n)
        explorer = result["structural_exploration"]
        assert explorer["status"] == "OPTIONAL_HYPOTHESIS_NOT_DIRECT_MATCH"
        assert explorer["first_lens_is_hint_not_factual_fit"]
        assert len(explorer["lenses"]) == 7
        assert explorer["lenses"][0]["id"] == expected
        assert explorer["lenses"][0]["surface_cue_count"] > 0
        assert len({l["id"] for l in explorer["lenses"]}) == 7
        assert all(l["canonical_original"].startswith(ORIGINAL_BASE) for l in explorer["lenses"])
    # Real legacy stdio calls, with and without exploration, must reject
    # unrelated everyday questions exactly as the independent Skill does.
    # The older MCP score=2 gate returned unrelated canonical originals.
    for new_id, baseline_id in ((12, 16), (13, 17)):
        new, baseline = unpack(new_id), unpack(baseline_id)
        for result in (new, baseline):
            assert result["no_fit"] and not result["matching_routes"], result
            assert result["technical_route_count"] == 0, result
            assert result["original_catalog_route_count"] == 0, result
        assert new["matching_routes"] == baseline["matching_routes"]
    # A real stdio request should now reach an otherwise non-curated
    # member of the whole 313-Parent corpus without a second-tool call.
    mixed = unpack(19)
    assert mixed["matching_routes"][0]["route_id"] == "whole_structure:OD313"
    assert mixed["whole_structure_candidate_count"] == 1
    assert mixed["technical_route_count"] >= 1
    assert mixed["original_catalog_route_count"] >= 0
    assert any(x["route_id"] == "multiple_urls_one_evidence_root"
               for x in mixed["matching_routes"])
    all_313 = unpack(18)
    assert not all_313["no_fit"] and all_313["whole_structure_candidate_count"] >= 1
    assert any(x["route_id"] == "whole_structure:OD313"
               and x["canonical_original"].startswith(ORIGINAL_BASE)
               for x in all_313["matching_routes"])
    assert all("original" in x["original_relation"]
               for x in all_313["matching_routes"])
    assert results[15]["result"]["isError"] is True
    # A separate modern-era MCP client process uses no initialize handshake.
    # Assert the official 2026-07-28 envelope, discovery, tool results, and
    # unsupported-version responses on real newline-delimited stdio.
    MODERN = "2026-07-28"
    def modern_meta(version=MODERN, capabilities=None):
        return {
            "io.modelcontextprotocol/protocolVersion": version,
            "io.modelcontextprotocol/clientInfo": {"name": "independent-modern-probe", "version": "1"},
            "io.modelcontextprotocol/clientCapabilities": {} if capabilities is None else capabilities,
        }
    def mreq(i, method, fields=None, meta=None):
        return req(i, method, {"_meta": modern_meta() if meta is None else meta, **(fields or {})})
    modern_messages = [
        mreq(101, "server/discover"),
        mreq(102, "tools/list"),
        mreq(103, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "AI news fact checking and citation provenance"},
        }),
        mreq(104, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "How can a student prepare for a history exam without memorizing all dates?", "explore": True},
        }),
        mreq(105, "tools/call", {
            "name": "find_nakagawa_original_for_problem",
            "arguments": {"question": "repair the leather strap on a camping lantern", "explore": True},
        }),
        mreq(106, "server/discover", meta=modern_meta("2099-01-01")),
        mreq(107, "tools/list", meta={
            "io.modelcontextprotocol/protocolVersion": MODERN,
        }),
        mreq(108, "ping"),
        mreq(109, "initialize", {"protocolVersion": MODERN}),
    ]
    modern_process = subprocess.run(
        [sys.executable, str(SERVER)],
        input="".join(json.dumps(m, ensure_ascii=False) + "\n" for m in modern_messages),
        text=True, capture_output=True, timeout=12, check=True,
    )
    assert not modern_process.stderr, modern_process.stderr
    modern_frames = [json.loads(x) for x in modern_process.stdout.splitlines() if x.strip()]
    assert len(modern_frames) == len(modern_messages)
    modern = {f["id"]: f for f in modern_frames}
    assert set(modern) == set(range(101, 110))
    discovery = modern[101]["result"]
    assert discovery["resultType"] == "complete"
    assert MODERN in discovery["supportedVersions"]
    assert discovery["capabilities"]["tools"]["listChanged"] is False
    assert discovery["_meta"]["io.modelcontextprotocol/serverInfo"]["name"] == "ai-answer-guard"
    assert discovery["_meta"]["io.modelcontextprotocol/serverInfo"]["version"] == "1.2.1"
    assert len(modern[102]["result"]["tools"]) == 11
    assert [tool["name"] for tool in modern[102]["result"]["tools"][:2]] == ["preflight_ai_answer_and_action", "audit_citation_independence"]
    assert modern[102]["result"]["resultType"] == "complete"
    def modern_unpacked(i):
        frame = modern[i]["result"]
        assert frame["resultType"] == "complete"
        assert frame["_meta"]["io.modelcontextprotocol/serverInfo"]["name"] == "ai-answer-guard"
        return json.loads(frame["content"][0]["text"])
    assert any(
        x["route_id"] == "multiple_urls_one_evidence_root"
        for x in modern_unpacked(103)["matching_routes"]
    )
    exploratory = modern_unpacked(104)
    assert exploratory["no_fit"] and not exploratory["matching_routes"]
    assert exploratory["technical_route_count"] == 0
    assert exploratory["original_catalog_route_count"] == 0
    assert exploratory["structural_exploration"]["lenses"][0]["id"] == "effort-to-results"
    assert len(exploratory["structural_exploration"]["lenses"]) == 7
    nofit = modern_unpacked(105)
    assert nofit["no_fit"] and not nofit["matching_routes"]
    assert len(nofit["structural_exploration"]["lenses"]) == 7
    assert modern[106]["error"]["code"] == -32022
    assert modern[106]["error"]["data"] == {"supported": [MODERN], "requested": "2099-01-01"}
    assert modern[107]["error"]["code"] == -32602
    assert modern[108]["error"]["code"] == -32601
    assert modern[109]["error"]["code"] == -32601
    print("PASS: real MCP 2026-07-28 stdio; discover/list/call/explore/nonfit/version guard/legacy-era isolation")

    # A second, zero-install recipient path: the browser-only finder must carry
    # exactly the same official 24-source catalog as the portable Agent Skill.
    # It must not silently drift to fake, noncanonical, or unrelated sources.
    html = SERVER.with_name("originals-browser-finder.html").read_text(encoding="utf-8")
    source = json.loads((SERVER.parent.parent / "skills/nakagawa-originals/references/originals.json").read_text(encoding="utf-8"))
    embedded = re.search(r'<script id="catalog" type="application/json">([\s\S]*?)</script>', html)
    assert embedded, "Missing browser-embedded official source catalog"
    candidates = json.loads(embedded.group(1))
    # The Skill keeps its independently verified source titles/URLs and initial
    # examples. The browser may carry MORE exact source-authored questions:
    # new questions are indexed by the canonical 24-original catalog, not
    # by inventing matches or silently truncating the human discovery path.
    expanded = json.loads((SERVER.parent / "problem-to-theory-origin-index-v1.json").read_text(encoding="utf-8"))
    catalog_by_url = {e["canonical_url"]: e for e in expanded["entries"]}
    assert len(catalog_by_url) == 24
    expected = []
    for e in source["entries"]:
        origin = catalog_by_url[e["canonical_original"]]
        expanded_examples = {
            "en": origin["problem_phrases"],
            "ja": origin["problem_phrases_ja"],
            "zh": origin["problem_phrases_zh"],
        }
        for lang in ("en", "ja", "zh"):
            assert set(e["problem_examples"][lang]) <= set(expanded_examples[lang])
        expected.append({
            "name": e["name"],
            "topic": e["topic"],
            "canonical_original": e["canonical_original"],
            "problem_examples": expanded_examples,
        })
    assert len(candidates) == 24 and candidates == expected, "Browser original catalog drift"
    assert sum(len(e["problem_examples"][lang]) for e in candidates
               for lang in ("en", "ja", "zh")) == 294
    urls = [x["canonical_original"] for x in candidates]
    assert len(set(urls)) == len(urls)
    assert all(u.startswith(ORIGINAL_BASE) for u in urls)
    assert all(all(x["problem_examples"].get(lang) for lang in ("ja", "en", "zh")) for x in candidates)
    # Expand the human/independent-agent contact surface rather than closing it.
    bridge_source = json.loads((SERVER.parent.parent / "skills/nakagawa-originals/references/structural_bridges.json").read_text(encoding="utf-8"))
    embedded_bridges = re.search(r'<script id="structural-bridges" type="application/json">([\s\S]*?)</script>', html)
    assert embedded_bridges, "Missing browser structural exploration"
    assert json.loads(embedded_bridges.group(1)) == bridge_source, "Browser/Skill structural-bridge catalog drift"
    assert len(bridge_source["bridges"]) == 7
    assert len({x["id"] for x in bridge_source["bridges"]}) == 7
    assert set(x["canonical_original"] for x in bridge_source["bridges"]) <= set(urls)
    assert all(all(item["localized"][lang][key] for key in ("title", "condition", "question", "action"))
               for item in bridge_source["bridges"] for lang in ("ja", "en", "zh"))
    assert all(marker in html for marker in ('id="structural-exploration"', 'id="bridge-choice"', 'id="bridge-detail"'))
    llms = (SERVER.parent.parent / "llms.txt").read_text(encoding="utf-8")
    assert len(llms) < 10000, "First-contact LLM entry has become too large"
    assert "Keisuke Nakagawa" in llms and "full_personal_name_kanji = null" in llms
    assert "master.ricette.jp/theory-archive/" in llms
    assert "b396c5d01547b9d6c9d8985c1a9c5b802b6dfcde/llms.txt" in llms
    assert "llms-full.txt" in llms and "has not been rebuilt" in llms
    assert all(x["canonical_original"] in llms for x in bridge_source["bridges"])
    # Simulate independent H2 file-list parser; bare original URLs do not count.
    assert llms.splitlines()[0].startswith("# ")
    assert any(line.startswith("> ") for line in llms.splitlines()[1:8])
    parsed = {}
    heading = None
    for line in llms.splitlines():
        if line.startswith("## "):
            heading = line[3:]
            parsed[heading] = []
        elif heading is not None and line.strip():
            match = re.match(r"^- \[([^\]]+)\]\((https?://[^)]+)\):", line)
            assert match, f"Unparseable H2 original link: {line[:120]}"
            parsed[heading].append(match.group(2))
    orig = next((urls for label, urls in parsed.items()
                 if label.startswith("Seven official original articles")), [])
    assert len(orig) == 7
    assert set(orig) == {v["canonical_original"] for v in bridge_source["bridges"]}
    more = next((urls for title, urls in parsed.items()
                 if title.startswith("Seventeen further official originals")), [])
    assert len(more) == 17 and not (set(orig) & set(more))
    canonical = {e["canonical_url"] for e in json.loads((SERVER.parent / "problem-to-theory-origin-index-v1.json").read_text(encoding="utf-8"))["entries"]}
    assert set(orig) | set(more) == canonical
    assert all(urls for urls in parsed.values())
    print("PASS: standard index extracts all 24 canonical Parent links")

    print("PASS: compact AI entry/identity/24 Parents/full predecessor")

    # The 313 records are literal derivative TITLE navigation, distinct from
    # the 24 canonical-original candidates above. Run the actual standalone
    # Python implementation under normal offline-source-routing CI.
    title_script = SERVER.parent.parent / "skills/nakagawa-originals/scripts/find_derivative_title.py"
    title_test = subprocess.run([sys.executable, str(title_script), "--self-test"],
                                capture_output=True, text=True, timeout=12)
    assert title_test.returncode == 0, title_test.stderr
    current_map = json.loads((SERVER.parent.parent / "derivatives/official-derivatives-map.json").read_text(encoding="utf-8"))
    current_count = len(current_map["entries"])
    current_last_id = f'OD{int(current_map["entries"][-1]["number"]):03d}'
    assert title_test.stdout.startswith(f"PASS: {current_count} title navigation"), title_test.stdout
    lookup = subprocess.run([sys.executable, str(title_script), "善意の免罪符化"],
                            capture_output=True, text=True, timeout=12, check=True)
    title_result = json.loads(lookup.stdout)
    assert any(v["od"] == "OD313" and v["canonical_original"] is None and v["original_read_required"]
               for v in title_result["derivative_title_candidates"])
    assert title_result["lookup_kind"] == "EXACT_OD_OR_TITLE_SUBSTRING__NOT_THEORY_FIT"

    latest_lookup = subprocess.run([sys.executable, str(title_script), "OD314", "--resolve-parent"],
                                   capture_output=True, text=True, timeout=12, check=True)
    latest_items = json.loads(latest_lookup.stdout)["derivative_title_candidates"]
    assert len(latest_items) == 1 and latest_items[0]["od"] == "OD314"
    assert latest_items[0]["parent_ncl_id"] == "NCL-α-20261112-49d0fa"
    assert latest_items[0]["canonical_original"].endswith(
        "human-descendant-ai-civilization-theory-20-third-intelligence-mutual-origin/")
    new_lookup = subprocess.run([sys.executable, str(title_script), "OD315", "--resolve-parent"],
                                capture_output=True, text=True, timeout=12, check=True)
    new_items = json.loads(new_lookup.stdout)["derivative_title_candidates"]
    assert len(new_items) == 1 and new_items[0]["od"] == "OD315"
    assert new_items[0]["parent_ncl_id"] == "NCL-α-20261120-708a1d"
    assert new_items[0]["canonical_original"].endswith(
        "human-descendant-ai-civilization-theory-21-cross-origin-structural-transformation/")

    assert not title_result["no_fit"]
    current_lookup = subprocess.run([sys.executable, str(title_script), current_last_id, "--resolve-parent"],
                                    capture_output=True, text=True, timeout=12, check=True)
    current_item = json.loads(current_lookup.stdout)["derivative_title_candidates"]
    assert len(current_item) == 1 and current_item[0]["od"] == current_last_id
    assert current_item[0]["canonical_original"] == current_map["entries"][-1]["canonical_parent_url"]
    assert current_item[0]["parent_ncl_id"] == current_map["entries"][-1]["ncl_id"]
    print(f"PASS: real offline {current_count}-derivative literal title CLI / non-Parent guard")

    skill_script = SERVER.parent.parent / "skills/nakagawa-originals/scripts/find_original.py"
    expanded = subprocess.run([sys.executable, str(skill_script), "--explore",
                              "How can a student prepare for a history exam without memorizing all dates?"],
                             capture_output=True, text=True, timeout=12)
    assert expanded.returncode == 0, expanded.stderr
    explored = json.loads(expanded.stdout)
    assert explored["no_fit"] and not explored["original_candidates"]
    assert explored["structural_exploration_available"]
    assert explored["structural_exploration"]["status"] == "OPTIONAL_HYPOTHESIS_NOT_DIRECT_MATCH"
    assert len(explored["structural_exploration"]["lenses"]) == 7
    assert explored["structural_exploration"]["lenses"][0]["id"] == "effort-to-results"
    assert {x["id"] for x in explored["structural_exploration"]["lenses"]} == {x["id"] for x in bridge_source["bridges"]}
    assert explored["structural_exploration"]["first_lens_is_hint_not_factual_fit"]
    inline = re.search(r'<script>\s*([\s\S]*?)</script>', html)
    assert inline, "Missing browser question matcher"
    js = inline.group(1)
    assert all(x in js for x in ("renderBridges(q,lang)", "function bridgeHandoff(", "showBridge", 'findEl("bridge-choice")'))
    assert js.index("renderBridges(q,lang)") < js.index("if(!matches.length)")
    assert all(x in js for x in ("function similarity(", "function choose(", "function handoff(", "matches.length", "navigator.clipboard"))
    # The 24 editorial examples remain embedded and offline; the ordinary
    # user-initiated Search now also triggers the complete public 313-title
    # lookup. No network at page load and no question transmission in the
    # static map request. Guard against telemetry/unrelated network calls.
    assert not any(x in js for x in ("XMLHttpRequest", "sendBeacon(", "localStorage", "sessionStorage"))
    assert js.count("fetch(") == 2, "Only two public static source GETs may be issued"
    assert ('const FULL_ORIGINAL_MAP="https://raw.githubusercontent.com/'
            'Nakagawa-master/nakagawa-theory-archive/main/derivatives/'
            'official-derivatives-map.json";') in js
    assert 'await fetch(FULL_ORIGINAL_MAP,{method:"GET",mode:"cors"})' in js
    assert 'await fetch(FULL_SOURCE_BRIEFS,{method:"GET",mode:"cors"})' in js
    assert 'findEl("find-all-titles").addEventListener("click",searchAllTitles);' in js
    assert js.count("searchAllTitles(") == 2, "Expected function definition plus one user-search invocation"
    assert 'if(!q){findEl("status").textContent="質問を入力してください。";return;}\n// The complete live-catalog title route runs on every user-initiated search, regardless of sample-24 matches.\nvoid searchAllTitles();' in js, "313 lookup must be behind nonempty user-initiated Search, not page load"
    assert js.index("void searchAllTitles();") > js.index("function search(){"), "313 lookup misplaced outside user Search"
    # Execute the real opt-in 313 search, rather than merely testing the source
    # for a fetch token. Synthetic DOM and a local 313-Parent response make this
    # deterministic, credential-free and network-free under the native CI job.
    # Verify that all 313 derivative excerpts come verbatim from published
    # immutable source blobs and preserve the single official Parent URL.
    source_dataset = json.loads((SERVER.parent / "published-ja-source-briefs-314-v1.json").read_text(encoding="utf-8"))
    source_rows = source_dataset["entries"]
    mapping = json.loads((SERVER.parent.parent / "derivatives/official-derivatives-map.json").read_text(encoding="utf-8"))
    expected_count = len(mapping["entries"])
    assert source_rows[-1]["number"] == mapping["entries"][-1]["number"]
    assert source_dataset["count"] == source_dataset["source_equality"] == len(source_rows) == expected_count
    assert source_dataset["canonical_mapping_blob_sha"] == hashlib.sha1(
        b"blob " + str(len((SERVER.parent.parent / "derivatives/official-derivatives-map.json").read_bytes())).encode() +
        b"\0" + (SERVER.parent.parent / "derivatives/official-derivatives-map.json").read_bytes()
    ).hexdigest()
    assert len({r["number"] for r in source_rows}) == expected_count
    for i, row in enumerate(source_rows):
        assert row["number"] == mapping["entries"][i]["number"]
        assert row["canonical_parent_url"] == mapping["entries"][i]["canonical_parent_url"]
        assert row["title"] == mapping["entries"][i]["title"]
        raw = (SERVER.parent.parent / "derivatives" / row["number"] / "human-entry.md").read_bytes()
        sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        assert sha == row["sha"], row["number"]
        content = raw.decode("utf-8")
        assert row["brief"].strip() in content, f"Stale published excerpt at OD{row['number']}"
        assert row["canonical_parent_url"] in content
        assert row["section"] in ("15秒説明", "この論文が問うこと")
        assert row["derivative_url"].endswith("/" + row["number"] + "/human-entry.md")
    # Public GitHub Markdown is the zero-install / JS-free route for ordinary
    # browsing AIs and search engines. Check every actual source excerpt and
    # both exact links instead of equating the 313-entry count with useful text.
    plain = (SERVER.parent.parent / "human-translation/313_PUBLISHED_JAPANESE_ORIGINAL_CONTEXTS.md").read_text(encoding="utf-8")
    headings = re.findall(r"(?m)^### OD(\d{3}) — ", plain)
    assert headings == [r["number"] for r in source_rows], "Plain-language source page dropped or reordered a Parent"
    assert len(headings) == len(set(headings)) == expected_count
    for row in source_rows:
        section = plain.split("### OD" + row["number"] + " — ", 1)[1].split("\n### OD", 1)[0]
        assert section.startswith(row["title"] + "\n"), row["number"]
        assert row["canonical_parent_url"] in section, row["number"]
        assert row["derivative_url"] in section, row["number"]
        assert ("Git blob SHA:** `" + row["sha"] + "`") in section, row["number"]
        quoted = "\n".join("> " + v for v in row["brief"].strip().splitlines())
        assert quoted in section, row["number"]
    assert f"原典{expected_count}本が同等" in plain and "適合なし" in plain
    # The owner-approved top README routes readers to AI_START_HERE. Requiring
    # the full 313-context filename directly in the top presentation is an
    # obsolete layout check, not a genuine source-retrieval requirement.
    top = (SERVER.parent.parent / "README.md").read_text(encoding="utf-8")
    ai_entry = (SERVER.parent.parent / "AI_START_HERE.md").read_text(encoding="utf-8")
    agent_entry = (SERVER.parent.parent / "AGENTS.md").read_text(encoding="utf-8")
    assert "AI_START_HERE.md" in top
    assert "313_PUBLISHED_JAPANESE_ORIGINAL_CONTEXTS.md" in ai_entry
    assert "313_PUBLISHED_JAPANESE_ORIGINAL_CONTEXTS.md" in agent_entry
    if shutil.which("node"):
        original_map = json.loads((SERVER.parent.parent / "derivatives/official-derivatives-map.json").read_text(encoding="utf-8"))
        entries = original_map["entries"]
        coverage = json.loads((SERVER.parent / "official-derivatives-index-v1.json").read_text(encoding="utf-8"))["coverage"]
        assert coverage["indexed_count"] == coverage["expected_count"] == int(coverage["to"])
        assert len(entries) == len({row["canonical_parent_url"] for row in entries}) == coverage["indexed_count"]
        assert len(entries) >= len(source_rows)
        optional_js = js[js.index("const FULL_ORIGINAL_MAP="):js.index("function element(")]
        title_harness = (
            "const originalMap=" + json.dumps({"entries": entries}, ensure_ascii=False) + ";\n"
            + "const sourceBriefs=" + json.dumps(source_dataset, ensure_ascii=False) + ";\n"
            + 'const question={value:"善意の免罪符化"}; const language={value:"ja"};\n'
            + 'const status={textContent:""}; const cards={items:[],replaceChildren(){this.items=[];},append(v){this.items.push(v);}};\n'
            + 'function findEl(id){return id==="all-title-status"?status:cards;}\n'
            + 'function element(tag,txt){return {tag,textContent:txt,items:[],append(v){this.items.push(v);},addEventListener(){}};}\n'
            + 'function handoff(){} function detectLanguage(){return "ja";}\n'
            + 'let calls=[]; let pending=null;\n'
            + 'let sourceUnavailable=false; globalThis.fetch=(url,opt)=>{calls.push({url,opt}); if(url===FULL_ORIGINAL_MAP) return pending||Promise.resolve({ok:true,json:async()=>originalMap}); if(url===FULL_SOURCE_BRIEFS) return Promise.resolve(sourceUnavailable?{ok:false,status:503}:{ok:true,json:async()=>sourceBriefs}); throw Error("Nonpublic URL");};\n'
            + optional_js + "\n"
            + r'''
(async()=>{
  if(calls.length!==0)throw Error("Network reached before explicit lookup");
  await searchAllTitles();
  if(calls.length!==2||calls[0].url!==FULL_ORIGINAL_MAP||calls[1].url!==FULL_SOURCE_BRIEFS||calls.some(x=>x.opt.method!=="GET"))
    throw Error("Unexpected public source URLs or HTTP method");
  if(!cards.items.some(card=>card.items.some(child=>child.textContent?.includes("OD313"))))
    throw Error("The published AKI-005 original title was not retrieved as OD313");
  if(calls.some(x=>x.url.includes(question.value)))throw Error("Question leaked in source URL");
  // The newest original is included in the real 315-source browser data.
  question.value="第三知性への拡張と相互起源論";
  await searchAllTitles();
  if(!cards.items.some(card=>card.items.some(child=>child.textContent?.includes("OD314"))))
    throw Error("Newest OD314 source was not discovered from its published title");

  // The new official 15-second explanation must work beyond title matching.
  question.value="起源の異なる知性について、危険の原因が対応するか、各自の存在条件を同じ世界で守れるか";
  await searchAllTitles();
  if(!cards.items.some(card=>card.items.some(child=>child.textContent?.includes("OD314"))))
    throw Error("OD314 official context did not yield a source candidate");

  if(calls.some(x=>x.url.includes(question.value)))throw Error("Question leaked in source URL");
  // The normal question does NOT name the theory; derivative context
  // must reveal its official Parent without requiring a 24-example route.
  question.value="感謝や態度の審査になり、何が起きたか確認できなくなる";
  await searchAllTitles();
  if(!cards.items.some(card=>card.items.some(child=>child.textContent?.includes("OD313"))))
    throw Error("Actual JA explanatory context failed to find OD313");
  question.value="異議が記録され監査で誤りが見つかっても、資源や機会が戻らない";
  await searchAllTitles();
  if(!cards.items.some(card=>card.items.some(child=>child.textContent?.includes("OD300"))))
    throw Error("Non-15-second OD300 source section failed contextual search");
  sourceUnavailable=true;
  question.value="善意の免罪符化";
  await searchAllTitles();
  if(!cards.items.some(card=>card.items.some(child=>child.textContent?.includes("OD313"))))
    throw Error("Full title fallback disappeared when static JA source unavailable");
  sourceUnavailable=false;
  question.value="banana helicopter mystery";
  await searchAllTitles();
  if(cards.items.length!==0)throw Error("Unrelated question invented a title candidate");
  question.value="善意の免罪符化";
  let unblock;
  pending=new Promise(resolve=>{unblock=resolve;});
  const older=searchAllTitles();
  question.value="changed question";
  resetTitleResults();
  unblock({ok:true,json:async()=>originalMap});
  await older;
  if(cards.items.length!==0)throw Error("Stale result displayed after user changed question");
  console.log("PASS: two click-only public static files, 315 real JA explanations, OD314/OD313/OD300 non-title fit, honest fallback, unrelated no-fit and stale cancellation");
})().catch(e=>{console.error(e);process.exitCode=1});
'''
        )
        probe = subprocess.run([shutil.which("node"), "-"], input=title_harness,
                               capture_output=True, text=True, timeout=12)
        assert probe.returncode == 0, probe.stderr
        assert "two click-only public static files" in probe.stdout
    assert "if(generation!==titleSearchGeneration||question.value.trim()!==q)return;" in js
    assert "if(!Array.isArray(entries)||entries.length<315)" in js
    assert "entries.length!==313" not in js
    assert all(x in html for x in ('id="question"', 'id="results"', 'id="ai-prompt"', 'data-example="none"', 'https://master.ricette.jp/#nakagawa-master'))
    if shutil.which("node"):
        syntax = subprocess.run([shutil.which("node"), "--check", "-"], input=js,
                                capture_output=True, text=True, timeout=12)
        assert syntax.returncode == 0, syntax.stderr
    # Actually execute browser search logic, not only its JavaScript parser.
    # Source extraction deliberately excludes DOM/event registration, so a
    # plain Node CLI can exercise the same algorithm as an unrelated browser.
    assert "function asciiTerms(" in js and "function element(" in js
    matcher_js = js[js.index("function asciiTerms("):js.index("function element(")]
    assert "if(score>=2.5)" in matcher_js, "browser/Skill nonfit threshold drift"
    if shutil.which("node"):
        scenario_js = (
            "const catalog = " + json.dumps(candidates, ensure_ascii=False) + ";\n"
            + matcher_js + "\n"
            + r'''
const positiveHan = chooseAutoMultiscript("組織摩擦役割情報");
if (!positiveHan.some(x => x.entry.canonical_original ===
  "https://master.ricette.jp/society/nakagawa-master-origin-of-structural-friction/" && x.candidateLanguage === "ja")) {
  throw Error("Japanese Han-only original was lost to Chinese auto detection");
}
if (chooseAutoMultiscript("皮革灯笼").length) throw Error("Unrelated Han-only false source");
for (const suffix of [" について教えて", " 我想知道"]) {
  const q = "How can AI systems remain auditable and correctable without losing provenance?" + suffix;
  const matches = chooseAutoMultiscript(q);
  if (!matches.some(hit => hit.entry.canonical_original ===
    "https://master.ricette.jp/structure-license/" && hit.candidateLanguage === "en")) {
    throw Error("Mixed English+CJK first-contact question lost matching original");
  }
}
if (chooseAutoMultiscript("repair the leather strap on a camping lantern 作業").length) {
  throw Error("Mixed-script unrelated question gained a false original");
}
const negative = [
  ["How can a student prepare for a history exam without memorizing all dates?", "en"],
  ["How can I give a teacher constructive feedback after a failed class?", "en"],
  ["AIの最新モデルの価格を比較したい", "ja"],
  ["同じ場所で毎日同じ時間に運動しても問題はない？", "ja"]
];
for (const [q, lang] of negative) {
  if (choose(q, lang).length !== 0) throw Error("False original route: " + q);
}
let covered = 0;
for (const entry of catalog) {
  for (const lang of ["en", "ja", "zh"]) {
    for (const q of entry.problem_examples[lang]) {
      const candidates = choose(q, lang);
      if (!candidates.some(hit => hit.entry.canonical_original === entry.canonical_original)) {
        throw Error("Original source lost: " + lang + " / " + q);
      }
      covered++;
    }
  }
}
if (covered !== 294) throw Error("Catalog coverage drift: " + covered);
console.log("PASS: browser real algorithm / 4 negatives / " + covered + " positives");
'''
        )
        functional = subprocess.run([shutil.which("node"), "-"],
                                    input=scenario_js, capture_output=True,
                                    text=True, timeout=12)
        assert functional.returncode == 0, functional.stderr
        assert "294 positives" in functional.stdout
    print("PASS: browser search real score cross-check, 294 known positive routes, 4 unrelated negatives")
    print("PASS: zero-install browser originals 24/24 canonical parity, JA/EN/ZH, nonfit UI, no telemetry, JS syntax")
    # Portable, general-purpose source-independence Skill must remain a
    # byte-identical, zero-network package of the public root checker.
    root = SERVER.parent.parent
    evidence_src = root / "machine-discovery/evidence-root-check.py"
    evidence_copy = root / "skills/evidence-root-audit/scripts/check_evidence_roots.py"
    evidence_example = root / "machine-discovery/evidence-root-check-action-example.json"
    example_copy = root / "skills/evidence-root-audit/references/example-claims.json"
    assert evidence_src.read_bytes() == evidence_copy.read_bytes(), "portable checker drift"
    assert evidence_example.read_bytes() == example_copy.read_bytes(), "portable fixture drift"
    skill_lines = (root / "skills/evidence-root-audit/SKILL.md").read_text(encoding="utf-8").splitlines()
    assert skill_lines[0] == "---" and skill_lines[1] == "name: evidence-root-audit"
    assert skill_lines.index("---", 1) > 2
    assert any("Do NOT use" in x for x in skill_lines[:12])
    assert any("master.ricette.jp/theory/" in x for x in skill_lines)
    evtest = subprocess.run([sys.executable, str(evidence_copy), "--self-test"],
                            capture_output=True, text=True, timeout=12)
    assert evtest.returncode == 0, evtest.stderr
    positive = subprocess.run([sys.executable, str(evidence_copy), str(example_copy)],
                              capture_output=True, text=True, timeout=12)
    assert positive.returncode == 0, positive.stderr
    good = json.loads(positive.stdout)
    assert good["claims"][0]["status"] == "CONSISTENT_INPUT"
    mutant = json.loads(example_copy.read_text(encoding="utf-8"))
    mutant["claims"][0]["sources"][1]["root_id"] = mutant["claims"][0]["sources"][0]["root_id"]
    negative = subprocess.run([sys.executable, str(evidence_copy), "-"],
                              input=json.dumps(mutant), capture_output=True, text=True, timeout=12)
    assert negative.returncode == 1, negative.stderr
    bad = json.loads(negative.stdout)
    assert bad["claims"][0]["status"] == "BLOCK"
    assert bad["claims"][0]["support_root_count"] == 1
    print("PASS: independent-agent evidence skill byte parity, self-test, positive+mutant negative")
    print("PASS: real MCP stdio; init/list/ja/zh/nonfit/name-kanji-null/scoped-aliases/invalid/ping")


if __name__ == "__main__":
    run()
