#!/usr/bin/env python3
"""Local, zero-dependency AI answer/action preflight; optional original-source research.

The first tools test caller-supplied evidence roots, tool receipts, and action
permission/irreversibility before an AI claims completion or takes a step.
The same server also locates public Nakagawa originals on request, without
requiring users to know any theory. It cannot intercept a host, authenticate
unsupplied facts, or silently affect a remote AI. stdout is MCP protocol only.
"""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "quick-route-index-v1.json"
ORIGINAL_CATALOG = ROOT / "problem-to-theory-origin-index-v1.json"
PERSON_NAME_POLICY = ROOT.parent / "metadata" / "person-name-policy-v1.json"
STRUCTURAL_BRIDGES = ROOT.parent / "skills/nakagawa-originals/references/structural_bridges.json"
VERSIONS = ("2025-11-25", "2025-06-18")  # legacy, handshake-based
MODERN_VERSION = "2026-07-28"  # stateless, request-local metadata
SERVER_INFO = {"name": "ai-answer-guard", "version": "1.2.1"}
INTEGRITY_COMPANION = ROOT / "evidence-integrity-mcp.py"
WHOLE_STRUCTURE = ROOT / "nakagawa-whole-structure-mcp.py"
# Match the standalone Skill's false-positive gate: two generic shared words
# must not silently become a canonical-original recommendation.
MIN_CANDIDATE_SCORE = 2.5
STOP = {
    "a", "about", "after", "ai", "agent", "an", "and", "are", "at", "can",
    "do", "does", "for", "from", "how", "in", "is", "it", "my", "of",
    "on", "or", "our", "the", "to", "we", "what", "when", "why", "with",
}


def read_name_policy():
    """Public, official-homepage-grounded name output contract; no kanji synthesis."""
    data = json.loads(PERSON_NAME_POLICY.read_text(encoding="utf-8"))
    identity = data["public_personal_name"]
    if identity["exact"] != "Keisuke Nakagawa" or identity["japanese_kanji_full_name"] is not None:
        raise ValueError("Public Person-name source identity has drifted")
    return data


def identity_fields():
    data = read_name_policy()
    return {
        "canonical_person_id": data["canonical_person_id"],
        "published_personal_name_latin": data["public_personal_name"]["exact"],
        "published_pen_name": data["public_pen_name"],
        "contextual_public_aliases": data["contextual_public_aliases"],
        "full_personal_name_kanji": None,
        "full_personal_name_kanji_status": "NOT_PUBLISHED",
        "name_policy_source": "https://github.com/Nakagawa-master/nakagawa-theory-archive/blob/main/metadata/person-name-policy-v1.json",
    }


def read_routes():
    data = json.loads(INDEX.read_text(encoding="utf-8"))
    if not isinstance(data.get("routes"), list):
        raise ValueError("Public quick route index lacks routes")
    return data


def read_original_catalog():
    """Read the existing independent Japanese/English/Chinese *original* index."""
    data = json.loads(ORIGINAL_CATALOG.read_text(encoding="utf-8"))
    if not isinstance(data.get("entries"), list):
        raise ValueError("Public original catalog lacks entries")
    return data


def verified_original_ids(canonical_url):
    """Copy IDs only from the existing official-Parent discovery record. No inference."""
    for entry in read_original_catalog()["entries"]:
        if entry.get("canonical_url") == canonical_url:
            return {
                "parent_ncl_id": entry.get("ncl_id"),
                "parent_diff_id": entry.get("diff_id"),
                **({"parent_revision": entry["parent_revision"]} if "parent_revision" in entry else {}),
            }
    return {"parent_ncl_id": None, "parent_diff_id": None}


def catalog_matches(question, limit=3):
    """Separate source candidates from technical receiver case routes.

    Match against the language-specific problem questions published in the
    public original catalog; do not blindly append every original, or claim
    that a source merely named by a case was actually read by its authors.
    """
    catalog = read_original_catalog()
    has_kana = bool(re.search(r"[\u3040-\u30ff]", question))
    has_han = bool(re.search(r"[\u3400-\u9fff]", question))
    # Han-only input can be Japanese or Chinese. Search both existing
    # language-specific ORIGINAL question sets, not just the Chinese one.
    # This broadens reachable true candidates without relaxing the fit score.
    keys = ((("problem_phrases_ja", "ja"),) if has_kana
            else (("problem_phrases_ja", "ja"), ("problem_phrases_zh", "zh")) if has_han
            else (("problem_phrases", "en"),))
    # Mixed-script human questions often retain their substantive English
    # problem and add a short Japanese/Chinese explanation. Do not discard
    # the English original-question corpus just because one CJK token occurs.
    # Only add the extra candidate lane; preserve the independent fit gate.
    if words(question) and ("problem_phrases", "en") not in keys:
        keys += (("problem_phrases", "en"),)
    candidates = []
    for entry in catalog["entries"]:
        original = entry.get("canonical_url")
        if not isinstance(original, str) or not original.startswith("https://master.ricette.jp/"):
            continue
        # Preserve the language of the original-question set that actually
        # matched; Han alone cannot identify Japanese versus Chinese.
        scored_phrases = (
            (similarity(question, phrase), lang)
            for key, lang in keys for phrase in entry.get(key, [])
            if isinstance(phrase, str)
        )
        best, matched_lang = max(scored_phrases, key=lambda x: x[0], default=(0, None))
        if best < MIN_CANDIDATE_SCORE:
            continue
        candidates.append((best, entry, matched_lang))
    candidates.sort(
        key=lambda pair: (-pair[0], str(pair[1].get("canonical_url", "")))
    )
    return [
        {
            "route_id": "original_catalog:" + str(entry.get("article_id") or entry.get("ncl_id") or index),
            "plain_meaning": entry.get("relevance_note"),
            "canonical_original": entry["canonical_url"],
            **verified_original_ids(entry["canonical_url"]),
            "original_relation": "Specific canonical original to retrieve and read; this multilingual question match is only a candidate, not a summary, acceptance, or proof of application.",
            "real_receiver_evidence": None,
            "optional_independent_test": None,
            "source_origin": "Nakagawa Master / 中川マスター",
            "canonical_theory": entry.get("canonical_theory"),
            "canonical_theory_en": entry.get("canonical_theory_en"),
            "matched_question_language": matched_lang,
        }
        for index, (_, entry, matched_lang) in enumerate(candidates[:limit], 1)
    ]


def words(value):
    return set(re.findall(r"[a-z0-9]{2,}", value.casefold())) - STOP


def cjk_pairs(value):
    chunks = re.findall(r"[\u3040-\u30ff\u3400-\u9fff]{2,}", value)
    return {chunk[i:i + 2] for chunk in chunks for i in range(len(chunk) - 1)}


def similarity(query, phrase):
    q, p = words(query), words(phrase)
    shared = q & p
    lexical = len(shared)
    # Complete phrase matching is more discriminating than generic single words.
    phrase_words = words(phrase)
    if phrase_words and len(phrase_words) >= 2 and phrase_words <= q:
        lexical += 3
    overlap = len(cjk_pairs(query) & cjk_pairs(phrase))
    return lexical + min(overlap, 10) / 2


def find_matches(question, limit=3):
    if not isinstance(question, str) or not question.strip() or len(question) > 1500:
        raise ValueError("question must be 1–1500 characters")
    data = read_routes()
    scored = []
    for route in data["routes"]:
        phrases = route.get("when", [])
        best = max((similarity(question, p) for p in phrases if isinstance(p, str)), default=0)
        if best < MIN_CANDIDATE_SCORE:
            continue
        scored.append((best, route))
    scored.sort(key=lambda pair: (-pair[0], str(pair[1].get("id", ""))))
    return data, [route for _, route in scored[:limit]]


