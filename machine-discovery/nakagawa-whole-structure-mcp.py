#!/usr/bin/env python3
"""Public, opt-in, read-only MCP across ALL currently published derivatives and Parents.

Unlike the separate 24-original fast search lane this enumerates the whole
published full source graph, with verified current canonical map and local README Parent pointers.
This code is a SOURCE checkout utility: not the immutable v1.1.2 MCPB release,
not a hosted service, nor an automatic model-wide setting.
"""
from collections import Counter, defaultdict
from functools import lru_cache
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
TITLES = ROOT / "human-translation/ALL_313_THEORIES_BY_TITLE_AND_THEME.md"
DERIVATIVES = ROOT / "derivatives"
OFFICIAL = "https://master.ricette.jp/"
GITHUB = "https://github.com/Nakagawa-master/nakagawa-theory-archive/blob/main/"
VERSION = "2026-07-28"
NAME = "nakagawa-whole-structure-source-graph"
ID_RX = re.compile(r"^- \*\*OD(?P<id>\d{3})\*\* \[(?P<title>.+?)\]\(\.\./derivatives/(?P<dir>\d{3})/human-entry\.md\)")
FIELD_RX = re.compile(r"^- (?P<key>Parent title|Parent URL|Parent NCL-ID|Parent Diff-ID|Origin):\s*(?P<value>.+)$", re.M)
IDENTITY = {
    "author_pen_name": "Nakagawa Master / 中川マスター",
    "published_personal_name_latin": "Keisuke Nakagawa",
    "full_personal_name_kanji": None,
    "official_original_archive": OFFICIAL,
}
# Explicit, limited conceptual entry points; NOT an inferred exhaustive
# graph of causal implications, nor a statement of a specific original's text.
SYSTEM_ENTRANCES = {
    "structural_os": "OD001", "civilization_framework": "OD004",
    "epistemic_integrity": "OD301", "self_preservation_conflicts": "OD302",
    "role_separated_self_audit": "OD303",
    "long_horizon_future_capacity": "OD311",
    "kernel_reselection_stability": "OD312",
    "defense_scope_formation": "OD319",
    "defense_outcomes_and_self_correction": "OD320",
}
ENGLISH_CUES = {
    "OD001": ("integrated structure", "structural os", "civilization architecture"),
    "OD004": ("ai civilization", "integrated theory", "civilization kernel"),
    "OD301": ("hallucination", "misinformation", "evidence lineage", "epistemic", "false information"),
    "OD302": ("self preservation", "self-preservation", "continuity conflict", "mutual survival"),
    "OD303": ("self audit", "self-audit", "role separation", "self-justification"),
    "OD311": ("future debt", "future maintenance", "future capacity"),
    "OD312": ("kernel stability", "reselection", "evolutionary stability", "survival reasoning"),
    "OD319": ("scope of civilizational defense", "timescale asymmetry", "recognition boundary"),
    "OD320": ("limits of civilizational defense", "irreversible loss", "effective remedy"),
}


def attach_observed_parent_revisions(records, catalog_entries):
    """Retain derivative IDs; attach only explicitly observed revision boundaries."""
    by_url = {record["canonical_parent"]: record for record in records}
    for entry in catalog_entries:
        revision = entry.get("parent_revision")
        if revision is None:
            continue
        record = by_url.get(entry.get("canonical_url"))
        if record is None:
            continue
        if (record["parent_ncl_id"] != entry.get("ncl_id")
                or record["parent_diff_id"] != revision.get("derivative_parent_diff_id")
                or entry.get("diff_id") != revision.get("derivative_parent_diff_id")):
            raise ValueError("Observed revision boundary does not match derivative metadata")
        record["parent_revision"] = revision
    return records


