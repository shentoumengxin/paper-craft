#!/usr/bin/env python3
"""Mechanical prose checks for paper drafts (LaTeX, Markdown, or plain text).

It reports patterns that make academic prose read as machine-written or padded:
filler openers, inflated words, negation-contrast frames, participial tails,
dash and semicolon habits, long sentences, repeated sentence openers.

It cannot judge argument, flow, or whether a claim is supported. Those stay
with the writer. A clean report means the surface is clean, nothing more.

Usage:
  python3 prose_lint.py FILE [FILE ...]      human-readable report
  python3 prose_lint.py --json FILE          machine-readable findings
  python3 prose_lint.py --stats FILE ...     rates per 1,000 words (for calibration)
  cat text | python3 prose_lint.py -         read stdin
  python3 prose_lint.py --hook               PostToolUse hook mode (reads hook JSON on stdin)

Thresholds are calibrated on the main text of 16 award-winning ML papers,
see library/corpus-stats.md.
"""
import json
import os
import re
import statistics
import sys

# ---------------------------------------------------------------- patterns

# Each rule: (id, regex, advice). Advice says how to repair the sentence,
# because swapping one flagged word for a synonym keeps the same empty slot.
WORD_RULES = [
    ("inflated-word",
     r"\b(delv(?:e|es|ed|ing)|pivotal|paramount|intricate|intricac(?:y|ies)|multifaceted|"
     r"meticulous(?:ly)?|seamless(?:ly)?|holistic(?:ally)?|myriad|plethora|tapestry|landscape of|"
     r"realm of|testament to|groundbreaking|revolutioniz\w+|game[- ]chang\w+|cutting[- ]edge|"
     r"unprecedented|remarkabl[ey]|showcas(?:e|es|ed|ing)|underscor(?:e|es|ed|ing)|"
     r"unveil(?:s|ed|ing)?|elucidat\w+|endeavou?r\w*|foster(?:s|ed|ing)?|harness(?:es|ed|ing)?|"
     r"bolster(?:s|ed|ing)?|unlock(?:s|ed|ing)?|empower(?:s|ed|ing)?|"
     r"pav(?:e|es|ed|ing) the way|shed(?:s|ding)? light on|a (?:wide|broad|diverse) (?:range|array|variety|spectrum) of|"
     r"plays? a (?:crucial|key|vital|pivotal|central|critical) role|at the heart of|"
     r"in the era of|ever[- ](?:evolving|growing|increasing)|rapidly evolving)\b",
     "State the concrete fact this phrase stands in for. If no fact is behind it, delete the phrase."),
    ("empty-intensifier",
     r"\b(fundamentally|conventional(?:ly)?|crucial(?:ly)?|"
     r"critical(?:ly)? (?:limitation|challenge|issue|role|importance)|"
     r"vital(?:ly)?|extremely|truly|obviously|vastly|drastically|dramatically|tremendous(?:ly)?|"
     r"superior|versatil\w+|(?:a|our|the) novel|rigorous(?:ly)?)\b",
     "Remove the intensifier, or replace it with the number or condition that justifies it."),
    ("ai-verb",
     r"\b(leverag(?:e|es|ed|ing)|utiliz(?:e|es|ed|ing)|facilitat(?:e|es|ed|ing)|"
     r"navigat(?:e|es|ed|ing)|streamlin(?:e|es|ed|ing))\b",
     "Use the plain verb for what happens (use, apply, compute, train on, call)."),
    ("filler-opener",
     r"(?:^|(?<=[.!?]\s))(It is (?:worth|important|crucial|essential|interesting|noteworthy)(?: to note| noting| to mention| to emphasize| to highlight)?(?: that)?|"
     r"It should be noted that|Note that it is|We would like to (?:point out|emphasize|note)|"
     r"Importantly,|Interestingly,|Crucially,|Remarkably,|Essentially,|"
     r"In essence,|To sum up,|All in all,|"
     r"In this section, we (?:delve|dive|will|present|describe|introduce|discuss|detail)|"
     r"In today's|In recent years, (?:there has been|the)|With the (?:rapid|recent) (?:development|advancement|rise|growth) of)",
     "Start with the subject of the sentence. The content after the opener usually stands alone."),
    ("negation-contrast",
     r"\b(rather than|instead of|not only\b[^.?!]{0,80}\bbut(?: also)?|"
     r"not (?:merely|simply|just|solely)\b[^.?!]{0,60}|"
     r"(?:is|are|was|were) not (?:a|an|the|about)\b[^.?!]{0,60}[,;—]\s*(?:but|it is|they are|rather)|"
     r"as opposed to|far from being)\b",
     "Say what the thing is or does in one affirmative clause. Keep the contrast only when the rejected alternative is itself a finding."),
    ("participial-tail",
     r",\s+(?:thereby |thus |hence |effectively |ultimately )?(highlighting|underscoring|showcasing|emphasizing|demonstrating|"
     r"illustrating|reflecting|ensuring|enabling|allowing|facilitating|paving|making it|"
     r"providing|offering|yielding|leading to|resulting in|contributing to|revealing)\b[^.?!]{3,}[.?!]",
     "Split off the trailing -ing clause into its own sentence with a subject and a finite verb, or delete it if it only restates the main clause."),
    ("vague-claim",
     r"\b(significant(?:ly)?|substantial(?:ly)?|considerabl[ey]|greatly|markedly|consistently|"
     r"state[- ]of[- ]the[- ]art|competitive|promising|impressive|strong|robust(?:ly)?) "
     r"(?:improv\w+|gain\w*|outperform\w*|reduc\w+|increas\w+|boost\w*|performance|results?|better|higher|lower|drop\w*)\b",
     "Give the number, the baseline it is compared against, and the setting."),
    ("hedge-stack",
     r"\b((?:may|might|could|can) (?:potentially|possibly|perhaps)|potentially (?:may|might|could)|"
     r"somewhat|arguably|to some extent|in some sense|it could be (?:said|argued)|"
     r"seems? to (?:suggest|indicate)|tends? to suggest)\b",
     "Make the claim at the strength the evidence supports, with one hedge at most, and say what the uncertainty is."),
    ("signpost",
     r"\b(the rest of (?:this|the) paper is organized as follows|as (?:mentioned|discussed|noted|stated) (?:above|earlier|before|previously)|"
     r"as we (?:will|shall) see|let us now|we now turn to|it is (?:clear|evident|apparent) that|needless to say|"
     r"in other words, this means that)\b",
     "Cut the signpost and state the point, or compress the roadmap into one sentence with section numbers."),
]