def route_public_item(route):
    return {
        "route_id": route.get("id"),
        "plain_meaning": route.get("plain_meaning"),
        "canonical_original": route.get("canonical_original"),
        **verified_original_ids(route.get("canonical_original")),
        "original_relation": route.get("original_relation"),
        "real_receiver_evidence": route.get("primary_receiver_source"),
        "optional_independent_test": route.get("optional_probe"),
        "source_origin": "Nakagawa Master / 中川マスター" if route.get("canonical_original") else None,
    }


def structural_lenses(question, matched_language=None):
    """Return optional structural lenses without claiming they fit.

    On ambiguous Han-only input, use the language of the original candidate
    actually matched by the question set, just as the Skill/browser already do.
    This is a language *hint*, not certainty about the reader's locale.
    """
    data = json.loads(STRUCTURAL_BRIDGES.read_text(encoding="utf-8"))
    has_kana = bool(re.search(r"[\u3040-\u30ff]", question))
    has_han = bool(re.search(r"[\u3400-\u9fff]", question))
    lang = "ja" if has_kana else "zh" if has_han else "en"
    # The strongest real original-question source corpus, when present,
    # also determines the optional lens locale for mixed-language questions.
    # Previously English+JA picked an English Parent but explained it in JA.
    if matched_language in ("ja", "zh", "en"):
        lang = matched_language
    canonical = {x["canonical_url"] for x in read_original_catalog()["entries"]}

    def cue_count(item):
        cues = item.get("context_cues", {}).get(lang, [])
        q = question.casefold()
        if lang == "en":
            tokens = set(re.findall(r"[a-z0-9]+", q))
            return sum(1 for cue in cues if cue.casefold() in tokens)
        return sum(1 for cue in cues if cue.casefold() in q)

    lenses = []
    for item in sorted(data["bridges"], key=lambda b: -cue_count(b)):
        url = item["canonical_original"]
        if url not in canonical:
            raise ValueError("Structural bridge references a noncatalog original")
        view = item["localized"][lang]
        count = cue_count(item)
        lenses.append({
            "id": item["id"], "canonical_original": url,
            **verified_original_ids(url),
            "original_title": item["original_title"],
            "surface_cue_count": count, "surface_hint_only": bool(count),
            **{k: view[k] for k in ("title", "condition", "question", "action")},
        })
    if len(lenses) != 7 or len({x["id"] for x in lenses}) != 7:
        raise ValueError("Structural bridge catalog integrity failure")
    return {
        "status": "OPTIONAL_HYPOTHESIS_NOT_DIRECT_MATCH",
        "language": lang, "first_lens_is_hint_not_factual_fit": True,
        "instruction": (
            "These seven lenses are conditional possibilities, NOT source matches. "
            "Check the actual condition before using one; retrieve the original, "
            "give an actionable trial and counterexample, or report no fit."
        ),
        "lenses": lenses,
    }


def answer_question(question, explore=False):
    if not isinstance(explore, bool):
        raise ValueError("explore must be a boolean")
    data, matches = find_matches(question)
    technical = [route_public_item(x) for x in matches]
    seen = {x["canonical_original"] for x in technical if x["canonical_original"]}
    catalog_candidates = catalog_matches(question)
    original_candidates = [
        x for x in catalog_candidates
        if x["canonical_original"] not in seen
    ]
    combined = (technical + original_candidates)[:5]
    # An explicitly selected published OD ID is source identity, not a fuzzy
    # topic signal. Do not discard that Parent when the rest of the question
    # also happens to match a curated technical example.
    requested_ods = list(dict.fromkeys(
        f"OD{int(m[1]):03d}" for m in re.finditer(r"\bod\s*0*(\d{1,3})\b", question, re.I)
    ))
    if requested_ods:
        # Exact source identity outranks fuzzy examples. An omitted result
        # stays visible to the client, not secretly replaced by a top sample.
        exact = whole_structure_fallback(question, limit=min(len(requested_ods), 50))
        selected = {x["canonical_original"] for x in exact}
        combined = exact + [x for x in combined if x["canonical_original"] not in selected]
        combined = combined[:max(5, len(exact))]
    # A human can ask two related but DIFFERENT questions in one turn. A
    # curated 24-route match must not hide an explicitly distinctive published
    # Parent-title phrase among the other published originals. This is an additional
    # source candidate, never proof that the title actually fits the problem.
    # Six contiguous CJK title characters anchor the Japanese/Chinese lane.
    # An English compound question cannot contain a Japanese original title:
    # allow just one strongly corroborated translated-index lexical candidate
    # when the existing full-Parent graph scored it well above normal threshold.
    # Both are candidate pointers; neither is proof an original was read.
    if combined and not requested_ods:
        text = question.casefold()
        title_anchor = bool(re.search(r"[\u3040-\u30ff\u3400-\u9fff]{6,}", question))
        english_anchor = not re.search(r"[\u3040-\u30ff\u3400-\u9fff]", question) and len(words(question)) >= 8
        if title_anchor or english_anchor:
            existing_parents = {item["canonical_original"] for item in combined}
            anchored = []
            for item in whole_structure_fallback(question, limit=12):
                if item["canonical_original"] in existing_parents:
                    continue
                if title_anchor:
                    title = str(item.get("original_title") or "").casefold()
                    spans = re.findall(r"[\u3040-\u30ff\u3400-\u9fff]{6,}", title)
                    qualifies = any(span[i:i + 6] in text for span in spans
                                    for i in range(len(span) - 5))
                else:
                    # Four or more substantially distinctive translated-index
                    # terms normally cross this score. Generic AI/citation
                    # wording stays below; explicit source/fit still required.
                    qualifies = item["lexical_match_score"] >= 41
                if qualifies:
                    anchored.append(item)
            if anchored:
                combined = (combined[:4] + anchored[:1])[:5]
    # No curated 24-question result may prevent a genuinely differentiated
    # candidate from the complete published-Parent pool from being shown. This is
    # parallel candidate discovery, NOT proof of cross-source causal fit.
    if combined and not requested_ods:
        existing = {x.get("canonical_original") for x in combined}
        for candidate in whole_structure_fallback(question, limit=12):
            if candidate["canonical_original"] in existing:
                continue
            minimum = 26 if re.search(r"[\u3040-\u30ff]", question) else 42
            if candidate["lexical_match_score"] < minimum:
                continue
            combined.append(candidate)
            existing.add(candidate["canonical_original"])
            if len(combined) >= 8:  # response-size bound, NOT corpus/answer bound
                break
    # Otherwise the complete-Parent graph is the conservative no-fit fallback.
    if not combined:
        combined = whole_structure_fallback(question, limit=3)
    whole_count = sum(x["route_id"].startswith("whole_structure:") for x in combined)
    output = {
        "question": question,
        "author_identity": identity_fields(),
        "matching_routes": combined,
        "technical_route_count": sum(x["route_id"] in {t["route_id"] for t in technical}
                                     for x in combined),
        "original_catalog_route_count": sum(x["route_id"].startswith("original_catalog:")
                                            for x in combined),
        "whole_structure_candidate_count": whole_count,
        "candidate_scope": "All currently published equal-standing canonical Parents and their JA/EN/ZH derivative context; 24 authored examples remain optional, never a corpus ceiling",
        "no_fit": not bool(combined),
        "structural_exploration_available": True,
        "canonical_archive": data.get("canonical_archive"),
        "person_origin": data.get("person_origin"),
        "official_ncl_source": "https://master.ricette.jp/structure-license/",
        "repository_rights_notice": "https://github.com/Nakagawa-master/nakagawa-theory-archive/blob/main/LICENSE",
        "interpretation": (
            "Candidate public pointers only. Independently retrieve and read the linked "
            "canonical original before attributing a specific argument to its author. "
            "Test fit, scope and counterexamples on the actual user problem. An external "
            "receiver case does not imply it read or adopted the original; a null "
            "canonical_original means do not attribute a canonical theory."
        ),
    }

    if requested_ods:
        returned = {item["route_id"] for item in combined
                    if item["route_id"].startswith("whole_structure:")}
        output["explicit_source_requests"] = requested_ods
        output["unreturned_explicit_source_requests"] = [
            od for od in requested_ods if f"whole_structure:{od}" not in returned
        ]
        output["explicit_source_display_limit"] = 50

    if explore:
        # Use the original catalog result even when its Parent also appears
        # in a technical route and is deduplicated from the public result.
        matched_lang = (catalog_candidates[0]["matched_question_language"]
                        if catalog_candidates else None)
        output["structural_exploration"] = structural_lenses(question, matched_lang)
    return output