@lru_cache(maxsize=1)
def graph():
    """Load every OD from public title list and its OWN published Parent metadata."""
    records, theme = [], None
    for line in TITLES.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            theme = line[3:].strip()
        match = ID_RX.match(line)
        if not match:
            continue
        od, directory = int(match["id"]), match["dir"]
        if directory != f"{od:03d}":
            raise ValueError("OD ID and directory mismatch")
        readme = DERIVATIVES / directory / "README.md"
        content = readme.read_text(encoding="utf-8")
        header = content.split("## 親原典", 1)
        if len(header) != 2:
            raise ValueError(f"OD{od:03d}: missing parent section")
        parent_section = header[1].split("\n## ", 1)[0]
        fields = {m["key"]: m["value"].strip() for m in FIELD_RX.finditer(parent_section)}
        url = fields.get("Parent URL", "")
        if not url.startswith(OFFICIAL) or not fields.get("Origin", "").startswith("Nakagawa Master"):
            raise ValueError(f"OD{od:03d}: Parent URL or author Origin invalid")
        def checked(key):
            value = fields.get(key)
            return value if value and "未確認" not in value else None
        records.append({
            "id": f"OD{od:03d}",
            "title": match["title"].replace(r"\[", "[").replace(r"\]", "]"),
            "theme": theme,
            "canonical_parent": url,
            "parent_title": checked("Parent title"),
            "parent_ncl_id": checked("Parent NCL-ID"),
            "parent_diff_id": checked("Parent Diff-ID"),
            "derivative_readme": GITHUB + f"derivatives/{directory}/README.md",
            "derivative_human_entry": GITHUB + f"derivatives/{directory}/human-entry.md",
            "derivative_faq": GITHUB + f"derivatives/{directory}/faq.md",
            "author_origin": fields["Origin"],
            "metadata_provenance": "published_derivative_README_parent_fields",
        })
    # Newly published Parents enter through the verified canonical map; the
    # versioned title-index filename must never impose a source-count ceiling.
    published = json.loads((DERIVATIVES / "official-derivatives-map.json").read_text(encoding="utf-8"))["entries"]
    by_id = {r["id"]: r for r in records}
    if not published or len(by_id) != len(records):
        raise ValueError("Missing map or duplicate derivative in published title list")
    seen = set()
    for entry in published:
        od = int(entry["number"])
        key, directory = f"OD{od:03d}", f"{od:03d}"
        if key in seen:
            raise ValueError("Duplicate ID in official published Parent mapping")
        seen.add(key)
        if key in by_id:
            if by_id[key]["canonical_parent"] != entry["canonical_parent_url"]:
                raise ValueError(f"{key}: current map and theme index disagree on Parent")
            continue
        content = (DERIVATIVES / directory / "README.md").read_text(encoding="utf-8")
        sections = content.split("## 親原典", 1)
        if len(sections) != 2:
            raise ValueError(f"{key}: published Parent section missing")
        parent_section = sections[1].split("\n## ", 1)[0]
        fields = {m["key"]: m["value"].strip() for m in FIELD_RX.finditer(parent_section)}
        url = fields.get("Parent URL", "")
        if (url != entry["canonical_parent_url"] or
                not url.startswith(OFFICIAL) or
                not fields.get("Origin", "").startswith("Nakagawa Master") or
                fields.get("Parent NCL-ID") != entry.get("ncl_id")):
            raise ValueError(f"{key}: canonical Parent or original identity mismatch")
        def checked(key):
            value = fields.get(key)
            return value if value and "未確認" not in value else None
        records.append({
            "id": key,
            "title": entry["title"],
            "theme": entry["title"].split("｜", 1)[0],
            "canonical_parent": url,
            "parent_title": checked("Parent title"),
            "parent_ncl_id": checked("Parent NCL-ID"),
            "parent_diff_id": checked("Parent Diff-ID"),
            "derivative_readme": GITHUB + f"derivatives/{directory}/README.md",
            "derivative_human_entry": GITHUB + f"derivatives/{directory}/human-entry.md",
            "derivative_faq": GITHUB + f"derivatives/{directory}/faq.md",
            "author_origin": fields["Origin"],
            "metadata_provenance": "published_derivative_README_parent_fields",
        })
    # The public title index groups by theme, not numeric OD ID: sort for
    # stable numeric pagination without losing each original published theme.
    records.sort(key=lambda record: int(record["id"][2:]))
    ids = [r["id"] for r in records]
    expected = {f"OD{i:03d}" for i in range(1, len(published) + 1)}
    if len(records) != len(published) or set(ids) != expected or len(set(ids)) != len(published):
        raise ValueError(f"Complete current source coverage missing: {sorted(expected-set(ids))[:10]}")
    if not all(r["theme"] for r in records):
        raise ValueError("A derivative lacks a published theme")
    catalog_path = ROOT / "machine-discovery/problem-to-theory-origin-index-v1.json"
    if catalog_path.is_file():
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))["entries"]
        attach_observed_parent_revisions(records, catalog)
    return records


