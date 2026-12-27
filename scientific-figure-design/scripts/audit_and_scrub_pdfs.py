#!/usr/bin/env python3
"""Audit and scrub academic figure PDFs, compiled manuscripts, and LaTeX logs.

Features:
  1. Metadata scrubbing (--scrub): wipes PDF Info & XMP XML metadata (garbage=3, deflate=True).
  2. Geometry & font audit: validates exact print width (--width pt) and flags banned fonts
     (default: LinBiolinum, Inconsolata; optional --warn-dejavu-sans).
  3. Double-blind & security leak scan: inspects extracted text, link URIs, annotations,
     metadata, and raw PDF bytes for API keys, internal filesystem paths, vendor-prefixed
     model names, draft tags, unresolved '??' references, and custom --ban-regex patterns.
  4. LaTeX log audit (--log main.log): flags Overfull/Underfull boxes and undefined refs.
  5. Body page budget check (--max-body-pages N): locates the References start page.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import pymupdf

DEFAULT_BANNED_FONTS = ("biolinum", "inconsolata")

# Generic leak patterns (zero hardcoded user names or vendor-gateway names)
TEXT_LEAK_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("api_key_sk", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("github_pat", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("aws_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("bearer_token", re.compile(r"\bBearer\s+[A-Za-z0-9._-]{20,}\b")),
    ("internal_unix_path", re.compile(r"/(?:cpfs\d*|mnt|home|Users|root)/[A-Za-z0-9._-]+")),
    ("internal_win_path", re.compile(r"\b[A-Z]:\\Users\\[A-Za-z0-9._-]+")),
    (
        "vendor_prefixed_model",
        re.compile(
            r"\b[a-z][a-z0-9_-]{1,24}\.(?:gpt-[0-9]|claude-[0-9]|gemini-[0-9]|"
            r"deepseek-[a-z0-9]|qwen[0-9]|glm-[0-9]|llama-[0-9]|mistral-[a-z0-9])[a-z0-9._-]*\b",
            re.IGNORECASE,
        ),
    ),
    ("draft_marker", re.compile(r"\[Hypothesis\]|【假设】|\b(?:TODO|FIXME)\b")),
    ("unresolved_latex_ref", re.compile(r"(?:\?\?|\[\?\])")),
]

RAW_BYTE_LEAK_RULES: list[tuple[str, re.Pattern[bytes]]] = [
    ("raw_api_key_sk", re.compile(rb"sk-[A-Za-z0-9_-]{16,}")),
    ("raw_github_pat", re.compile(rb"(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}")),
    ("raw_aws_key", re.compile(rb"AKIA[0-9A-Z]{16}")),
    ("raw_internal_path", re.compile(rb"/(?:cpfs\d*|mnt|home|Users|root)/[A-Za-z0-9._-]+")),
    (
        "raw_vendor_prefixed_model",
        re.compile(
            rb"[a-z][a-z0-9_-]{1,24}\.(?:gpt-[0-9]|claude-[0-9]|gemini-[0-9]|"
            rb"deepseek-[a-z0-9]|qwen[0-9]|glm-[0-9]|llama-[0-9]|mistral-[a-z0-9])[a-z0-9._-]*",
            re.IGNORECASE,
        ),
    ),
]


def scrub_pdf(pdf_path: Path) -> None:
    """Remove Info dictionary and XMP XML metadata cleanly via atomic replace."""
    tmp_path = pdf_path.with_name(f".{pdf_path.name}.{os.getpid()}.scrub.pdf")
    try:
        with pymupdf.open(str(pdf_path)) as doc:
            doc.set_metadata({})
            doc.del_xml_metadata()
            doc.save(str(tmp_path), garbage=3, deflate=True)
        os.replace(tmp_path, pdf_path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def audit_pdf(
    pdf_path: Path,
    *,
    expected_width: float | None,
    width_tol: float,
    banned_fonts: list[str],
    warn_dejavu_sans: bool,
    custom_regexes: list[re.Pattern[str]],
    max_body_pages: int | None,
) -> dict:
    issues: list[str] = []
    warnings: list[str] = []
    fonts_set: set[str] = set()
    page_sizes: list[tuple[float, float]] = []
    ref_page: int | None = None
    data_avail_page: int | None = None

    with pymupdf.open(str(pdf_path)) as doc:
        n_pages = len(doc)
        meta = {
            k: v
            for k, v in (doc.metadata or {}).items()
            if v and k not in {"format", "encryption"}
        }
        xmp_xml = (doc.get_xml_metadata() or "").strip()
        if meta:
            issues.append(f"Non-empty PDF Info metadata: {meta}")
        if xmp_xml:
            issues.append(f"Non-empty XMP XML metadata ({len(xmp_xml)} bytes)")

        for idx, page in enumerate(doc):
            rect = page.rect
            page_sizes.append((round(rect.width, 2), round(rect.height, 2)))
            for f in page.get_fonts(full=True):
                fname = f[3] or f[4] or ""
                if fname:
                    fonts_set.add(fname)

            text = page.get_text("text") or ""
            for ln in text.splitlines():
                s = ln.strip()
                if (s == "References" or s.startswith("References ")) and ref_page is None:
                    ref_page = idx + 1
                if "Data Availability" in s and data_avail_page is None:
                    data_avail_page = idx + 1

            # Scan visible text + link URIs + annotation contents
            extra_blobs: list[str] = []
            for link in page.get_links():
                uri = link.get("uri")
                if uri:
                    extra_blobs.append(str(uri))
            for annot in page.annots() or []:
                info = annot.info or {}
                for val in info.values():
                    if val:
                        extra_blobs.append(str(val))
            combined = text + ("\n" + "\n".join(extra_blobs) if extra_blobs else "")

            for rule_name, pat in TEXT_LEAK_RULES:
                for m in pat.finditer(combined):
                    issues.append(f"Page {idx + 1} leak [{rule_name}]: {m.group(0)!r}")
            for pat in custom_regexes:
                for m in pat.finditer(combined):
                    issues.append(f"Page {idx + 1} custom ban [{pat.pattern}]: {m.group(0)!r}")

    # Raw PDF byte scan for uncompressed metadata/URI/object leaks
    raw_bytes = pdf_path.read_bytes()
    for rule_name, bpat in RAW_BYTE_LEAK_RULES:
        for m in bpat.finditer(raw_bytes):
            snippet = m.group(0).decode("utf-8", errors="replace")
            issues.append(f"Raw PDF bytes leak [{rule_name}]: {snippet!r}")
    for pat in custom_regexes:
        bpat = re.compile(pat.pattern.encode("utf-8"), re.IGNORECASE)
        for m in bpat.finditer(raw_bytes):
            snippet = m.group(0).decode("utf-8", errors="replace")
            issues.append(f"Raw PDF bytes custom ban [{pat.pattern}]: {snippet!r}")

    # Geometry width check (page 1 for figures or all pages if uniform)
    if expected_width is not None and page_sizes:
        w0 = page_sizes[0][0]
        if abs(w0 - expected_width) > width_tol:
            issues.append(f"Width mismatch: got {w0:.2f} pt, expected {expected_width:.2f} ± {width_tol:.2f} pt")

    # Font checks
    fonts_sorted = sorted(fonts_set)
    for fname in fonts_sorted:
        low = fname.lower()
        for bad in banned_fonts:
            if bad.lower() in low:
                issues.append(f"Banned font embedded: {fname}")
        if warn_dejavu_sans and "dejavusans" in low and "mono" not in low:
            warnings.append(f"Unintended Matplotlib default DejaVuSans font embedded: {fname}")

    # Optional body page budget check
    body_pages: int | None = None
    if max_body_pages is not None:
        if ref_page is not None:
            body_pages = ref_page if (data_avail_page == ref_page) else (ref_page - 1)
            if body_pages > max_body_pages:
                issues.append(
                    f"Body page budget exceeded: {body_pages} > {max_body_pages} "
                    f"(References starts on page {ref_page})"
                )
        elif n_pages > max_body_pages:
            issues.append(f"Total pages {n_pages} > max_body_pages {max_body_pages} (no References heading found)")

    return {
        "file": str(pdf_path),
        "pages": n_pages,
        "page1_pt": page_sizes[0] if page_sizes else None,
        "fonts": fonts_sorted,
        "references_start_page": ref_page,
        "body_pages": body_pages,
        "warnings": sorted(set(warnings)),
        "issues": sorted(set(issues)),
        "ok": len(issues) == 0,
    }


def audit_latex_log(log_path: Path, *, allow_underfull: bool) -> dict:
    text = log_path.read_text(encoding="utf-8", errors="replace")
    overfull = re.findall(r"Overfull \\[hv]box .*", text)
    underfull = re.findall(r"Underfull \\[hv]box .*", text)
    undef_ref = re.findall(r"LaTeX Warning: (?:Reference|Citation) .* undefined.*", text)
    undef_cmd = re.findall(r"! Undefined control sequence.*", text)
    missing_char = re.findall(r"Missing character:.*", text)

    issues: list[str] = []
    if overfull:
        issues.append(f"Overfull boxes: {len(overfull)} (first: {overfull[0]})")
    if underfull and not allow_underfull:
        issues.append(f"Underfull boxes: {len(underfull)} (first: {underfull[0]})")
    if undef_ref:
        issues.append(f"Undefined refs/citations: {len(undef_ref)} (first: {undef_ref[0]})")
    if undef_cmd:
        issues.append(f"Undefined control sequences: {len(undef_cmd)}")
    if missing_char:
        issues.append(f"Missing characters: {len(missing_char)} (first: {missing_char[0]})")

    return {
        "log": str(log_path),
        "overfull_count": len(overfull),
        "underfull_count": len(underfull),
        "undefined_ref_count": len(undef_ref),
        "undefined_cmd_count": len(undef_cmd),
        "missing_char_count": len(missing_char),
        "issues": issues,
        "ok": len(issues) == 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit & scrub academic figure and paper PDFs.")
    parser.add_argument("pdfs", nargs="*", type=Path, help="PDF file(s) to audit (and optionally scrub).")
    parser.add_argument("--scrub", action="store_true", help="Strip PDF Info & XMP metadata in place.")
    parser.add_argument("--width", type=float, default=None, help="Expected page-1 width in pt (e.g., 394.0).")
    parser.add_argument("--tol", type=float, default=0.6, help="Width tolerance in pt (default: 0.6).")
    parser.add_argument(
        "--ban-font",
        action="append",
        default=[],
        help="Additional font substring to ban (default always bans biolinum, inconsolata).",
    )
    parser.add_argument(
        "--warn-dejavu-sans",
        action="store_true",
        help="Warn if non-mono DejaVuSans is embedded.",
    )
    parser.add_argument(
        "--ban-regex",
        action="append",
        default=[],
        help="Custom regex to reject in PDF text and raw bytes (e.g., author surname for double-blind).",
    )
    parser.add_argument("--log", type=Path, default=None, help="Optional LaTeX main.log to audit.")
    parser.add_argument("--allow-underfull", action="store_true", help="Do not fail on Underfull boxes in --log.")
    parser.add_argument("--max-body-pages", type=int, default=None, help="Optional venue body-page limit.")
    parser.add_argument("--json", action="store_true", help="Emit JSON report.")
    args = parser.parse_args()

    if not args.pdfs and not args.log:
        parser.error("Provide at least one PDF path or --log <main.log>.")

    banned_fonts = list(DEFAULT_BANNED_FONTS) + list(args.ban_font)
    custom_regexes = [re.compile(r, re.IGNORECASE) for r in args.ban_regex]

    pdf_reports = []
    all_ok = True

    for pdf_path in args.pdfs:
        if not pdf_path.is_file():
            pdf_reports.append({"file": str(pdf_path), "ok": False, "issues": ["File not found"]})
            all_ok = False
            continue
        if args.scrub:
            scrub_pdf(pdf_path)
        rep = audit_pdf(
            pdf_path,
            expected_width=args.width,
            width_tol=args.tol,
            banned_fonts=banned_fonts,
            warn_dejavu_sans=args.warn_dejavu_sans,
            custom_regexes=custom_regexes,
            max_body_pages=args.max_body_pages,
        )
        pdf_reports.append(rep)
        if not rep["ok"]:
            all_ok = False

    log_report = None
    if args.log:
        if not args.log.is_file():
            log_report = {"log": str(args.log), "ok": False, "issues": ["Log file not found"]}
            all_ok = False
        else:
            log_report = audit_latex_log(args.log, allow_underfull=args.allow_underfull)
            if not log_report["ok"]:
                all_ok = False

    payload = {"ok": all_ok, "pdfs": pdf_reports, "latex_log": log_report}
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        for rep in pdf_reports:
            status = "PASS" if rep["ok"] else "FAIL"
            sz = f"{rep['page1_pt'][0]}x{rep['page1_pt'][1]}pt" if rep.get("page1_pt") else "?"
            print(f"[{status}] {rep['file']} ({rep.get('pages', 0)}p, {sz}) | fonts={rep.get('fonts', [])}")
            for w in rep.get("warnings", []):
                print(f"  WARN:  {w}")
            for iss in rep.get("issues", []):
                print(f"  ISSUE: {iss}")
        if log_report:
            status = "PASS" if log_report["ok"] else "FAIL"
            print(
                f"[{status}] LaTeX log {log_report['log']}: "
                f"Overfull={log_report.get('overfull_count', '?')}, "
                f"Underfull={log_report.get('underfull_count', '?')}, "
                f"UndefinedRefs={log_report.get('undefined_ref_count', '?')}"
            )
            for iss in log_report.get("issues", []):
                print(f"  ISSUE: {iss}")

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