PUNCT_RULES = [
    ("em-dash", r"—|(?<=\S)\s?---\s?(?=\S)|(?<=[A-Za-z])\s--\s(?=[A-Za-z])",
     "Use a comma, parentheses, or a second sentence."),
    ("semicolon", r";", "Split into two sentences, or join with a conjunction that names the relation."),
]

ABBREV = ["e.g.", "i.e.", "et al.", "Fig.", "Figs.", "Sec.", "Secs.", "Eq.", "Eqs.", "Tab.", "vs.", "cf.",
          "w.r.t.", "resp.", "approx.", "etc.", "Ref.", "Refs.", "App.", "Alg.", "Thm.", "Prop.", "Def.", "No.",
          "al.", "St.", "Dr.", "Prof."]

# thresholds (see library/corpus-stats.md for the measured corpus values)
CAPTION_MARK = "\u2063"     # invisible marker left where a \\caption began
CONNECTIVE = re.compile(
    r"\b(because|since|so|while|whereas|although|though|but|yet|however|thus|therefore|hence|when|if|unless|"
    r"which|as a result|in contrast|for example|for instance|that is|i\.e\.|e\.g\.|consequently|despite|"
    r"even though|once|after|before|until)\b", re.I)
NUMERAL = re.compile(r"\d+(?:\.\d+)?")


# ---------------------------------------------------------------- latex -> text

def _blank(m):
    return "\n" * m.group(0).count("\n")