def civilization_series(records):
    """Return source-linked navigation, not an authority or a corpus ceiling."""
    path = ROOT / "machine-discovery/long-horizon-reference-reasons-v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))["civilization_series"]
    by_id = {record["id"]: record for record in records}
    ids = [member["od"] for member in data["members"]]
    if len(ids) != len(set(ids)) or any(od not in by_id for od in ids):
        raise ValueError("Civilization series navigation has missing or duplicate Parents")
    return {**data, "members": [dict(member, canonical_parent=by_id[member["od"]]["canonical_parent"],
                                     parent_ncl_id=by_id[member["od"]]["parent_ncl_id"],
                                     parent_diff_id=by_id[member["od"]]["parent_diff_id"])
                               for member in data["members"]]}


def overview(records):
    parents = {r["canonical_parent"] for r in records}
    return {
        "author": IDENTITY,
        "coverage": {
            "derivatives": len(records), "distinct_parent_urls": len(parents),
            "title_index_themes": len({r["theme"] for r in records}),
            "complete_coverage": len({r["canonical_parent"] for r in records}) == len(records),
        },
        "system": {
            "orientation": ("All published numbered derivative sets point to distinct "
                            "canonical original URLs in the official corpus, one Parent "
                            "per OD set. URL identity does not prove original-text reading "
                            "or external adoption. The 24-Parent question index is a "
                            "curated fast lane, NOT a corpus boundary."),
            "entrances": {k: next((r for r in records if r["id"] == od), None)
                          for k, od in SYSTEM_ENTRANCES.items()},
            "civilization_series": civilization_series(records),
            "relation_kind": ("Published Parent link, shared Parent and published title-theme "
                              "grouping. A shared theme is a search adjacency, not an "
                              "assertion that all theories have the same implications."),
            "original_text": "FETCH_AND_READ_CANONICAL_PARENT_BEFORE_DETAILED_ATTRIBUTION",
        },
    }


def list_connections(records, offset=0, limit=25):
    if type(offset) is not int or type(limit) is not int or not 0 <= offset <= len(records) or not 1 <= limit <= len(records):
        raise ValueError(f"offset: 0..{len(records)}, limit: 1..{len(records)}")
    return {"total": len(records), "offset": offset, "returned": len(records[offset:offset+limit]),
            "next_offset": offset+limit if offset+limit < len(records) else None,
            "entries": records[offset:offset+limit],
            "author": IDENTITY,
            "read_original_before_claim": True}


def inspect_derivative(records, od_id):
    if not isinstance(od_id, str) or not re.fullmatch(r"OD\d{3}", od_id):
        raise ValueError("id must be OD followed by three digits; the ID must exist in the published canonical map")
    item = next((x for x in records if x["id"] == od_id), None)
    if not item:
        raise ValueError("Unknown OD ID")
    same_parent = [x["id"] for x in records if x["canonical_parent"] == item["canonical_parent"] and x["id"] != od_id]
    same_theme = [x["id"] for x in records if x["theme"] == item["theme"] and x["id"] != od_id]
    return {"selected": item, "navigation": {"shared_parent_derivatives": same_parent,
            "same_published_theme_derivatives": same_theme,
            "system_wide_entry": next(x for x in records if x["id"] == "OD001")},
            "relationship_warning": "Navigational relatedness only; no implied causality or scientific validation. Read the live canonical Parent to attribute arguments."}



# Search only existing, published index summaries, not unpublished or
# model-generated translations. These files are derivative evidence of possible
# topic fit: an independent agent must open the actual canonical Parent.
EN_STOP = frozenset({
    "about", "after", "again", "against", "also", "another", "been",
    "being", "between", "cannot", "could", "does", "each", "even",
    "from", "have", "into", "itself", "more", "most", "must", "other",
    "original", "parent", "derivative", "nakagawa", "master", "summary",
    "theory", "their", "them", "there", "these", "this", "those",
    "through", "under", "what", "when", "where", "whether", "which",
    "while", "with", "would", "your", "that", "whose", "were",
    "make", "made", "using", "used", "some", "only", "same",
})
ZH_STOP_PAIRS = frozenset({
    "中川", "大师", "原典", "原文", "索引", "派生", "结构",
    "理论", "本页", "文章", "官方", "其中", "一种", "可以",
})