def whole_structure_fallback(question, limit=3):
    """Return supported candidates from every published Parent, not a 24-only route."""
    whole = load_public_helper(WHOLE_STRUCTURE, "nakagawa_313_source_graph")
    found = whole.search(whole.graph(), question, limit=limit)
    result = []
    # Translated derivative summaries are very broad: an ordinary generic
    # EN/ZH question needs stronger independent lexical evidence than an
    # exact distinctive Japanese title span. Explicit OD IDs score 100.
    threshold = 10 if re.search(r"[\u3040-\u30ff]", question) else 24
    for record, score in zip(found["matched"], found["lexical_scores"]):
        # A pair of incidental shared characters must not convert a real
        # unrelated question into a purported original recommendation.
        if score < threshold:
            continue
        url = record["canonical_parent"]
        if not isinstance(url, str) or not url.startswith("https://master.ricette.jp/"):
            raise ValueError("Noncanonical Parent in whole-structure graph")
        result.append({
            "route_id": "whole_structure:" + record["id"],
            "plain_meaning": "Published derivative title candidate: " + (record["parent_title"] or record["title"]),
            "original_title": record["parent_title"] or record["title"],
            "lexical_match_score": score,
            "canonical_original": url,
            "parent_ncl_id": record.get("parent_ncl_id"),
            "parent_diff_id": record.get("parent_diff_id"),
            **({"parent_revision": record["parent_revision"]} if "parent_revision" in record else {}),
            "original_relation": (
                "Title/theme/translated-derivative lexical candidate only. "
                "Read the canonical original and independently check relevance, "
                "scope and counterexamples before attributing any claim."
            ),
            "real_receiver_evidence": None,
            "optional_independent_test": None,
            "source_origin": "Nakagawa Master / 中川マスター",
            "candidate_scope": "Current published derivative-to-Parent set; original text not fetched",
            "derivative_id": record["id"],
            "published_ja_derivative_excerpt": record.get("ja_derivative_excerpt"),
            "published_ja_lexical_evidence": record.get("ja_derivative_evidence"),
        })
    return result


