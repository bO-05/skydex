#!/usr/bin/env python3
"""Unified Astronomy Thesaurus (UAT) vocabulary lookup and advisory validator.

Loads the compact official UAT 6.0.0 concept table from `scripts/uat_vocab.json`
and resolves author-supplied `uat:` frontmatter entries (concept names, official
alt-labels, numeric IDs, or astrothesaurus.org URIs) into canonical UAT concepts.
"""

from __future__ import annotations

import difflib
import json
import pathlib
import re
from functools import lru_cache
from typing import Any

VOCAB_PATH = pathlib.Path(__file__).resolve().parent / "uat_vocab.json"
UAT_URI_PREFIX = "http://astrothesaurus.org/uat/"

_ID_ONLY_RE = re.compile(r"^(?:(?:https?://)?astrothesaurus\.org/uat/|uat:|#)?(\d+)$", re.I)
_TRAILING_ID_RE = re.compile(r"\(\s*(?:uat:|#)?(\d+)\s*\)\s*$", re.I)


def _norm_label(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower().replace("–", "-").replace("—", "-"))


@lru_cache(maxsize=1)
def load_vocab() -> dict[str, Any]:
    raw = json.loads(VOCAB_PATH.read_text(encoding="utf-8"))
    concepts_raw: dict[str, list[Any]] = raw.get("concepts") or {}

    by_id: dict[int, dict[str, Any]] = {}
    by_name: dict[str, int] = {}
    by_alt: dict[str, int] = {}

    for k, row in concepts_raw.items():
        cid = int(k)
        name = str(row[0])
        broader = [int(b) for b in (row[1] if len(row) > 1 and isinstance(row[1], list) else [])]
        alts = [str(a) for a in (row[2] if len(row) > 2 and isinstance(row[2], list) else [])]
        by_id[cid] = {
            "id": cid,
            "name": name,
            "uri": f"{UAT_URI_PREFIX}{cid}",
            "broader": broader,
            "alt_names": alts,
        }
        by_name[_norm_label(name)] = cid
        for alt in alts:
            n_alt = _norm_label(alt)
            if n_alt not in by_name and n_alt not in by_alt:
                by_alt[n_alt] = cid

    return {
        "version": raw.get("version", "6.0.0"),
        "by_id": by_id,
        "by_name": by_name,
        "by_alt": by_alt,
        "all_labels": list(by_name.keys()),
    }


def resolve_uat_entry(raw: Any) -> tuple[dict[str, Any] | None, str | None]:
    """Resolve a single raw UAT item.

    Returns (concept_dict_or_None, note_or_None).
    `note` is set if resolved via an official alt-label (suggesting preferred label).
    """
    vocab = load_vocab()
    by_id: dict[int, dict[str, Any]] = vocab["by_id"]
    by_name: dict[str, int] = vocab["by_name"]
    by_alt: dict[str, int] = vocab["by_alt"]

    if isinstance(raw, dict):
        if raw.get("id") is not None:
            raw_val: Any = raw.get("id")
        elif raw.get("uri") is not None:
            raw_val = raw.get("uri")
        else:
            raw_val = raw.get("name") or raw.get("label") or ""
    else:
        raw_val = raw

    if isinstance(raw_val, bool):
        return None, None
    if isinstance(raw_val, int):
        return by_id.get(raw_val), None

    text = str(raw_val or "").strip()
    if not text:
        return None, None

    # 1. Exact ID / URI / uat:ID
    m = _ID_ONLY_RE.match(text)
    if m:
        cid = int(m.group(1))
        return by_id.get(cid), None

    # 2. Trailing parenthesized ID like "Rapidly oscillating Ap stars (1349)"
    m2 = _TRAILING_ID_RE.search(text)
    if m2:
        cid = int(m2.group(1))
        concept = by_id.get(cid)
        if concept is not None:
            return concept, None

    norm = _norm_label(text)
    # 3. Exact canonical name
    if norm in by_name:
        return by_id[by_name[norm]], None

    # 4. Official UAT alt-label
    if norm in by_alt:
        concept = by_id[by_alt[norm]]
        return concept, f"`{text}` -> preferred `{concept['name']}` ({concept['id']})"

    # 5. Try replacing hyphens/underscores with spaces for slug-style input
    spaced = _norm_label(re.sub(r"[_-]+", " ", text))
    if spaced in by_name:
        return by_id[by_name[spaced]], None
    if spaced in by_alt:
        concept = by_id[by_alt[spaced]]
        return concept, f"`{text}` -> preferred `{concept['name']}` ({concept['id']})"

    return None, None


def suggest_uat_names(raw_text: str, limit: int = 3) -> list[str]:
    vocab = load_vocab()
    norm = _norm_label(re.sub(r"[_-]+", " ", str(raw_text or "")))
    if not norm:
        return []
    matches = difflib.get_close_matches(norm, vocab["all_labels"], n=limit, cutoff=0.6)
    by_name = vocab["by_name"]
    by_id = vocab["by_id"]
    out: list[str] = []
    for m in matches:
        c = by_id[by_name[m]]
        out.append(f"`{c['name']}` ({c['id']})")
    return out


def validate_uat_field(meta: dict[str, Any]) -> tuple[str, str, str]:
    """Validate optional `uat:` (or `uat_concepts:`) frontmatter field.

    Always returns an advisory/clear/warn table row `(check_name, status, detail)`
    and never raises hard errors so legacy and new submissions stay unblocked.
    """
    raw = meta.get("uat")
    if raw is None:
        raw = meta.get("uat_concepts")

    if raw is None or raw == [] or (isinstance(raw, str) and not raw.strip()):
        return (
            "UAT topics",
            "ADVISORY",
            "no `uat:` concepts listed — consider adding 1–4 Unified Astronomy Thesaurus terms (https://vocabs.ardc.edu.au/viewById/119)",
        )

    items: list[Any]
    if isinstance(raw, list):
        items = raw
    elif isinstance(raw, (str, int, dict)):
        items = [raw]
    else:
        return (
            "UAT topics",
            "WARN",
            "`uat:` should be a YAML list of Unified Astronomy Thesaurus concept names or IDs",
        )

    resolved: list[dict[str, Any]] = []
    seen_ids: set[int] = set()
    alt_notes: list[str] = []
    unrecognized: list[str] = []

    for item in items:
        concept, note = resolve_uat_entry(item)
        if concept is None:
            label = str(item).strip()
            sugg = suggest_uat_names(label)
            if sugg:
                unrecognized.append(f"`{label}` (did you mean {', '.join(sugg)}?)")
            else:
                unrecognized.append(f"`{label}`")
            continue
        if concept["id"] not in seen_ids:
            seen_ids.add(concept["id"])
            resolved.append(concept)
        if note:
            alt_notes.append(note)

    if unrecognized:
        parts = [f"unrecognized UAT term(s): {'; '.join(unrecognized)}"]
        if resolved:
            ok_str = ", ".join(f"`{c['name']}` ({c['id']})" for c in resolved)
            parts.append(f"recognized: {ok_str}")
        return ("UAT topics", "WARN", " · ".join(parts))

    if not resolved:
        return (
            "UAT topics",
            "ADVISORY",
            "empty `uat:` list — consider adding 1–4 Unified Astronomy Thesaurus terms",
        )

    summary = ", ".join(f"`{c['name']}` ({c['id']})" for c in resolved)
    if alt_notes:
        return ("UAT topics", "CLEAR", f"{summary} · normalized alt-label(s): {'; '.join(alt_notes)}")
    return ("UAT topics", "CLEAR", summary)