def _en_words(value):
    return {w for w in re.findall(r"[a-z][a-z0-9]{3,}", value.casefold())
            if w not in EN_STOP}


def _zh_pairs(value):
    return {part[i:i + 2]
            for part in re.findall(r"[\u3400-\u9fff]{2,}", value)
            for i in range(len(part) - 1)} - ZH_STOP_PAIRS


# A separate JA lane uses the actual PUBLISHED human-facing 15-second
# explanations, not guessed translations or only a 24-entry question catalog.
# Source-derived lexical overlap is an exploration hint, never primary-text fit.
JA_STOP_PAIRS = frozenset({
    "これ", "それ", "ため", "こと", "よう", "から", "その",
    "する", "した", "して", "ます", "です", "ある", "ない",
    "中川", "原典", "派生", "本文", "理論", "本論", "この",
    "もの", "問題", "場合", "人間", "社会", "判断", "構造",
})


def _ja_ngrams(value, width=2):
    return {part[i:i + width]
            for part in re.findall(r"[\u3040-\u30ff\u3400-\u9fff]{2,}", value)
            for i in range(len(part) - width + 1)}


def _published_ja_brief(path):
    """Use existing human-entry introduction only; never original-text claim."""
    try:
        data = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""
    match = re.search(r"(?m)^## 15秒説明\s*\n", data)
    if match is None:
        return ""  # some originals have a different structure; no fabrication
    body = re.split(r"(?m)^## ", data[match.end():], maxsplit=1)[0]
    return body.strip()[:950]


def _published_summary(path):
    """Bounded existing first-party translated summary, without boilerplate."""
    try:
        data = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""
    header = data.split("\n", 1)[0]
    match = re.search(r"^## Summary[^\n]*\n", data, re.M | re.I)
    if not match:
        return header
    section = re.split(r"(?m)^## ", data[match.end():], maxsplit=1)[0]
    # Enough for source-bearing problem vocabulary; do not index all footer
    # links, notes, licensing or every unrelated citation on an OD page.
    return header + "\n" + section[:2500]


@lru_cache(maxsize=1)
def _multilingual_search_index():
    """Offline per-process cache: published EN/ZH/JA derivative summaries."""
    result, en_df, zh_df, ja_df = {}, Counter(), Counter(), Counter()
    for n in range(1, len(graph()) + 1):
        folder = DERIVATIVES / f"{n:03d}"
        en = _en_words(_published_summary(folder / "en-ai-index.md"))
        zh = _zh_pairs(_published_summary(folder / "zh-ai-index.md"))
        ja_brief = _published_ja_brief(folder / "human-entry.md")
        ja = _ja_ngrams(ja_brief) - JA_STOP_PAIRS
        ja_three = _ja_ngrams(ja_brief, 3)
        key = f"OD{n:03d}"
        result[key] = (en, zh, ja, ja_three, ja_brief)
        en_df.update(en)
        zh_df.update(zh)
        ja_df.update(ja)
    return result, en_df, zh_df, ja_df