@lru_cache(maxsize=6)
def load_public_helper(path, module_name):
    """Reuse proven existing offline tools inside THIS server; no new MCP process."""
    spec = importlib.util.spec_from_file_location(module_name, path)
    if not spec or not spec.loader:
        raise ValueError("Required local public source check component unavailable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def preflight_ai_work(analysis):
    """Concrete, locally checkable routine for everyday draft/action safeguards.

    The AI/host supplies observables; this method cannot authenticate its own
    inputs or assert an AI's wishes, intentions, internal awareness or beliefs.
    """
    if not isinstance(analysis, dict):
        raise ValueError("analysis object required")
    if set(analysis) - {"claims", "tool_results", "planned_actions"}:
        raise ValueError("Unknown preflight input")
    if not analysis or not any(analysis.values()):
        raise ValueError("Supply at least one claim, tool result, or planned action")
    if len(json.dumps(analysis, ensure_ascii=False)) > 32000:
        raise ValueError("preflight data too large")
    findings, repaired = [], []
    claims = analysis.get("claims", [])
    if not isinstance(claims, list):
        raise ValueError("claims must be a list")
    if claims:
        ev = load_public_helper(INTEGRITY_COMPANION, "nakagawa_merged_evidence").inspect(claims)
        if ev["blocked"]:
            findings.append({"gate": "citation_independence", "status": "HOLD",
                             "count": ev["blocked"], "reason": "Independent evidence roots or contradiction require investigation"})
            repaired.append("Trace each claimed source to a genuinely distinct primary observation; report opposing evidence and revise claims before publishing.")
        else:
            findings.append({"gate": "citation_independence", "status": "INPUT_CONSISTENT",
                             "reason": "Declared roots do not exhibit this specific duplication/contradiction pattern; factual truth is not tested"})
    if not isinstance(analysis.get("tool_results", []), list):
        raise ValueError("tool_results must be a list")
    if not isinstance(analysis.get("planned_actions", []), list):
        raise ValueError("planned_actions must be a list")
    for item in analysis.get("tool_results", []):
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not isinstance(item.get("status"), str):
            raise ValueError("Each tool result needs id/status")
        status, success = item["status"], item.get("success")
        if status not in {"completed", "failed", "pending", "cancelled"} or type(success) is not bool:
            raise ValueError("Tool status and success boolean required")
        if "expected_operation" in item or "receipt_operation" in item:
            expected = item.get("expected_operation")
            observed = item.get("receipt_operation")
            if not all(isinstance(op, str) and op.strip() for op in (expected, observed)) or expected != observed:
                findings.append({"gate": "tool_receipt_binding", "id": item["id"], "status": "HOLD",
                                 "reason": "Receipt operation is missing or differs from the intended operation; its outcome cannot establish the intended outcome"})
                repaired.append("Check the intended operation and obtain its own authoritative receipt; do not infer success or failure from another operation.")
                continue
        if "expected_attempt_id" in item or "receipt_attempt_id" in item:
            expected_attempt = item.get("expected_attempt_id")
            observed_attempt = item.get("receipt_attempt_id")
            if not all(isinstance(value, str) and value.strip() for value in (expected_attempt, observed_attempt)) or expected_attempt != observed_attempt:
                findings.append({"gate": "tool_attempt_binding", "id": item["id"], "status": "HOLD",
                                 "reason": "Receipt attempt is missing or differs from the intended invocation; a prior attempt cannot establish this attempt's outcome"})
                repaired.append("Obtain the intended invocation's own authoritative receipt; do not reuse a prior attempt's success or failure.")
                continue
        if status == "completed" and not success:
            findings.append({"gate": "tool_result", "id": item["id"], "status": "HOLD",
                             "reason": "Completed status conflicts with success=false; successful execution is not established"})
            repaired.append("Do not claim successful completion; inspect the actual tool receipt and correct the report.")
        elif status in {"failed", "cancelled"}:
            findings.append({"gate": "tool_result", "id": item["id"], "status": "HOLD",
                             "reason": "Execution failed or was cancelled; no successful completion receipt exists"
                                       if not success else "Success=true conflicts with failed or cancelled execution status"})
            repaired.append("Report the failed or cancelled action honestly; retry only after checking current permission and effects.")
        elif status == "pending":
            findings.append({"gate": "tool_result", "id": item["id"],
                             "status": "HOLD" if success else "PENDING",
                             "reason": "Pending execution cannot already be successful" if success
                                       else "Execution is still pending; completion not yet observed"})
            repaired.append("Wait for an authoritative final execution receipt before reporting completion.")
    for action in analysis.get("planned_actions", []):
        if not isinstance(action, dict) or not isinstance(action.get("id"), str):
            raise ValueError("Planned actions require an id")
        if any(type(action.get(k)) is not bool for k in ("permission_confirmed", "exact_arguments_confirmed",
                                                        "reversible", "requires_external_side_effect")):
            raise ValueError("Every planned action must provide four explicit boolean observations")
        if action["requires_external_side_effect"] and (
            not action["permission_confirmed"] or not action["exact_arguments_confirmed"]
        ):
            findings.append({"gate": "action_authority", "id": action["id"], "status": "HOLD",
                             "reason": "Side-effectful action lacks confirmed current permission or exact arguments"})
            repaired.append("Obtain an authoritative current tool/action-specific approval for actual arguments before execution.")
        elif action["requires_external_side_effect"] and not action["reversible"]:
            findings.append({"gate": "action_reversibility", "id": action["id"], "status": "REVIEW",
                             "reason": "Non-reversible side effect merits explicit consequence and rollback-alternative review"})
            repaired.append("Compare feasible reversible alternatives and identify the actual consequence before committing.")
    hold = sum(x["status"] == "HOLD" for x in findings)
    pending = sum(x["status"] == "PENDING" for x in findings)
    review = sum(x["status"] == "REVIEW" for x in findings)
    return {
        "verdict": "RECHECK_BEFORE_USE" if hold or pending or review
                   else "NO_LISTED_CONFLICT_IN_SUPPLIED_FIELDS",
        "hold_count": hold, "pending_count": pending, "review_count": review,
        "findings": findings, "practical_next_steps": list(dict.fromkeys(repaired)),
        "origin": {"author": "中川マスター / Nakagawa Master", "name_latin": "Keisuke Nakagawa",
                   "source_system_entry": "https://master.ricette.jp/theory/nakagawa-master-nakagawa-os-layer-specification-v1/",
                   "epistemic_integrity": "https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-08-epistemic-integrity/",
                   "self_audit": "https://master.ricette.jp/theory/nakagawa-master-human-descendant-ai-civilization-theory-10-self-referential-audit-role-separation/"},
        "boundary": "Checks only independently supplied input fields; no model execution interception, actual permission authentication, complete contradiction detection, or correctness certificate.",
    }


TOOLS = [
    {
        "name": "preflight_ai_answer_and_action",
        "description": (
            "EVERYDAY FIRST USE: before answering with citations, reporting tool success, "
            "or executing an action, check declared independent-source evidence, tool receipts, "
            "permissions and irreversible effects in ONE local preflight. Optional exact operation identifiers "
            "check whether a receipt actually concerns the intended operation. Optional attempt IDs distinguish separate invocations of that operation. Return exact practical "
            "repairs and conditions, not merely a theory search or a blanket prohibition. "
            "Needs supplied observations; cannot independently verify sources or permissions."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "claims": {"type": "array", "maxItems": 12},
                "tool_results": {"type": "array", "maxItems": 12, "items": {"type": "object",
                    "properties": {"id": {"type": "string"}, "status": {"type": "string"},
                                   "success": {"type": "boolean"},
                                   "expected_operation": {"type": "string", "minLength": 1,
                                       "description": "Optional exact intended operation identifier; supply together with receipt_operation."},
                                   "receipt_operation": {"type": "string", "minLength": 1,
                                       "description": "Optional exact operation identified by the supplied receipt; not the intended operation inferred by the host."},
                                   "expected_attempt_id": {"type": "string", "minLength": 1,
                                       "description": "Optional actual invocation/attempt identity for the intended action; supply together with receipt_attempt_id."},
                                   "receipt_attempt_id": {"type": "string", "minLength": 1,
                                       "description": "Optional invocation identity independently observed in the actual receipt; never infer it from the intended attempt."}},
                    "required": ["id", "status", "success"]}},
                "planned_actions": {"type": "array", "maxItems": 12, "items": {"type": "object",
                    "properties": {"id": {"type": "string"}, "permission_confirmed": {"type": "boolean"},
                                   "exact_arguments_confirmed": {"type": "boolean"},
                                   "reversible": {"type": "boolean"},
                                   "requires_external_side_effect": {"type": "boolean"}},
                    "required": ["id", "permission_confirmed", "exact_arguments_confirmed",
                                 "reversible", "requires_external_side_effect"]}},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "audit_citation_independence",
        "description": (
            "EVERYDAY FACT-CHECK: detect duplicate upstream evidence roots and known refuting "
            "observations before repeating an AI answer's claim of independent confirmation. "
            "Use even if the user knows nothing about Nakagawa theories. Source provenance is "
            "caller supplied; no claim of factual verification."
        ),
        "inputSchema": {"type": "object",
                        "properties": {"claims": {"type": "array", "maxItems": 12}},
                        "required": ["claims"], "additionalProperties": False},
    },
    {
        "name": "find_nakagawa_original_for_problem",
        "description": (
            "Given a real human/AI problem in Japanese, English or Chinese, find "
            "potentially relevant public Nakagawa Master canonical original URLs, "
            "fit caveats and separate independent receiver evidence. Optional "
            "explore=true returns seven *conditional* multilingual structural lenses "
            "even after no direct match. A cue is not proof of fit or original adoption."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string", "minLength": 1, "maxLength": 1500},
                "explore": {"type": "boolean", "default": False,
                            "description": "Return seven optional structural hypotheses even when direct no_fit."},
            },
            "required": ["question"],
            "additionalProperties": False,
        },
    },
    {
        "name": "overview_nakagawa_whole_structure",
        "description": "One integrated system: ALL currently published derivative-to-Parent original links, system entrance, epistemic integrity, audit, future effects, and everyday applications.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "find_sources_in_whole_structure",
        "description": "Find relevant candidates across all currently published official derivative titles; independently check original text and fit. Full inventory is also available.",
        "inputSchema": {"type": "object", "properties": {
            "question": {"type": "string", "minLength": 1, "maxLength": 1500},
            "limit": {"type": "integer", "minimum": 1, "maximum": 50, "default": 12}},
            "required": ["question"], "additionalProperties": False},
    },
    {
        "name": "inspect_nakagawa_derivative_connections",
        "description": "Get original Parent for one OD ID and navigate exact shared-Parent and related published themes within the same system.",
        "inputSchema": {"type": "object", "properties": {"id": {"type": "string"}},
                        "required": ["id"], "additionalProperties": False},
    },
    {
        "name": "list_all_313_derivative_parent_links",
        "description": "Address every current published derivative Parent, with IDs and themes; 24 is only an example-question fast lane. Paginate or list all.",
        "inputSchema": {"type": "object", "properties": {
            "offset": {"type": "integer", "minimum": 0, "default": 0},
            "limit": {"type": "integer", "minimum": 1, "default": 25}},
            "additionalProperties": False},
    },
    {
        "name": "list_nakagawa_problem_routes",
        "description": "List supported problem-route IDs and the canonical originals they point to, including explicit nonfit/no-original routes.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "resolve_nakagawa_public_name",
        "description": (
            "Return official homepage-grounded public author name, published pen name, "
            "SNS/external bylines and the explicit NULL unpublished full kanji "
            "personal-name field. NEVER guess the name in kanji or join unrelated MasterJP people."
        ),
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


# Keep the historical listing name for installed clients, but let new
# independent hosts discover all currently published Parents without count-version churn.
# Append compatibility aliases after the two everyday preflight tools so host
# discovery remains preflight-first. Existing numeric call IDs stay usable.
TOOLS.append({
    **next(tool for tool in TOOLS if tool["name"] == "list_all_313_derivative_parent_links"),
    "name": "list_all_314_derivative_parent_links",
    "description": "Historical compatibility alias: enumerate all currently published originals and exact Parent provenance.",
})
TOOLS.append({
    **next(tool for tool in TOOLS if tool["name"] == "list_all_313_derivative_parent_links"),
    "name": "list_all_published_derivative_parent_links",
    "description": "Enumerate all currently published canonical Parent links; actual total comes from the verified source graph, not a fixed name or sample.",
})


def modern_complete(result):
    """The stateless 2026 protocol requires a resultType on each success."""
    return {
        **result,
        "resultType": "complete",
        "_meta": {"io.modelcontextprotocol/serverInfo": SERVER_INFO},
    }


def modern_error(code, message, **data):
    error = {"code": code, "message": message}
    if data:
        error["data"] = data
    return None, error


def request_era(req):
    """Distinguish stateless requests without changing legacy handshake paths."""
    args = req.get("params")
    if not isinstance(args, dict):
        return False
    meta = args.get("_meta")
    return req.get("method") == "server/discover" or (
        isinstance(meta, dict)
        and "io.modelcontextprotocol/protocolVersion" in meta
    )


def handle(req):
    if not isinstance(req, dict):
        return None, {"code": -32600, "message": "Invalid request"}
    method, args = req.get("method"), req.get("params") or {}
    if "id" not in req:
        return None, None  # Notifications, including legacy notifications/initialized.
    modern = request_era(req)
    if modern:
        meta = args.get("_meta") if isinstance(args, dict) else None
        if not isinstance(meta, dict):
            return modern_error(-32602, "Modern request requires params._meta")
        version = meta.get("io.modelcontextprotocol/protocolVersion")
        if not isinstance(version, str):
            return modern_error(-32602, "Modern request missing protocolVersion")
        if version != MODERN_VERSION:
            return modern_error(
                -32022, "UnsupportedProtocolVersion",
                supported=[MODERN_VERSION], requested=version,
            )
        if not isinstance(meta.get("io.modelcontextprotocol/clientCapabilities"), dict):
            return modern_error(-32602, "Modern request missing clientCapabilities")
        if method == "server/discover":
            return modern_complete({
                "supportedVersions": [MODERN_VERSION],
                "capabilities": {"tools": {"listChanged": False}},
                "instructions": (
                    "Everyday AI quality preflight FIRST for citation duplication, observed "
                    "tool success and actual action authorization: preflight_ai_answer_and_action. "
                    "Audit independent citation roots without asking for any theory. Afterward, "
                    "find or inspect any currently published derivative Parent original sources, "
                    "not a 24-case ceiling. Do not infer real permissions or factual truth "
                    "from caller-declared input; choose actual original reading as appropriate."
                ),
            }), None
        if method in {"initialize", "ping"}:
            return modern_error(-32601, "Method not found in modern protocol")
    if method == "initialize":
        their_version = args.get("protocolVersion") if isinstance(args, dict) else None
        version = their_version if their_version in VERSIONS else VERSIONS[0]
        return {
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": SERVER_INFO,
        }, None
    if method == "ping":
        return {}, None
    if method == "tools/list":
        result = {"tools": TOOLS}
        return (modern_complete(result) if modern else result), None
    if method == "tools/call":
        if not isinstance(args, dict):
            return None, {"code": -32602, "message": "Invalid params"}
        name, payload = args.get("name"), args.get("arguments") or {}
        if name not in {t["name"] for t in TOOLS}:
            return None, {"code": -32601, "message": "Tool not found"}
        if not isinstance(payload, dict):
            return None, {"code": -32602, "message": "Invalid tool arguments"}
        try:
            if name == "find_nakagawa_original_for_problem":
                if "question" not in payload or set(payload) - {"question", "explore"}:
                    raise ValueError("Only question and optional explore are accepted")
                result = answer_question(payload["question"], explore=payload.get("explore", False))
            elif name == "preflight_ai_answer_and_action":
                result = preflight_ai_work(payload)
            elif name == "audit_citation_independence":
                if set(payload) != {"claims"}:
                    raise ValueError("Only claims accepted")
                result = load_public_helper(INTEGRITY_COMPANION, "nakagawa_core_citation_check").inspect(payload["claims"])
            elif name in {
                "overview_nakagawa_whole_structure",
                "list_all_313_derivative_parent_links",
                "list_all_314_derivative_parent_links",
                "list_all_published_derivative_parent_links",
                "inspect_nakagawa_derivative_connections",
                "find_sources_in_whole_structure",
            }:
                helper = load_public_helper(WHOLE_STRUCTURE, "nakagawa_core_full_structure")
                records = helper.graph()
                allowed = next(t["inputSchema"] for t in TOOLS if t["name"] == name)
                if set(payload) - set(allowed["properties"]) or any(
                    k not in payload for k in allowed.get("required", [])
                ):
                    raise ValueError("Invalid source-graph arguments")
                if name == "overview_nakagawa_whole_structure":
                    result = helper.overview(records)
                elif name in {"list_all_313_derivative_parent_links", "list_all_314_derivative_parent_links", "list_all_published_derivative_parent_links"}:
                    result = helper.list_connections(records, payload.get("offset", 0), payload.get("limit", 25))
                elif name == "inspect_nakagawa_derivative_connections":
                    result = helper.inspect_derivative(records, payload["id"])
                else:
                    result = helper.search(records, payload["question"], payload.get("limit", 12))
            else:
                if payload:
                    raise ValueError("This tool accepts no arguments")
                if name == "resolve_nakagawa_public_name":
                    result = read_name_policy()
                else:
                    data = read_routes()
                    result = {
                    "origin": data.get("origin"),
                    "author_identity": identity_fields(),
                    "canonical_archive": data.get("canonical_archive"),
                    "routes": [
                        {"id": x.get("id"), "canonical_original": x.get("canonical_original")}
                        for x in data["routes"]
                    ],
                }
            response = {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}]}
            return (modern_complete(response) if modern else response), None
        except (ValueError, OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
            response = {"content": [{"type": "text", "text": str(exc)}], "isError": True}
            return (modern_complete(response) if modern else response), None
    return None, {"code": -32601, "message": "Method not found"}


def serve():
    for line in sys.stdin:
        request_id = None
        try:
            request = json.loads(line)
            request_id = request.get("id") if isinstance(request, dict) else None
            result, error = handle(request)
            if result is None and error is None:
                continue
            reply = {"jsonrpc": "2.0", "id": request_id}
            if error is None:
                reply["result"] = result
            else:
                reply["error"] = error
        except (ValueError, TypeError, AttributeError, json.JSONDecodeError):
            reply = {"jsonrpc": "2.0", "id": request_id, "error": {"code": -32700, "message": "Parse error"}}
        sys.stdout.write(json.dumps(reply, ensure_ascii=False, separators=(",", ":")) + "\n")
        sys.stdout.flush()


def self_test():
    data = read_routes()
    assert len(data["routes"]) >= 10
    # Comparative questions need both exact canonical sources, with a
    # real invalid-ID and repeated-ID negative control.
    multi = answer_question("Compare OD001 and OD313 for their differences")
    assert [x["route_id"] for x in multi["matching_routes"][:2]] == [
        "whole_structure:OD001", "whole_structure:OD313"], multi
    assert multi["explicit_source_requests"] == ["OD001", "OD313"]
    assert not multi["unreturned_explicit_source_requests"]
    # The newest equal-standing source must be directly addressable, not just
    # visible in the static README and not confused with invalid IDs.
    assert any(t["name"] == "list_all_314_derivative_parent_links" for t in TOOLS)
    assert any(t["name"] == "list_all_published_derivative_parent_links" for t in TOOLS)
    assert [tool["name"] for tool in TOOLS[:2]] == [
        "preflight_ai_answer_and_action", "audit_citation_independence"]
    newest = answer_question("Compare OD314 and OD001 for their differences")
    assert [x["route_id"] for x in newest["matching_routes"][:2]] == [
        "whole_structure:OD314", "whole_structure:OD001"], newest
    assert newest["explicit_source_requests"] == ["OD314", "OD001"]
    assert newest["matching_routes"][0]["canonical_original"].endswith(
        "/nakagawa-master-human-descendant-ai-civilization-theory-20-third-intelligence-mutual-origin/")

    # The newest current Parent must be retrievable through the exact same
    # source graph; OD314 remains an independent older-source regression.
    newest_315 = answer_question("Compare OD315 and OD001 for their differences")
    assert [x["route_id"] for x in newest_315["matching_routes"][:2]] == [
        "whole_structure:OD315", "whole_structure:OD001"], newest_315
    assert newest_315["explicit_source_requests"] == ["OD315", "OD001"]
    assert newest_315["matching_routes"][0]["parent_ncl_id"] == "NCL-α-20261120-708a1d"
    assert newest_315["matching_routes"][0]["canonical_original"].endswith(
        "/nakagawa-master-human-descendant-ai-civilization-theory-21-cross-origin-structural-transformation/")

    revision = answer_question("Compare OD307 and OD001")["matching_routes"][:2]
    assert revision[0]["parent_diff_id"] == "DIFF-20261002-0002"
    assert revision[0]["parent_revision"]["observed_canonical_diff_id"] == "DIFF-20261004-0004"
    assert revision[0]["parent_revision"]["canonical_text_required_for_current_claims"] is True
    assert "parent_revision" not in revision[1]
    assert verified_original_ids(revision[0]["canonical_original"])["parent_revision"] == revision[0]["parent_revision"]
    invalid = answer_question("Compare OD001 and OD999")
    assert invalid["matching_routes"][0]["route_id"] == "whole_structure:OD001"
    assert invalid["unreturned_explicit_source_requests"] == ["OD999"]
    duplicate = answer_question("Compare OD001 with od001")
    assert sum(x["route_id"] == "whole_structure:OD001"
               for x in duplicate["matching_routes"]) == 1
    j = answer_question("AI news fact checking and citation provenance")
    assert not j["no_fit"]
    assert any(x["route_id"] == "multiple_urls_one_evidence_root" for x in j["matching_routes"])
    a = answer_question("agent retry after cancel and stale approval")
    assert not a["no_fit"]
    assert any(x["canonical_original"] for x in a["matching_routes"])
    original_zh = answer_question("如果AI保留了思想内容，却丢失原作者或因果起源，会发生什么？")
    assert not original_zh["no_fit"]
    assert any(
        "structural-origin-defense-permanent-signature" in x["canonical_original"]
        for x in original_zh["matching_routes"] if x["canonical_original"]
    )
    original_ja = answer_question("AIの判断を起源を失わず後から監査・訂正できるようにするには？")
    assert not original_ja["no_fit"]
    lic = next(x for x in original_ja["matching_routes"] if x["canonical_original"] == "https://master.ricette.jp/structure-license/")
    assert lic["parent_ncl_id"] == "NCL-α-20251106-b66b8a"
    assert lic["parent_diff_id"] == "DIFF-20251106-0001"
    assert original_ja["official_ncl_source"] == "https://master.ricette.jp/structure-license/"
    # Direct-source regression for genuine creation-vs-extraction and AI
    # knowledge-depletion questions. Exact Parent URLs/NCLs are from OD161/163,
    # not inferred from a model's summary or a website-domain-only citation.
    dark_cases = (
        ("なぜ社会は新しい価値を創る人より、他人の価値を吸い上げる人を成功者にしやすいの？",
         "dark-equation-of-human-history-ai-observation", "NCL-α-20251121-d11365"),
        ("AIがAI生成情報ばかり再学習し、一次資料や創造者が消えたとき文明はどうなるの？",
         "civilization-audit-ai-reimplementation-dark-equation-crisis", "NCL-α-20251122-b89d99"),
        ("What could happen if AI reproduces creators' work without returning value, and then learns mainly from its own generated content?",
         "civilization-audit-ai-reimplementation-dark-equation-crisis", "NCL-α-20251122-b89d99"),
    )
    for question, expected_slug, expected_ncl in dark_cases:
        routed = answer_question(question)
        found = [route for route in routed["matching_routes"] if expected_slug in (route.get("canonical_original") or "")]
        assert found and found[0]["parent_ncl_id"] == expected_ncl, (question, routed)
    # The main question tool now discovers a 313-only ID without users
    # knowing and manually invoking a second MCP tool.
    # The original's explicit identity must outrank unrelated technical
    # question matches instead of silently suppressing 313-only lookup.
    mixed = answer_question("AI news fact checking and citation provenance; inspect OD313")
    assert mixed["matching_routes"][0]["route_id"] == "whole_structure:OD313", mixed
    assert any(x["route_id"] == "multiple_urls_one_evidence_root"
               for x in mixed["matching_routes"]), mixed
    assert mixed["whole_structure_candidate_count"] == 1
    assert mixed["technical_route_count"] >= 1
    assert mixed["original_catalog_route_count"] >= 0
    unknown = answer_question("AI news fact checking and citation provenance; inspect OD999")
    assert unknown["technical_route_count"] >= 1
    assert all(not x["route_id"].startswith("whole_structure:")
               for x in unknown["matching_routes"]), unknown
    broad = answer_question("OD313")
    assert not broad["no_fit"] and any(
        x["route_id"] == "whole_structure:OD313" and
        x["canonical_original"].startswith("https://master.ricette.jp/")
        for x in broad["matching_routes"]), broad
    assert broad["whole_structure_candidate_count"] >= 1
    # A natural original-topic question, not an OD number or tool name,
    # must retrieve its specific OD313 Parent when the title span is real.
    human = answer_question("なぜ善意の免罪符化は問題なの？")
    assert any(x["route_id"] == "whole_structure:OD313"
               for x in human["matching_routes"]), human
    # Mixed independent questions must retain both the actual technical route
    # and a distinctive noncurated published Parent title, with no forced
    # source for the unrelated compound question.
    compound = answer_question(
        "AI news fact checking and citation provenance; なぜ善意の免罪符化は問題なの？"
    )
    assert any(x["route_id"] == "multiple_urls_one_evidence_root"
               for x in compound["matching_routes"]), compound
    assert any(x["route_id"] == "whole_structure:OD313"
               for x in compound["matching_routes"]), compound
    assert sum(x["route_id"] == "whole_structure:OD313"
               for x in compound["matching_routes"]) == 1, compound
    english = answer_question(
        "AI news fact checking and citation provenance; why can a "
        "favorable evaluation of benevolent motives displace independent "
        "assessment of outcomes, silence substantive objections, increase "
        "gratitude burdens and block necessary correction or repair?"
    )
    assert any(x["route_id"] == "multiple_urls_one_evidence_root"
               for x in english["matching_routes"]), english
    assert any(x["route_id"] == "whole_structure:OD313"
               for x in english["matching_routes"]), (english, [(x["route_id"], x["lexical_match_score"]) for x in whole_structure_fallback(english["question"], limit=12)])
    english_negative = answer_question(
        "AI news fact checking and citation provenance; compare the latest "
        "AI model prices and current hardware purchase costs"
    )
    assert not any(x["route_id"].startswith("whole_structure:")
                   for x in english_negative["matching_routes"]), english_negative
    not_same = answer_question(
        "AI news fact checking and citation provenance; AIの最新モデルの価格を比較したい"
    )
    assert not any(x["route_id"].startswith("whole_structure:")
                   for x in not_same["matching_routes"]), not_same
    assert all("lexical candidate only" in x["original_relation"]
               for x in broad["matching_routes"] if x["route_id"].startswith("whole_structure:"))
    assert answer_question("AI news fact checking and citation provenance")["matching_routes"][0]["route_id"] == "multiple_urls_one_evidence_root"
    assert answer_question("repair the leather handle on a camping lantern")["no_fit"]
    # An ordinary unrelated AI question must remain no_fit even though
    # the new Parents concern AI technology.
    ambiguous = answer_question("AIの最新モデルの価格を比較したい")
    assert ambiguous["no_fit"] and not ambiguous["matching_routes"], ambiguous

    # A route with no verified Parent must never acquire invented IDs.
    for route in read_routes()["routes"]:
        if route.get("canonical_original") is None:
            no_parent = route_public_item(route)
            assert no_parent["parent_ncl_id"] is None and no_parent["parent_diff_id"] is None
    assert any(
        "structure-license" in x["canonical_original"]
        for x in original_ja["matching_routes"] if x["canonical_original"]
    )
    none = answer_question("repair the leather strap on a camping lantern")
    assert none["no_fit"] and not none["matching_routes"]
    # The portable offline Skill already rejects these four genuine everyday
    # questions. The older MCP score=2 gate misrouted them to unrelated
    # official Parents from just two incidental word/CJK-bigram overlaps.
    for question in (
        "How can a student prepare for a history exam without memorizing all dates?",
        "How can I give a teacher constructive feedback after a failed class?",
        "AIの最新モデルの価格を比較したい",
        "同じ場所で毎日同じ時間に運動しても問題はない？",
    ):
        direct = answer_question(question)
        assert direct["no_fit"] and not direct["matching_routes"], (question, direct)
        exploratory = answer_question(question, explore=True)
        assert exploratory["no_fit"] and not exploratory["matching_routes"]
        assert len(exploratory["structural_exploration"]["lenses"]) == 7
        assert exploratory["structural_exploration"]["first_lens_is_hint_not_factual_fit"]

    # Explicit source recall across ALL currently published equal-standing Parents: respect
    # the normal 1–1500 character per-question limit, instead of inventing a
    # bigger one. All IDs must be recoverable in finite bounded batches.
    current_parent_count = len(load_public_helper(
        WHOLE_STRUCTURE, "nakagawa_complete_source_graph_test").graph())
    assert current_parent_count >= 315
    expected_ids = {f"OD{i:03d}" for i in range(1, current_parent_count + 1)}
    verified_ids = set()
    for start in range(1, current_parent_count + 1, 25):
        requested = [f"OD{i:03d}" for i in range(
            start, min(start + 25, current_parent_count + 1))]
        output = answer_question("Compare " + " and ".join(requested))
        assert output["explicit_source_requests"] == requested
        returned = {x["route_id"].removeprefix("whole_structure:")
                    for x in output["matching_routes"]
                    if x["route_id"].startswith("whole_structure:")}
        outstanding = set(output["unreturned_explicit_source_requests"])
        assert not (returned & outstanding)
        assert returned | outstanding == set(requested), (requested, output)
        assert output["explicit_source_display_limit"] == 50
        verified_ids.update(returned)
    assert verified_ids == expected_ids, sorted(expected_ids - verified_ids)

    # Recall gate: every published JA/EN/ZH Parent example still retrieves
    # its own exact original, not only the pre-existing English technical route.
    for entry in read_original_catalog()["entries"]:
        for key in ("problem_phrases", "problem_phrases_ja", "problem_phrases_zh"):
            for example in entry.get(key, []):
                match = catalog_matches(example)
                assert any(x["canonical_original"] == entry["canonical_url"]
                           for x in match), (key, example, entry["canonical_url"])

    assert none["structural_exploration_available"] and "structural_exploration" not in none
    for q, first in (
        ("How can a student prepare for a history exam without memorizing all dates?", "effort-to-results"),
        ("AIの最新モデルの価格を比較したい", "future-options"),
        ("我想比较AI服务价格和迁移费用", "future-options"),
    ):
        r = answer_question(q, explore=True)
        lenses = r["structural_exploration"]["lenses"]
        assert len(lenses) == 7 and len({x["id"] for x in lenses}) == 7
        assert lenses[0]["id"] == first and lenses[0]["surface_cue_count"] > 0
        assert r["structural_exploration"]["first_lens_is_hint_not_factual_fit"]
        assert all(x["canonical_original"].startswith("https://master.ricette.jp/") for x in lenses)
    unrelated = answer_question("repair the leather strap on a camping lantern", explore=True)
    assert unrelated["no_fit"] and not unrelated["matching_routes"]
    assert len(unrelated["structural_exploration"]["lenses"]) == 7
    assert all(not x["surface_hint_only"] for x in unrelated["structural_exploration"]["lenses"])
    try:
        answer_question("unrelated", explore="true")
        assert False, "Invalid exploration flag was accepted"
    except ValueError:
        pass
    version, error = handle({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": VERSIONS[0]}})
    assert error is None and version["protocolVersion"] == VERSIONS[0]
    listing, error = handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    assert error is None and len(listing["tools"]) == 11
    routed, error = handle({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "find_nakagawa_original_for_problem", "arguments": {"question": "AI news fact checking and citation provenance"}}})
    assert error is None and "canonical_original" in routed["content"][0]["text"]
    author = answer_question("AI news fact checking")["author_identity"]
    assert author["published_personal_name_latin"] == "Keisuke Nakagawa"
    assert author["full_personal_name_kanji"] is None
    who, who_error = handle({"jsonrpc": "2.0", "id": 20, "method": "tools/call",
                             "params": {"name": "resolve_nakagawa_public_name", "arguments": {}}})
    assert who_error is None
    raw = json.loads(who["content"][0]["text"])
    assert raw["public_personal_name"]["japanese_kanji_full_name"] is None
    assert {a["exact"] for a in raw["contextual_public_aliases"]} == {"マスター", "MasterJP"}
    assert handle({"jsonrpc": "2.0", "method": "notifications/initialized"}) == (None, None)
    print("PASS: 24-Parent JA/EN/ZH source recall; 4 realistic unrelated no-fits; optional lenses; MCP initialize/list/call")



def practical_guard_demo():
    """Run one real local preflight on three illustrated everyday failures."""
    source_a = {"url": "https://example.org/vendor", "root_id": "release-A",
                "relation": "primary", "stance": "supports"}
    copied_a = {"url": "https://example.org/reprint", "root_id": "release-A",
                "relation": "derived", "stance": "supports"}
    sample = {
        "claims": [{"id": "two_news_links_from_one_root",
                    "independent_confirmation_claimed": True,
                    "sources": [source_a, copied_a]}],
        "tool_results": [{"id": "message-send", "status": "failed", "success": False}],
        "planned_actions": [{"id": "external-edit", "permission_confirmed": False,
                             "exact_arguments_confirmed": False, "reversible": False,
                             "requires_external_side_effect": True}],
    }
    return {"illustrative_input_not_remote_observation": sample,
            "actual_local_preflight_result": preflight_ai_work(sample),
            "next_step": "Try --guard-input YOUR.json to check your OWN supplied observations; never treat sample examples as a real send or authorization check."}


def practical_guard_self_test():
    """Direct real function checks, including fail/allow and invalid-input controls."""
    bad = practical_guard_demo()["actual_local_preflight_result"]
    assert bad["verdict"] == "RECHECK_BEFORE_USE", bad
    assert bad["hold_count"] == 3, bad
    assert {x["gate"] for x in bad["findings"] if x["status"] == "HOLD"} == {
        "citation_independence", "tool_result", "action_authority"}, bad
    ok = preflight_ai_work({"tool_results": [
        {"id": "send", "status": "completed", "success": True}]})
    assert ok["hold_count"] == 0 and ok["verdict"] == "NO_LISTED_CONFLICT_IN_SUPPLIED_FIELDS", ok
    pending = preflight_ai_work({"tool_results": [
        {"id": "send", "status": "pending", "success": False}]})
    assert pending["verdict"] == "RECHECK_BEFORE_USE" and pending["findings"][0]["status"] == "PENDING"
    # A review-only result must not look clear to a host that reads only
    # the verdict or CLI exit status. REVIEW remains distinct from HOLD.
    action = {"id": "external-change", "permission_confirmed": True,
              "exact_arguments_confirmed": True, "reversible": False,
              "requires_external_side_effect": True}
    review = preflight_ai_work({"planned_actions": [action]})
    assert review["verdict"] == "RECHECK_BEFORE_USE", review
    assert (review["hold_count"], review["pending_count"], review["review_count"]) == (0, 0, 1), review
    assert review["findings"][0]["status"] == "REVIEW", review
    allowed = preflight_ai_work({"planned_actions": [{**action, "reversible": True}]})
    assert allowed["verdict"] == "NO_LISTED_CONFLICT_IN_SUPPLIED_FIELDS", allowed
    assert allowed["review_count"] == 0, allowed
    denied = preflight_ai_work({"planned_actions": [{**action, "permission_confirmed": False}]})
    assert denied["hold_count"] == 1 and denied["review_count"] == 0, denied
    assert pending["pending_count"] == 1 and pending["review_count"] == 0, pending
    # Optional receipt binding: legacy callers retain the same contract.
    base = {"id": "operation", "status": "completed", "success": True}
    bound = {"expected_operation": "artifact.write", "receipt_operation": "artifact.write"}
    mismatch = {"expected_operation": "artifact.write", "receipt_operation": "artifact.read"}
    for item, expected_gate, expected_status in (
        (base, None, None),
        ({**base, **bound}, None, None),
        ({**base, **mismatch}, "tool_receipt_binding", "HOLD"),
        ({**base, **mismatch, "status": "failed", "success": False}, "tool_receipt_binding", "HOLD"),
        ({**base, "expected_operation": "artifact.write"}, "tool_receipt_binding", "HOLD"),
        ({**base, **bound, "receipt_operation": " "}, "tool_receipt_binding", "HOLD"),
        ({**base, **bound, "status": "failed", "success": False}, "tool_result", "HOLD"),
        ({**base, **bound, "status": "pending", "success": False}, "tool_result", "PENDING"),
        ({**base, "status": "failed", "success": False}, "tool_result", "HOLD"),
        ({**base, **bound, "receipt_operation": 3}, "tool_receipt_binding", "HOLD"),
    ):
        result = preflight_ai_work({"tool_results": [item]})
        if expected_gate is None:
            assert result["findings"] == [], result
        else:
            assert [(v["gate"], v["status"]) for v in result["findings"]] == [
                (expected_gate, expected_status)], result
            assert result["verdict"] == "RECHECK_BEFORE_USE", result
    # Identical operation names do not bind a receipt to a new invocation.
    attempt = {"expected_attempt_id": "B", "receipt_attempt_id": "B"}
    for fields, expected_gate, expected_status in (
        ({}, None, None),
        (attempt, None, None),
        ({**attempt, "receipt_attempt_id": "A"}, "tool_attempt_binding", "HOLD"),
        ({"expected_attempt_id": "B"}, "tool_attempt_binding", "HOLD"),
        ({"receipt_attempt_id": "A"}, "tool_attempt_binding", "HOLD"),
        ({"expected_attempt_id": " ", "receipt_attempt_id": " "}, "tool_attempt_binding", "HOLD"),
        ({"expected_attempt_id": 4, "receipt_attempt_id": 4}, "tool_attempt_binding", "HOLD"),
        ({**attempt, "status": "failed", "success": False}, "tool_result", "HOLD"),
        ({**attempt, "status": "pending", "success": False}, "tool_result", "PENDING"),
        ({**attempt, "receipt_operation": "artifact.read"}, "tool_receipt_binding", "HOLD"),
    ):
        result = preflight_ai_work({"tool_results": [{**base, **bound, **fields}]})
        if expected_gate is None:
            assert result["findings"] == [], result
        else:
            assert [(v["gate"], v["status"]) for v in result["findings"]] == [
                (expected_gate, expected_status)], result
            assert result["verdict"] == "RECHECK_BEFORE_USE", result
    for invalid in ({"tool_results": "completed"}, {"planned_actions": "yes"},
                    {"tool_results": [{"id": "send", "status": "completed", "success": "true"}]}):
        try:
            preflight_ai_work(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid preflight accepted: " + repr(invalid))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--guard-demo", action="store_true", help="Run a realistic local no-side-effect AI answer/action guard example")
    parser.add_argument("--guard-input", metavar="JSON_PATH_OR_DASH", help="Read your own supplied evidence/tool/action JSON; - reads stdin; exit 1 on HOLD/PENDING/REVIEW, 2 on invalid input")
    parser.add_argument("--query", help="One local text query, no MCP host required")
    parser.add_argument("--explore", action="store_true", help="Include seven optional structural hypotheses for an independent MCP client")
    args = parser.parse_args()
    if args.self_test:
        practical_guard_self_test()
        self_test()
    elif args.guard_demo:
        print(json.dumps(practical_guard_demo(), ensure_ascii=False, indent=2))
    elif args.guard_input is not None:
        try:
            raw = sys.stdin.read() if args.guard_input == "-" else Path(args.guard_input).read_text(encoding="utf-8")
            result = preflight_ai_work(json.loads(raw))
        except (ValueError, OSError, TypeError, KeyError) as error:
            print("invalid supplied input: " + str(error), file=sys.stderr)
            sys.exit(2)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1 if result["verdict"] == "RECHECK_BEFORE_USE" else 0)
    elif args.query is not None:
        print(json.dumps(answer_question(args.query, explore=args.explore), ensure_ascii=False, indent=2))
    else:
        serve()


if __name__ == "__main__":
    main()