def strip_latex(src):
    """Return prose with the same line count as src."""
    t = src
    t = re.sub(r"(?<!\\)%.*", "", t)
    for env in ("equation", "align", "gather", "multline", "eqnarray", "tabular", "tabularx", "tikzpicture",
                "lstlisting", "verbatim", "algorithm", "algorithmic", "minted", "array", "bmatrix", "cases"):
        t = re.sub(r"\\begin\{%s\*?\}.*?\\end\{%s\*?\}" % (env, env), _blank, t, flags=re.S)
    t = re.sub(r"\\\[.*?\\\]", _blank, t, flags=re.S)
    t = re.sub(r"\$\$.*?\$\$", _blank, t, flags=re.S)
    t = re.sub(r"```.*?```", _blank, t, flags=re.S)
    t = re.sub(r"(?<!\\)\$[^$\n]*?(?<!\\)\$", "X", t)
    t = re.sub(r"\\\(.*?\\\)", "X", t)
    t = re.sub(r"`[^`\n]*`", "X", t)
    t = re.sub(r"~?\\(?:cite\w*|footcite\w*)\*?(?:\[[^\]]*\])*\{[^}]*\}", "", t)
    t = re.sub(r"\\(?:ref|eqref|autoref|cref|Cref|pageref)\*?\{[^}]*\}", "N", t)
    t = re.sub(r"\\(?:label|includegraphics|input|include|bibliography\w*|vspace|hspace|usepackage|documentclass)\*?(?:\[[^\]]*\])*\{[^}]*\}", "", t)
    t = re.sub(r"\\caption\*?(?:\[[^\]]*\])?(?=\{)", CAPTION_MARK, t)     # remember that this paragraph is a caption
    t = re.sub(r"\\(?:sub)*section\*?\{([^}]*)\}", r"\1.", t)
    t = re.sub(r"\\(?:paragraph|subparagraph|mypara|textbf|caption)\*?\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?", "", t)
    for _ in range(3):
        t = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\item\b", "", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    t = re.sub(r"\\([%&_#$])", r"\1", t)
    t = t.replace("~", " ").replace("{", "").replace("}", "")
    t = re.sub(r"^\s*(?:#+|\*|-|\d+\.)\s+", "", t, flags=re.M)      # markdown heads/bullets
    t = re.sub(r"\*\*([^*\n]+)\*\*", r"\1", t)
    return t


def paragraphs(text):
    """Yield (start_line, paragraph_text)."""
    out, buf, start = [], [], 1
    for i, line in enumerate(text.split("\n"), 1):
        if line.strip():
            if not buf:
                start = i
            buf.append(line.strip())
        elif buf:
            out.append((start, " ".join(buf)))
            buf = []
    if buf:
        out.append((start, " ".join(buf)))
    return out


def sentences(par):
    p = par
    for a in ABBREV:
        p = p.replace(a, a.replace(".", "\u2024"))
    p = re.sub(r"(\d)\.(\d)", "\\1\u2024\\2", p)
    parts = re.split(r"(?<=[.!?])[\"')\]]?\s+(?=[A-Z(\[\"'`])", p)
    return [s.replace("\u2024", ".").strip() for s in parts if len(s.split()) >= 3]


def words(s):
    return re.findall(r"[A-Za-z][A-Za-z'\-]*", s)


# ---------------------------------------------------------------- checks

def lint(src, caption=False):
    """caption=True treats every paragraph as a caption: the rhythm rules for body prose do not apply."""
    text = strip_latex(src)
    pars = paragraphs(text)
    findings = []

    def add(rule, line, snippet, advice):
        findings.append({"rule": rule, "line": line, "text": snippet.strip()[:160], "advice": advice})

    lines = text.split("\n")
    for ln, line in enumerate(lines, 1):
        for rid, rx, advice in WORD_RULES + PUNCT_RULES:
            if rid in ("participial-tail", "negation-contrast", "filler-opener", "semicolon"):
                continue
            for m in re.finditer(rx, line, flags=re.I):
                a, b = max(0, m.start() - 40), min(len(line), m.end() + 40)
                add(rid, ln, "…" + line[a:b] + "…", advice)

    total_words = 0
    n_colon = n_semi = 0
    sent_lens = []
    for start, par in pars:
        is_caption = caption or CAPTION_MARK in par
        par = par.replace(CAPTION_MARK, "")
        sents = sentences(par)
        wc = len(words(par))
        total_words += wc
        if wc < 12:
            continue
        n_semi += par.count(";")
        n_colon += len(re.findall(r":\s", par))
        for rid in ("participial-tail", "negation-contrast", "filler-opener"):
            rx, advice = next((r, a) for i, r, a in WORD_RULES if i == rid)
            for m in re.finditer(rx, par, flags=0 if rid == "filler-opener" else re.I):
                a, b = max(0, m.start() - 30), min(len(par), m.end() + 30)
                add(rid, start, "…" + par[a:b] + "…", advice)
        lens = [len(words(s)) for s in sents]
        sent_lens += lens
        for s in sents[-1:]:
            if len(sents) >= 3 and re.match(r"(This|These|Such|Together, these|Taken together)\b.{0,40}\b(highlight|underscore|demonstrate|showcase|illustrate|reveal|emphasize|suggest)s?\b.{0,120}\b(importance|potential|need|effectiveness|promise|value|power|versatility)\b", s):
                add("moral-ending", start, s,
                    "The paragraph ends by announcing its own importance. End on the last piece of evidence or on what follows from it.")

    if n_semi:
        for start, par in pars:
            for m in re.finditer(r"[^.;]{0,40};[^.;]{0,40}", par):
                add("semicolon", start, "…" + m.group(0) + "…", PUNCT_RULES[1][2])
    stats = {
        "words": total_words,
        "sentences": len(sent_lens),
    }
    seen, uniq = set(), []
    for f in findings:
        key = (f["rule"], f["line"], f["text"])
        if key not in seen:
            seen.add(key)
            uniq.append(f)
    return uniq, stats


def corpus_stats(src):
    text = strip_latex(src)
    pars = [p for _, p in paragraphs(text) if len(words(p)) >= 25]
    body = " ".join(pars)
    n = len(words(body))
    k = n / 1000.0
    sents = [s for p in pars for s in sentences(p)]
    lens = sorted(len(words(s)) for s in sents)
    out = {"words": n, "sentences": len(sents)}
    if lens:
        out["sent_mean"] = round(statistics.mean(lens), 1)
        out["sent_median"] = lens[len(lens) // 2]
        out["sent_p90"] = lens[int(0.9 * (len(lens) - 1))]
        out["sent_p95"] = lens[int(0.95 * (len(lens) - 1))]
    for rid, rx, _ in WORD_RULES + PUNCT_RULES:
        flags = 0 if rid == "filler-opener" else re.I
        out[rid] = round(len(re.findall(rx, body, flags=flags)) / k, 2)
    out["colon"] = round(len(re.findall(r":\s", body)) / k, 2)
    for w in ("However,", "Moreover,", "Furthermore,", "Additionally,", "Specifically,", "In particular,",
              "In contrast,", "Thus,", "Therefore,", "Because", "But", "We", "This", "There is", "There are"):
        out["start:" + w] = round(100.0 * sum(1 for s in sents if s.startswith(w + (" " if not w.endswith(",") else ""))
                                               or s.startswith(w)) / max(len(sents), 1), 2)
    return out


# ---------------------------------------------------------------- output

def report(path, findings, stats):
    if not findings:
        return f"{path}: surface checks clean ({stats['words']} words)."
    by = {}
    for f in findings:
        by.setdefault(f["rule"], []).append(f)
    out = [f"{path}: {len(findings)} surface findings in {stats['words']} words "]
    for rule, fs in by.items():
        out.append(f"\n[{rule}] {len(fs)}x. {fs[0]['advice']}")
        for f in fs[:6]:
            loc = f"L{f['line']}: " if f["line"] else ""
            out.append(f"  {loc}{f['text']}")
        if len(fs) > 6:
            out.append(f"  ... {len(fs) - 6} more")
    return "\n".join(out)


def hook():
    """PostToolUse hook: lint the prose that an Edit/Write just put into a paper file.

    Create the file `.hook-off` in the skill directory to silence the hook without editing settings.
    """
    import os
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".hook-off")):
        return 0
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return 0
    ti = ev.get("tool_input") or {}
    path = ti.get("file_path") or ""
    if not re.search(r"\.(tex|ltx)$", path, re.I):
        return 0
    chunks = []
    if ti.get("content"):
        chunks.append(ti["content"])
    if ti.get("new_string"):
        chunks.append(ti["new_string"])
    for e in ti.get("edits") or []:
        if e.get("new_string"):
            chunks.append(e["new_string"])
    new_text = "\n\n".join(chunks)
    if len(words(strip_latex(new_text))) < 25:
        return 0
    findings, stats = lint(new_text)
    # The hook reports only stock phrases. It never comments on sentence length, sentence count, or rhythm:
    # those depend on what the sentence has to say, and a number fed back automatically becomes a score to hit.
    HOOK_RULES = ("inflated-word", "empty-intensifier", "ai-verb", "filler-opener", "vague-claim", "hedge-stack",
                  "signpost", "em-dash", "moral-ending")
    findings = [f for f in findings if f["rule"] in HOOK_RULES]
    if not findings:
        return 0
    msg = ("paper-craft surface lint on the text just written to " + path + ":\n"
           + report("new text", findings, stats)
           + "\n\nThese are suggestions. Where a flagged phrase stands in for a fact, say the fact. Where the phrase is the right word for what you mean, keep it. Swapping in a synonym changes nothing. "
             "Line numbers are relative to the inserted text. Leave a flagged phrase as is when it is a technical term or quoted material, and move on.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}))
    return 0


def main(argv):
    if "--hook" in argv:
        return hook()
    as_json = "--json" in argv
    stats_mode = "--stats" in argv
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 1
    allout = {}
    for path in files:
        src = sys.stdin.read() if path == "-" else open(path, encoding="utf-8", errors="ignore").read()
        if path.endswith(".md"):                      # Markdown tables are data, so their rows are not prose
            src = "\n".join("" if l.lstrip().startswith("|") else l for l in src.split("\n"))
        if stats_mode:
            allout[path] = corpus_stats(src)
            continue
        is_cap = "--caption" in argv or "caption" in os.path.basename(path).lower()
        findings, stats = lint(src, caption=is_cap)
        if as_json:
            allout[path] = {"stats": stats, "findings": findings}
        else:
            print(report(path, findings, stats))
    if as_json or stats_mode:
        print(json.dumps(allout, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