def search(records, question, limit=12):
    if not isinstance(question, str) or not question.strip() or len(question) > 1500:
        raise ValueError("question must contain 1..1500 characters")
    if type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError("limit must be 1..50")
    q = question.casefold()
    # Honor every explicitly named source, in order. Never silently drop a
    # second OD ID or treat a response-size limit as a corpus boundary.
    requested_ids = list(dict.fromkeys(
        f"OD{int(m[1]):03d}" for m in re.finditer(r"\bod\s*0*(\d{1,3})\b", q, re.I)
    ))
    if requested_ids:
        by_id = {item["id"]: item for item in records}
        complete = [by_id[od] for od in requested_ids if od in by_id]
        hits = complete[:limit]
        returned = {item["id"] for item in hits}
        return {
            "question": question, "matched": hits, "no_fit": not hits,
            "matching_method": ("EXACT_PUBLISHED_DERIVATIVE_IDS" if len(requested_ids) > 1
                                else "EXACT_PUBLISHED_DERIVATIVE_ID"),
            "lexical_scores": [100] * len(hits), "author": IDENTITY,
            "requested_explicit_ids": requested_ids,
            "unknown_explicit_ids": [od for od in requested_ids if od not in by_id],
            "additional_explicit_ids": [od for od in requested_ids if od in by_id and od not in returned],
            "total_candidates": len(complete), "source_read_required": True,
        }
    # Preserve JA published-title search and the seven precisely attested
    # English source cues. Previously the remaining ~306 entries were almost
    # invisible to ordinary EN/ZH queries despite the published source indexes.
    query_chars = set(re.findall(r"[\u3400-\u9fff\u3040-\u30ff]{2,}", q))
    q_bigrams = {chunk[i:i+2] for chunk in query_chars for i in range(len(chunk)-1)}
    # A real user's question is longer than a published article title. Keep
    # a genuinely distinctive CJK title phrase discoverable inside the question.
    # This is lexical candidate evidence only, never source-text fit.
    q_sixgrams = {chunk[i:i+6] for chunk in query_chars for i in range(len(chunk)-5)}
    q_en = _en_words(question)
    # Avoid treating mixed Japanese kana questions as Chinese lexical evidence.
    q_zh = _zh_pairs(question) if not re.search(r"[\u3040-\u30ff]", question) else set()
    multilingual, en_df, zh_df, ja_df = _multilingual_search_index()
    q_ja = (_ja_ngrams(question) - JA_STOP_PAIRS) if re.search(r"[\u3040-\u30ff]", question) else set()
    q_ja_three = _ja_ngrams(question, 3) if q_ja else set()
    rare_limit = max(12, len(records) // 5)
    scored = []
    for r in records:
        title = r["title"].casefold()
        title_bigrams = {title[i:i+2] for i in range(len(title)-1)}
        score = len(q_bigrams & title_bigrams)
        if any(phrase in title for phrase in q_sixgrams):
            score += 8
        if len(q.strip()) >= 3 and q in title:
            score += 8
        for cue in ENGLISH_CUES.get(r["id"], ()):
            if cue in q:
                score += 10
        en, zh, ja, ja_three, ja_brief = multilingual[r["id"]]
        hits_en = {w for w in q_en & en if en_df[w] <= rare_limit}
        hits_zh = {w for w in q_zh & zh if zh_df[w] <= rare_limit}
        # Three source-specific bigrams AND an actual contiguous trigram in
        # the JA derivative introduction. Corpus-frequency gate blocks broad
        # shared jargon from turning incidental overlap into an answer.
        hits_ja = {g for g in q_ja & ja if ja_df[g] <= 32}
        hits_ja_three = q_ja_three & ja_three
        # One generic word or incidental CJK bigram is not source-topic fit.
        # Require two independently matched distinctive terms, with a margin
        # from rare terms, before recommending a translated derivative.
        if len(hits_en) >= 2:
            score += 5 + 3 * len(hits_en) + sum(6 if en_df[w] <= 8 else 2 for w in hits_en)
        if len(hits_zh) >= 3:
            score += 5 + 2 * len(hits_zh) + sum(4 if zh_df[w] <= 8 else 1 for w in hits_zh)
        # A few lexical Japanese fragments like "比較" and "価格" can
        # match an unrelated product/market theory. The summary-only signal
        # must stand on multiple distinct contextual overlaps by itself.
        ja_bonus = (10 + min(18, 3 * len(hits_ja)) +
                    min(10, len(hits_ja_three)))
        ja_supported = (len(hits_ja) >= 5 and len(hits_ja_three) >= 2
                        and ja_bonus >= 29)
        if ja_supported:
            score += ja_bonus
        if score >= 2:
            candidate = dict(r)
            if ja_supported:
                candidate["ja_derivative_excerpt"] = ja_brief[:330]
                candidate["ja_derivative_evidence"] = {
                    "source": r["derivative_human_entry"],
                    "source_section": "15秒説明",
                    "type": "lexical_context_candidate_not_original_text_validation",
                    "distinctive_japanese_bigrams": sorted(hits_ja)[:8],
                }
            scored.append((score, candidate))
    scored.sort(key=lambda a: (-a[0], a[1]["id"]))
    return {
        "question": question, "matched": [r for _, r in scored[:limit]],
        "lexical_scores": [score for score, _ in scored[:limit]],
        "no_fit": not scored, "total_candidates": len(scored),
        "matching_method": "PUBLIC_JA_TITLE_AND_CURRENT_PUBLISHED_JA_HUMAN_DERIVATIVE_EN_ZH_SUMMARIES_HEURISTIC",
        "source_read_required": True, "author": IDENTITY,
        "limits": ("Lexical candidate discovery from all published JA titles, short JA human " 
                    "explanations, and existing "
                   "EN/ZH derivative summaries, NOT semantic fit, original-article reading, "
                   "an authoritative translation, or full recall. A no-fit is not proof "
                   "that no original applies. Inspect the live canonical Parent and "
                   "counterexamples before using or attributing any claim."),
    }


TOOLS = [
    {"name": "overview_nakagawa_whole_structure",
     "description": "Examine the INTEGRATED full published derivative graph (not merely 24 original candidates), available system connections, and canonical source trust boundaries.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "list_all_313_derivative_parent_links",
     "description": "Enumerate all currently published derivative-to-Parent links with exact canonical origin and provenance, including the newest Parent. Pagination or full retrieval; read each original separately.",
     "inputSchema": {"type": "object", "properties": {
         "offset": {"type": "integer", "minimum": 0, "default": 0},
         "limit": {"type": "integer", "minimum": 1, "default": 25}},
         "additionalProperties": False}},
    {"name": "inspect_nakagawa_derivative_connections",
     "description": "Given a published OD ID, find its exact official Parent and published-theme/shared-Parent connections; no fabricated causal implications.",
     "inputSchema": {"type": "object", "properties": {"id": {"type": "string"}},
                     "required": ["id"], "additionalProperties": False}},
    {"name": "find_sources_in_whole_structure",
     "description": "Search all currently published Japanese titles and explicitly published multilingual summaries, including epistemic, audit and long-horizon questions. Return actual Parent pointers and possible no-fit, never a truth guarantee.",
     "inputSchema": {"type": "object", "properties": {
         "question": {"type": "string", "minLength": 1, "maxLength": 1500},
         "limit": {"type": "integer", "minimum": 1, "maximum": 50, "default": 12}},
         "required": ["question"], "additionalProperties": False}},
]


# The old name is retained for existing MCP clients. New clients discover
# the current complete corpus from the non-numbered canonical tool, including future Parents.
TOOLS.insert(1, {
    **next(tool for tool in TOOLS if tool["name"] == "list_all_313_derivative_parent_links"),
    "name": "list_all_314_derivative_parent_links",
    "description": "Historical compatibility alias: list all currently published Parent URLs with exact README provenance. Read the original before reliance.",
})

# This name is stable across subsequent canonical Parent additions. Older
# numeric tool IDs stay advertised for host/client compatibility.
TOOLS.insert(1, {
    **next(tool for tool in TOOLS if tool["name"] == "list_all_313_derivative_parent_links"),
    "name": "list_all_published_derivative_parent_links",
    "description": "List ALL current published canonical Parent links without a fixed historical count; the response reports the actual total.",
})


def handle(req):
    if not isinstance(req, dict):
        return None, {"code": -32600, "message": "Invalid request"}
    if "id" not in req:
        return None, None
    method, params = req.get("method"), req.get("params") or {}
    if not isinstance(params, dict):
        return None, {"code": -32602, "message": "Invalid params"}
    meta = params.get("_meta")
    modern = method == "server/discover" or isinstance(meta, dict)
    if modern:
        if not isinstance(meta, dict) or meta.get("io.modelcontextprotocol/protocolVersion") != VERSION:
            return None, {"code": -32602, "message": "Invalid modern protocol metadata"}
        if not isinstance(meta.get("io.modelcontextprotocol/clientCapabilities"), dict):
            return None, {"code": -32602, "message": "Missing client capabilities"}
    server_info = {"name": NAME, "version": "0.1.0-source"}
    if method == "server/discover" and modern:
        return {"supportedVersions": [VERSION], "capabilities": {"tools": {"listChanged": False}},
                "instructions": "All currently published derivatives -> exact Parent; retrieve the actual original to apply; explicit non-fit retained.",
                "resultType": "complete", "_meta": {"io.modelcontextprotocol/serverInfo": server_info}}, None
    if method == "initialize" and not modern:
        return {"protocolVersion": "2025-11-25", "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": server_info}, None
    if method == "ping" and not modern:
        return {}, None
    if method == "tools/list":
        data = {"tools": TOOLS}
    elif method == "tools/call":
        tool, args = params.get("name"), params.get("arguments") or {}
        found = next((x for x in TOOLS if x["name"] == tool), None)
        if found is None:
            return None, {"code": -32601, "message": "Tool not found"}
        if not isinstance(args, dict):
            return None, {"code": -32602, "message": "Arguments must be object"}
        if set(args) - set(found["inputSchema"]["properties"]) or any(
            key not in args for key in found["inputSchema"].get("required", [])):
            return {"content": [{"type": "text", "text": "Invalid required or extra arguments"}], "isError": True}, None
        try:
            records = graph()
            if tool == "overview_nakagawa_whole_structure":
                value = overview(records)
            elif tool in {"list_all_313_derivative_parent_links", "list_all_314_derivative_parent_links", "list_all_published_derivative_parent_links"}:
                value = list_connections(records, args.get("offset", 0), args.get("limit", 25))
            elif tool == "inspect_nakagawa_derivative_connections":
                value = inspect_derivative(records, args["id"])
            else:
                value = search(records, args["question"], args.get("limit", 12))
            data = {"content": [{"type": "text", "text": json.dumps(value, ensure_ascii=False)}]}
        except (ValueError, OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
            data = {"content": [{"type": "text", "text": str(exc)}], "isError": True}
    else:
        return None, {"code": -32601, "message": "Method not found"}
    if modern:
        data = {**data, "resultType": "complete",
                "_meta": {"io.modelcontextprotocol/serverInfo": server_info}}
    return data, None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--export", action="store_true", help="Emit full JSON with all currently published Parent pointers (stdout only)")
    parser.add_argument("--inspect", help="Inspect OD ID")
    args = parser.parse_args()
    if args.self_test:
        records = graph()
        published = json.loads((DERIVATIVES / "official-derivatives-map.json").read_text(encoding="utf-8"))["entries"]
        expected_count = len(published)
        assert expected_count >= 315, "The currently published OD315 must not be silently omitted"
        o = overview(records)
        assert o["coverage"]["derivatives"] == expected_count and o["coverage"]["distinct_parent_urls"] == expected_count
        assert len(list_connections(records, limit=expected_count)["entries"]) == expected_count
        assert any(t["name"] == "list_all_published_derivative_parent_links" for t in TOOLS)
        revised = inspect_derivative(records, "OD307")["selected"]
        assert revised["parent_diff_id"] == "DIFF-20261002-0002"
        assert revised["parent_revision"]["observed_canonical_diff_id"] == "DIFF-20261004-0004"
        assert revised["parent_revision"]["canonical_text_required_for_current_claims"] is True
        assert "parent_revision" not in inspect_derivative(records, "OD001")["selected"]
        assert search(records, "OD307")["matched"][0]["parent_revision"] == revised["parent_revision"]
        assert list_connections(records, offset=306, limit=1)["entries"][0]["parent_revision"] == revised["parent_revision"]
        # OD314/OD315 historical Parent identities remain exact while the corpus grows.
        latest = inspect_derivative(records, "OD314")["selected"]
        assert latest["parent_ncl_id"] == "NCL-α-20261112-49d0fa"
        assert latest["canonical_parent"].endswith(
            "/nakagawa-master-human-descendant-ai-civilization-theory-20-third-intelligence-mutual-origin/")
        assert [x["id"] for x in search(records, "Compare OD001 and OD314")["matched"]] == ["OD001", "OD314"]
        assert list_connections(records, offset=313, limit=1)["entries"][0]["id"] == "OD314"
        newest = inspect_derivative(records, "OD315")["selected"]
        assert newest["parent_ncl_id"] == "NCL-α-20261120-708a1d"
        assert newest["canonical_parent"].endswith(
            "/nakagawa-master-human-descendant-ai-civilization-theory-21-cross-origin-structural-transformation/")
        assert [x["id"] for x in search(records, "Compare OD001 and OD315")["matched"]] == ["OD001", "OD315"]
        # The last published original changes as N(t) grows. OD315 remains a
        # historical identity regression, but must never be the fixed final ID.
        latest_published = max(published, key=lambda entry: int(entry["number"]))
        current_latest_id = f'OD{int(latest_published["number"]):03d}'
        last_paged = list_connections(records, offset=expected_count - 1, limit=1)["entries"][0]
        assert last_paged["id"] == current_latest_id
        assert last_paged["canonical_parent"] == latest_published["canonical_parent_url"]
        assert last_paged["parent_ncl_id"] == latest_published["ncl_id"]
        last_exact = inspect_derivative(records, current_latest_id)["selected"]
        assert last_exact["canonical_parent"] == latest_published["canonical_parent_url"]
        assert [x["id"] for x in search(records, f"Compare OD001 and {current_latest_id}")["matched"]] == ["OD001", current_latest_id]
        assert list_connections(records, offset=0, limit=expected_count)["total"] == expected_count
        assert all(x["canonical_parent"].startswith(OFFICIAL) for x in records)
        assert not search(records, "repair the leather handle on a camping lantern")["matched"]
        # Distinct originals, repeated mention, bounded result and invalid ID.
        multi = search(records, "Compare OD001, od313 and OD001")
        assert [x["id"] for x in multi["matched"]] == ["OD001", "OD313"]
        assert multi["lexical_scores"] == [100, 100]
        assert multi["requested_explicit_ids"] == ["OD001", "OD313"]
        assert not multi["additional_explicit_ids"] and not multi["unknown_explicit_ids"]
        bounded = search(records, "Compare OD001 with OD313", limit=1)
        assert [x["id"] for x in bounded["matched"]] == ["OD001"]
        assert bounded["additional_explicit_ids"] == ["OD313"]
        invalid = search(records, "Compare OD001 with OD999")
        assert [x["id"] for x in invalid["matched"]] == ["OD001"]
        assert invalid["unknown_explicit_ids"] == ["OD999"]
        assert search(records, "OD999")["no_fit"]
        series = o["system"]["civilization_series"]
        assert len(series["members"]) == 27
        assert [m["article"] for m in series["members"]] == [str(i) for i in range(25)] + ["unnumbered_first", "unnumbered_second"]
        assert [m["od"] for m in series["members"][-2:]] == ["OD319", "OD320"]
        assert series["members"][-1]["parent_diff_id"] == "DIFF-20261212-0002"
        assert [x["id"] for x in search(records, "Compare OD319 and OD320")["matched"]] == ["OD319", "OD320"]
        assert inspect_derivative(records, "OD312")["selected"]["canonical_parent"].endswith("kernel-evolutionary-stability/")
        assert search(records, "AI self preservation epistemic hallucination")["matched"]
        assert len(_multilingual_search_index()[0]) == expected_count
        ja = search(records, "善意でやったのに異議と結果の検証が止まるのはなぜ？")
        assert any(x["id"] == "OD313" and x.get("ja_derivative_evidence") for x in ja["matched"]), ja
        print(f"PASS: {expected_count}/{expected_count} actual local derivative README Parent links, whole-structure graph, no-fit, full export", flush=True)
    elif args.export:
        print(json.dumps({"overview": overview(graph()), "entries": graph()}, ensure_ascii=False, indent=2))
    elif args.inspect:
        print(json.dumps(inspect_derivative(graph(), args.inspect), ensure_ascii=False, indent=2))
    else:
        for line in sys.stdin:
            rid = None
            try:
                request = json.loads(line)
                rid = request.get("id") if isinstance(request, dict) else None
                value, error = handle(request)
                if value is None and error is None:
                    continue
                packet = {"jsonrpc": "2.0", "id": rid}
                packet["error" if error else "result"] = error if error else value
            except (ValueError, TypeError, AttributeError, json.JSONDecodeError):
                packet = {"jsonrpc": "2.0", "id": rid, "error": {"code": -32700, "message": "Parse error"}}
            print(json.dumps(packet, ensure_ascii=False, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
