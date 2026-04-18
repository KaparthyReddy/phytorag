"""
advisor.py — Structured advisory generation from retrieved context.

Takes a farmer query + retrieved knowledge entries and generates
a structured, field-actionable advisory report. No LLM API required —
the generation is template-driven with semantic content from retrieval.
"""

from datetime import date


SEVERITY_KEYWORDS = {
    "critical": ["70%", "50%", "severe", "catastrophic", "emergency", "immediate"],
    "high":     ["30%", "20%", "significant", "rapid", "spreading", "outbreak"],
    "moderate": ["10%", "economic threshold", "monitor", "risk", "developing"],
    "low":      ["minor", "rare", "unlikely", "low risk", "preventive"],
}


def _infer_severity(text: str) -> str:
    text_lower = text.lower()
    for level, keywords in SEVERITY_KEYWORDS.items():
        if any(k in text_lower for k in keywords):
            return level
    return "moderate"


def _extract_actions(entries: list[dict]) -> list[str]:
    """Pull action sentences from entry content."""
    actions = []
    for r in entries:
        content = r["entry"]["content"]
        sentences = [s.strip() for s in content.replace("\n", " ").split(". ") if s.strip()]
        for s in sentences:
            low = s.lower()
            if any(kw in low for kw in ["apply", "use", "plant", "avoid", "monitor",
                                         "reduce", "increase", "install", "rotate",
                                         "treat", "sample", "irrigate", "terminate"]):
                if len(s) > 40:
                    actions.append(s.rstrip("."))
    return actions[:8]


def generate_advisory(query: str, results: list[dict]) -> str:
    if not results:
        return "No relevant agronomic knowledge found for your query."

    top        = results[0]["entry"]
    all_entries = [r["entry"] for r in results]
    all_tags   = list({tag for e in all_entries for tag in e["tags"]})
    actions    = _extract_actions(results)
    severity   = _infer_severity(" ".join(r["entry"]["content"] for r in results))

    SEVERITY_ICON = {
        "critical": "🔴 CRITICAL",
        "high":     "🟠 HIGH",
        "moderate": "🟡 MODERATE",
        "low":      "🟢 LOW",
    }

    crops_mentioned = list({e["crop"] for e in all_entries if e["crop"] != "all"})
    topics_mentioned = list({e["topic"] for e in all_entries})

    lines = [
        "━" * 62,
        f"  PHYTORAG PRECISION ADVISORY REPORT",
        f"  Date: {date.today().isoformat()}",
        "━" * 62,
        "",
        f"  QUERY : {query}",
        f"  RISK  : {SEVERITY_ICON.get(severity, severity.upper())}",
        f"  CROPS : {', '.join(crops_mentioned) if crops_mentioned else 'General'}",
        f"  TOPICS: {', '.join(t.replace('_', ' ').title() for t in topics_mentioned)}",
        "",
        "─" * 62,
        "  PRIMARY FINDING",
        "─" * 62,
        f"  {top['title']}",
        "",
    ]

    # Wrap content at ~60 chars
    words = top["content"].split()
    line  = "  "
    for w in words:
        if len(line) + len(w) + 1 > 64:
            lines.append(line)
            line = "  " + w + " "
        else:
            line += w + " "
    if line.strip():
        lines.append(line)

    lines += [
        "",
        "─" * 62,
        "  ADDITIONAL CONTEXT",
        "─" * 62,
    ]
    for r in results[1:]:
        e = r["entry"]
        lines.append(f"  [{r['score']:.2f}] {e['title']} ({e['crop'].upper()}, {e['topic']})")
        # One-sentence summary
        first_sent = e["content"].split(". ")[0][:120]
        lines.append(f"  ↳ {first_sent}...")
        lines.append("")

    lines += [
        "─" * 62,
        "  ACTION PLAN",
        "─" * 62,
    ]
    for i, action in enumerate(actions, 1):
        # Wrap long actions
        prefix = f"  {i}. "
        wrap_w = 60 - len(prefix)
        words  = action.split()
        cur    = prefix
        for w in words:
            if len(cur) + len(w) + 1 > 64:
                lines.append(cur)
                cur = " " * len(prefix) + w + " "
            else:
                cur += w + " "
        if cur.strip():
            lines.append(cur)

    lines += [
        "",
        "─" * 62,
        "  RELATED KNOWLEDGE TAGS",
        "─" * 62,
        "  " + "  ".join(f"[{t}]" for t in all_tags[:12]),
        "",
        "━" * 62,
        "  Source: PhytoRAG Agronomic Knowledge Base",
        "  Validate recommendations with local agronomist.",
        "━" * 62,
    ]

    return "\n".join(lines)
