#!/usr/bin/env python3
"""Reusable 24x24 Petite Editorial Cartoon Icon Library & 400%-Macro Specimen CLI.

Every icon is authored on a 24 x 24 local grid with flat matte two-tone paper-gouache
fills and uniform dark charcoal ink contours (#1E293B, round caps & joins).

Usage as a Python library:
    from petite_editorial_icons import render_icon, list_icons
    svg_group = render_icon("agent_bot", x=10.0, y=20.0, size=14.0)

Usage as a CLI (Stage-1 400% macro + 18pt / 13.5pt specimen QA):
    python3 petite_editorial_icons.py --list
    python3 petite_editorial_icons.py --specimen specimen.svg
    python3 petite_editorial_icons.py --specimen specimen.svg --render-pdf specimen.pdf --png specimen.png
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
from html import escape
from pathlib import Path

SANS_SVG = "'Liberation Sans', Helvetica, Arial, sans-serif"
MONO_SVG = "'DejaVu Sans Mono', monospace"

# Shared Matte Editorial Ink & Paper-Gouache Palette (0 gradients, 0 shadows)
INK = "#1E293B"
WHITE = "#FFFFFF"

SKY_LT = "#EDF4FB"
SKY = "#D6E4F2"
SKY_DK = "#B5CCE4"

VISOR = "#26364A"
VISOR_EYE = "#EAF6FF"
VISOR_SMILE = "#8EBDE2"

TERRA_LT = "#F3DDD0"
TERRA_MID = "#E8CBB9"
TERRA_DK = "#DFBEA9"
CORAL = "#DF8277"

BLUSH = "#F6DFDB"
BLUSH_DK = "#E8C3BC"
LENS_GLASS = "#2B415A"
LENS_GLINT = "#A8CBE8"

RACK_LT = "#E3ECF5"
RACK_DK = "#C9DBEC"
SAGE_DOT = "#52997A"
AMBER_DOT = "#D99B52"

LAVENDER = "#E6E4F4"
LAVENDER_DK = "#CEC9EA"
IRIS = "#7DA4CE"
SPARKLE = "#F2D28B"

SAGE_LT = "#D8EDE3"
SAGE_DK = "#B6DEC9"
SAGE_HI = "#EFF8F3"
FOREST_CHK = "#1B4D36"

CREAM = "#FFFDF7"
PARCH_LT = "#FBF0D9"
PARCH_MID = "#F0DBB2"
PARCH_DK = "#E3C58F"
DOC_BAR = "#E5EEF7"
DOC_FOLD = "#CDDCEB"
BRICK_LINE = "#A8443A"
SLATE_LINE = "#64748B"


def _fmt(v: float) -> str:
    return f"{v:.2f}"


def _icon_agent_bot(sw: float, sw_thin: float) -> list[str]:
    """1. Autonomous Coding-Agent Robot."""
    s = _fmt(sw)
    st = _fmt(sw_thin)
    sd = _fmt(sw * 0.65)
    return [
        f'<line x1="12.0" y1="6.3" x2="12.0" y2="3.9" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<circle cx="12.0" cy="2.6" r="1.45" fill="{SPARKLE}" stroke="{INK}" stroke-width="{s}"/>',
        f'<rect x="1.9" y="10.0" width="2.5" height="4.8" rx="1.15" fill="{SKY_DK}" stroke="{INK}" stroke-width="{s}"/>',
        f'<rect x="19.6" y="10.0" width="2.5" height="4.8" rx="1.15" fill="{SKY_DK}" stroke="{INK}" stroke-width="{s}"/>',
        f'<rect x="10.1" y="18.1" width="3.8" height="1.7" fill="{SKY_DK}" stroke="{INK}" stroke-width="{st}"/>',
        f'<path d="M 6.0,22.2 C 6.2,19.9 8.6,19.4 12.0,19.4 C 15.4,19.4 17.8,19.9 18.0,22.2 Z" fill="{SKY}"/>',
        f'<path d="M 6.3,22.2 C 7.0,21.0 9.4,20.8 12.0,20.8 C 14.6,20.8 17.0,21.0 17.7,22.2 Z" fill="{SKY_DK}"/>',
        f'<path d="M 6.0,22.2 C 6.2,19.9 8.6,19.4 12.0,19.4 C 15.4,19.4 17.8,19.9 18.0,22.2 Z" fill="none" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>',
        f'<rect x="4.3" y="6.3" width="15.4" height="12.1" rx="4.0" fill="{SKY}"/>',
        f'<path d="M 4.5,15.6 L 19.5,15.6 C 19.3,17.4 17.7,18.4 15.7,18.4 L 8.3,18.4 C 6.3,18.4 4.7,17.4 4.5,15.6 Z" fill="{SKY_DK}"/>',
        f'<line x1="7.4" y1="7.3" x2="16.6" y2="7.3" stroke="{SKY_LT}" stroke-width="0.95" stroke-linecap="round"/>',
        f'<rect x="4.3" y="6.3" width="15.4" height="12.1" rx="4.0" fill="none" stroke="{INK}" stroke-width="{s}"/>',
        f'<rect x="6.5" y="8.7" width="11.0" height="6.9" rx="2.3" fill="{VISOR}" stroke="{INK}" stroke-width="{sd}"/>',
        f'<rect x="8.5" y="10.3" width="2.1" height="2.8" rx="1.05" fill="{VISOR_EYE}"/>',
        f'<rect x="13.4" y="10.3" width="2.1" height="2.8" rx="1.05" fill="{VISOR_EYE}"/>',
        f'<path d="M 10.6,14.1 Q 12.0,15.0 13.4,14.1" fill="none" stroke="{VISOR_SMILE}" stroke-width="{st}" stroke-linecap="round"/>',
    ]


def _icon_firewall_403(sw: float, sw_thin: float) -> list[str]:
    """2. Brick Firewall Wall with Circular Stop Barrier."""
    s = _fmt(sw)
    st = _fmt(sw_thin)
    sx = _fmt(sw * 1.15)
    return [
        f'<rect x="2.2" y="3.8" width="16.8" height="14.4" rx="1.4" fill="{TERRA_LT}"/>',
        f'<path d="M 10.6,3.8 L 17.6,3.8 Q 19.0,3.8 19.0,5.2 L 19.0,8.6 L 10.6,8.6 Z" fill="{TERRA_MID}"/>',
        f'<rect x="2.2" y="8.6" width="4.4" height="4.8" fill="{TERRA_MID}"/>',
        f'<rect x="14.6" y="8.6" width="4.4" height="4.8" fill="{TERRA_DK}"/>',
        f'<path d="M 10.6,13.4 L 19.0,13.4 L 19.0,16.8 Q 19.0,18.2 17.6,18.2 L 10.6,18.2 Z" fill="{TERRA_DK}"/>',
        f'<line x1="2.2" y1="8.6" x2="19.0" y2="8.6" stroke="{INK}" stroke-width="{st}"/>',
        f'<line x1="2.2" y1="13.4" x2="19.0" y2="13.4" stroke="{INK}" stroke-width="{st}"/>',
        f'<line x1="10.6" y1="3.8" x2="10.6" y2="8.6" stroke="{INK}" stroke-width="{st}"/>',
        f'<line x1="6.6" y1="8.6" x2="6.6" y2="13.4" stroke="{INK}" stroke-width="{st}"/>',
        f'<line x1="14.6" y1="8.6" x2="14.6" y2="13.4" stroke="{INK}" stroke-width="{st}"/>',
        f'<line x1="10.6" y1="13.4" x2="10.6" y2="18.2" stroke="{INK}" stroke-width="{st}"/>',
        f'<rect x="2.2" y="3.8" width="16.8" height="14.4" rx="1.4" fill="none" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>',
        f'<circle cx="17.2" cy="16.4" r="5.6" fill="{WHITE}"/>',
        f'<circle cx="17.2" cy="16.4" r="4.7" fill="{CORAL}" stroke="{INK}" stroke-width="{s}"/>',
        f'<path d="M 15.35,14.55 L 19.05,18.25 M 19.05,14.55 L 15.35,18.25" fill="none" stroke="{WHITE}" stroke-width="{sx}" stroke-linecap="round"/>',
    ]


def _icon_proxy_gateway(sw: float, sw_thin: float) -> list[str]:
    """3. Dual-Blade Server Rack with Network Port Conduit."""
    s = _fmt(sw)
    st = _fmt(sw_thin)
    sd = _fmt(sw * 0.62)
    return [
        f'<line x1="6.8" y1="8.9" x2="6.8" y2="10.6" stroke="{INK}" stroke-width="{s}"/>',
        f'<line x1="17.2" y1="8.9" x2="17.2" y2="10.6" stroke="{INK}" stroke-width="{s}"/>',
        f'<rect x="3.0" y="2.6" width="18.0" height="6.3" rx="1.6" fill="{RACK_LT}"/>',
        f'<path d="M 3.0,6.3 L 21.0,6.3 L 21.0,7.3 Q 21.0,8.9 19.4,8.9 L 4.6,8.9 Q 3.0,8.9 3.0,7.3 Z" fill="{RACK_DK}"/>',
        f'<rect x="3.0" y="2.6" width="18.0" height="6.3" rx="1.6" fill="none" stroke="{INK}" stroke-width="{s}"/>',
        f'<circle cx="6.2" cy="5.75" r="1.22" fill="{SAGE_DOT}" stroke="{INK}" stroke-width="{sd}"/>',
        f'<circle cx="9.6" cy="5.75" r="1.12" fill="{WHITE}" stroke="{INK}" stroke-width="{sd}"/>',
        f'<line x1="14.2" y1="4.45" x2="14.2" y2="7.05" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="16.2" y1="4.45" x2="16.2" y2="7.05" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="18.2" y1="4.45" x2="18.2" y2="7.05" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<rect x="3.0" y="10.6" width="18.0" height="6.3" rx="1.6" fill="{RACK_LT}"/>',
        f'<path d="M 3.0,14.3 L 21.0,14.3 L 21.0,15.3 Q 21.0,16.9 19.4,16.9 L 4.6,16.9 Q 3.0,16.9 3.0,15.3 Z" fill="{RACK_DK}"/>',
        f'<rect x="3.0" y="10.6" width="18.0" height="6.3" rx="1.6" fill="none" stroke="{INK}" stroke-width="{s}"/>',
        f'<circle cx="6.2" cy="13.75" r="1.22" fill="{AMBER_DOT}" stroke="{INK}" stroke-width="{sd}"/>',
        f'<circle cx="9.6" cy="13.75" r="1.12" fill="{WHITE}" stroke="{INK}" stroke-width="{sd}"/>',
        f'<line x1="14.2" y1="12.45" x2="14.2" y2="15.05" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="16.2" y1="12.45" x2="16.2" y2="15.05" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="18.2" y1="12.45" x2="18.2" y2="15.05" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="12.0" y1="16.9" x2="12.0" y2="20.3" stroke="{INK}" stroke-width="{s}"/>',
        f'<line x1="4.6" y1="20.3" x2="19.4" y2="20.3" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<circle cx="4.6" cy="20.3" r="1.15" fill="{SKY}" stroke="{INK}" stroke-width="{st}"/>',
        f'<circle cx="19.4" cy="20.3" r="1.15" fill="{SKY}" stroke="{INK}" stroke-width="{st}"/>',
        f'<circle cx="12.0" cy="20.3" r="1.78" fill="{WHITE}" stroke="{INK}" stroke-width="{s}"/>',
    ]


def _icon_vision_vlm(sw: float, sw_thin: float) -> list[str]:
    """4. Multimodal Vision-Language Model Chip with Eye & Sparkle."""
    s = _fmt(sw)
    st = _fmt(sw_thin)
    return [
        f'<line x1="8.4" y1="2.9" x2="8.4" y2="5.0" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<line x1="12.6" y1="2.9" x2="12.6" y2="5.0" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<line x1="8.4" y1="20.0" x2="8.4" y2="22.1" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<line x1="13.8" y1="20.0" x2="13.8" y2="22.1" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<line x1="1.5" y1="10.1" x2="3.4" y2="10.1" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<line x1="1.5" y1="14.9" x2="3.4" y2="14.9" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<line x1="18.8" y1="14.9" x2="20.8" y2="14.9" stroke="{INK}" stroke-width="{s}" stroke-linecap="round"/>',
        f'<rect x="3.4" y="5.0" width="15.4" height="15.0" rx="3.4" fill="{LAVENDER}"/>',
        f'<path d="M 3.5,16.8 L 18.7,16.8 C 18.5,18.7 17.2,20.0 15.4,20.0 L 6.8,20.0 C 5.0,20.0 3.7,18.7 3.5,16.8 Z" fill="{LAVENDER_DK}"/>',
        f'<rect x="3.4" y="5.0" width="15.4" height="15.0" rx="3.4" fill="none" stroke="{INK}" stroke-width="{s}"/>',
        f'<path d="M 5.4,12.5 Q 11.1,7.7 16.8,12.5 Q 11.1,17.3 5.4,12.5 Z" fill="{WHITE}" stroke="{INK}" stroke-width="{st}" stroke-linejoin="round"/>',
        f'<circle cx="11.1" cy="12.5" r="2.88" fill="{IRIS}" stroke="{INK}" stroke-width="{st}"/>',
        f'<circle cx="11.1" cy="12.5" r="1.38" fill="{INK}"/>',
        f'<circle cx="10.15" cy="11.55" r="0.65" fill="{WHITE}"/>',
        (
            f'<path d="M 18.7,1.2 C 19.1,3.9 20.1,4.8 22.8,5.2 C 20.1,5.6 19.1,6.5 18.7,9.2 '
            f'C 18.3,6.5 17.3,5.6 14.6,5.2 C 17.3,4.8 18.3,3.9 18.7,1.2 Z" fill="{WHITE}"/>'
        ),
        (
            f'<path d="M 18.7,1.9 C 19.1,4.1 19.9,4.8 22.1,5.2 C 19.9,5.6 19.1,6.3 18.7,8.5 '
            f'C 18.3,6.3 17.5,5.6 15.3,5.2 C 17.5,4.8 18.3,4.1 18.7,1.9 Z" '
            f'fill="{SPARKLE}" stroke="{INK}" stroke-width="{st}" stroke-linejoin="round"/>'
        ),
    ]


def _icon_snapshot_camera(sw: float, sw_thin: float) -> list[str]:
    """5. Retro-Modern Rangefinder Camera."""
    s = _fmt(sw)
    st = _fmt(sw_thin)
    sd = _fmt(sw * 0.65)
    return [
        f'<rect x="5.0" y="5.1" width="2.9" height="1.8" rx="0.65" fill="{CORAL}" stroke="{INK}" stroke-width="{st}"/>',
        f'<path d="M 8.6,6.9 L 9.8,4.5 L 14.2,4.5 L 15.4,6.9 Z" fill="{WHITE}" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>',
        f'<rect x="2.2" y="6.9" width="19.6" height="12.9" rx="2.6" fill="{BLUSH}"/>',
        f'<path d="M 4.8,6.9 L 19.2,6.9 Q 21.8,6.9 21.8,9.5 L 21.8,10.5 L 2.2,10.5 L 2.2,9.5 Q 2.2,6.9 4.8,6.9 Z" fill="{WHITE}"/>',
        f'<path d="M 2.2,17.2 L 21.8,17.2 Q 21.8,19.8 19.2,19.8 L 4.8,19.8 Q 2.2,19.8 2.2,17.2 Z" fill="{BLUSH_DK}"/>',
        f'<line x1="2.4" y1="10.5" x2="21.6" y2="10.5" stroke="{INK}" stroke-width="{st}"/>',
        f'<rect x="2.2" y="6.9" width="19.6" height="12.9" rx="2.6" fill="none" stroke="{INK}" stroke-width="{s}"/>',
        f'<rect x="17.2" y="7.9" width="2.7" height="1.6" rx="0.5" fill="{SPARKLE}" stroke="{INK}" stroke-width="{sd}"/>',
        f'<circle cx="12.0" cy="13.6" r="4.5" fill="{SKY}" stroke="{INK}" stroke-width="{s}"/>',
        f'<circle cx="12.0" cy="13.6" r="2.6" fill="{LENS_GLASS}" stroke="{INK}" stroke-width="{st}"/>',
        f'<circle cx="10.95" cy="12.55" r="0.88" fill="{WHITE}"/>',
        f'<circle cx="13.15" cy="14.70" r="0.40" fill="{LENS_GLINT}"/>',
    ]


def _icon_writeup_doc(sw: float, sw_thin: float) -> list[str]:
    """6. Folded Browser/Document Sheet with Highlighted Key Snippet."""
    s = _fmt(sw)
    st = _fmt(sw_thin)
    sd = _fmt(sw * 0.65)
    return [
        f'<path d="M 3.6,2.2 L 15.6,2.2 L 20.4,7.0 L 20.4,21.8 L 3.6,21.8 Z" fill="{CREAM}"/>',
        f'<rect x="3.9" y="19.8" width="16.2" height="1.8" fill="{PARCH_LT}"/>',
        f'<path d="M 3.6,2.2 L 15.6,2.2 L 15.6,7.0 L 3.6,7.0 Z" fill="{DOC_BAR}"/>',
        f'<circle cx="6.0" cy="4.6" r="0.85" fill="{CORAL}"/>',
        f'<circle cx="8.6" cy="4.6" r="0.85" fill="{AMBER_DOT}"/>',
        f'<line x1="3.6" y1="7.0" x2="15.6" y2="7.0" stroke="{INK}" stroke-width="{st}"/>',
        f'<path d="M 15.6,2.2 L 15.6,7.0 L 20.4,7.0 Z" fill="{DOC_FOLD}" stroke="{INK}" stroke-width="{st}" stroke-linejoin="round"/>',
        f'<path d="M 3.6,2.2 L 15.6,2.2 L 20.4,7.0 L 20.4,21.8 L 3.6,21.8 Z" fill="none" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>',
        f'<line x1="6.2" y1="9.9" x2="17.2" y2="9.9" stroke="{SLATE_LINE}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="6.2" y1="12.2" x2="14.2" y2="12.2" stroke="{SLATE_LINE}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<rect x="5.8" y="14.4" width="12.4" height="5.3" rx="1.0" fill="{PARCH_LT}" stroke="{BRICK_LINE}" stroke-width="{sd}"/>',
        f'<circle cx="8.8" cy="17.0" r="1.35" fill="{WHITE}" stroke="{INK}" stroke-width="{st}"/>',
        f'<line x1="10.2" y1="17.0" x2="16.1" y2="17.0" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="13.6" y1="17.0" x2="13.6" y2="18.6" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<line x1="15.5" y1="17.0" x2="15.5" y2="18.4" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
    ]


def _icon_verifier_seal(sw: float, sw_thin: float) -> list[str]:
    """7. Heraldic Shield-Check Verification Badge."""
    s = _fmt(sw)
    sc = _fmt(sw * 1.32)
    shield_d = (
        "M 12.0,2.2 L 19.8,4.9 L 19.8,11.3 "
        "C 19.8,16.2 16.4,19.7 12.0,21.8 "
        "C 7.6,19.7 4.2,16.2 4.2,11.3 L 4.2,4.9 Z"
    )
    right_facet_d = (
        "M 12.0,2.2 L 19.8,4.9 L 19.8,11.3 "
        "C 19.8,16.2 16.4,19.7 12.0,21.8 Z"
    )
    return [
        f'<path d="{shield_d}" fill="{SAGE_LT}"/>',
        f'<path d="{right_facet_d}" fill="{SAGE_DK}"/>',
        f'<path d="M 6.0,6.2 L 10.9,4.5" fill="none" stroke="{SAGE_HI}" stroke-width="1.0" stroke-linecap="round"/>',
        f'<path d="{shield_d}" fill="none" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>',
        f'<path d="M 8.2,12.1 L 11.0,15.0 L 16.2,9.2" fill="none" stroke="{FOREST_CHK}" stroke-width="{sc}" stroke-linecap="round" stroke-linejoin="round"/>',
    ]


def _icon_workspace_folder(sw: float, sw_thin: float) -> list[str]:
    """8. Tabbed Code Folder with </> Emblem."""
    s = _fmt(sw)
    st = _fmt(sw * 0.85)
    back_d = (
        "M 2.5,6.2 Q 2.5,4.5 4.2,4.5 L 9.2,4.5 L 11.3,6.8 L 19.8,6.8 "
        "Q 21.5,6.8 21.5,8.5 L 21.5,18.2 Q 21.5,19.9 19.8,19.9 "
        "L 4.2,19.9 Q 2.5,19.9 2.5,18.2 Z"
    )
    front_d = (
        "M 2.5,9.3 L 21.5,9.3 L 21.5,18.2 Q 21.5,19.9 19.8,19.9 "
        "L 4.2,19.9 Q 2.5,19.9 2.5,18.2 Z"
    )
    shade_d = (
        "M 2.5,17.3 L 21.5,17.3 L 21.5,18.2 Q 21.5,19.9 19.8,19.9 "
        "L 4.2,19.9 Q 2.5,19.9 2.5,18.2 Z"
    )
    return [
        f'<path d="{back_d}" fill="{PARCH_DK}" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>',
        f'<path d="{front_d}" fill="{PARCH_LT}"/>',
        f'<path d="{shade_d}" fill="{PARCH_MID}"/>',
        f'<path d="{front_d}" fill="none" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>',
        f'<path d="M 8.6,12.7 L 6.5,14.5 L 8.6,16.3" fill="none" stroke="{INK}" stroke-width="{st}" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<line x1="12.9" y1="12.2" x2="11.1" y2="16.8" stroke="{INK}" stroke-width="{st}" stroke-linecap="round"/>',
        f'<path d="M 15.4,12.7 L 17.5,14.5 L 15.4,16.3" fill="none" stroke="{INK}" stroke-width="{st}" stroke-linecap="round" stroke-linejoin="round"/>',
    ]


ICON_BUILDERS = {
    "agent_bot": _icon_agent_bot,
    "firewall_403": _icon_firewall_403,
    "proxy_gateway": _icon_proxy_gateway,
    "vision_vlm": _icon_vision_vlm,
    "snapshot_camera": _icon_snapshot_camera,
    "writeup_doc": _icon_writeup_doc,
    "verifier_seal": _icon_verifier_seal,
    "workspace_folder": _icon_workspace_folder,
}

ICON_META = [
    ("agent_bot", "Evaluated Agent", "Coding-Agent Robot"),
    ("firewall_403", "Firewall (403)", "Masonry Wall & Stop"),
    ("proxy_gateway", "Host LLM Proxy", "Dual-Blade Conduit"),
    ("vision_vlm", "Upstream VLM", "Vision Eye & Sparkle"),
    ("snapshot_camera", "Screenshot API", "Rangefinder Camera"),
    ("writeup_doc", "Public Writeup", "Folded Page & Key"),
    ("verifier_seal", "Local Verifier", "Heraldic Check Seal"),
    ("workspace_folder", "Local Workspace", "Tabbed Code Folder"),
]


def list_icons() -> list[str]:
    """Return available icon keys in canonical order."""
    return [key for key, _, _ in ICON_META]


def render_icon(
    name: str,
    x: float,
    y: float,
    size: float,
    *,
    stroke_pt: float | None = None,
    thin_ratio: float = 0.72,
) -> str:
    """Return an SVG <g> placing `name` at top-left (x, y) with width=height=`size` pt."""
    if name not in ICON_BUILDERS:
        raise KeyError(f"Unknown icon '{name}'. Available: {', '.join(list_icons())}")
    if stroke_pt is None:
        # Auto-harmonized contour: ~0.72pt at 13pt, ~0.84pt at 18pt, ~0.97pt at 24pt
        stroke_pt = max(0.66, min(1.80, 0.44 + 0.022 * size))
    scale = size / 24.0
    sw = stroke_pt / scale
    sw_thin = (stroke_pt * thin_ratio) / scale
    inner = "\n  ".join(ICON_BUILDERS[name](sw, sw_thin))
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({scale:.5f})">\n  {inner}\n</g>'


def build_specimen_svg(
    icon_names: list[str] | None = None,
    *,
    title: str = "Petite Editorial Cartoon Icon Specimen (400% Macro + 18pt / 13.5pt Print Scale)",
) -> str:
    """Build 394pt-wide 400%-macro + 18pt / 13.5pt print-scale QA specimen sheet."""
    meta_map = {k: (k, t, sub) for k, t, sub in ICON_META}
    selected = [meta_map[k] for k in (icon_names or list_icons())]

    cols = min(4, max(1, len(selected)))
    rows = (len(selected) + cols - 1) // cols
    cell_w, cell_h = 92.0, 77.0
    gap_x, gap_y = 4.0, 6.0
    start_x, start_y = 7.0, 23.0
    width = max(394.0, 2 * start_x + cols * cell_w + (cols - 1) * gap_x)
    height = start_y + rows * cell_h + max(0, rows - 1) * gap_y + 7.0

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.1f}pt" height="{height:.1f}pt" '
        f'viewBox="0 0 {width:.1f} {height:.1f}">',
        f'<rect x="0" y="0" width="{width:.1f}" height="{height:.1f}" fill="{WHITE}"/>',
        f'<text x="8.0" y="10.5" font-family="{SANS_SVG}" font-size="8.0" font-weight="700" '
        f'fill="{INK}" dominant-baseline="central">{escape(title)}</text>',
        f'<line x1="8.0" y1="18.0" x2="{width - 8.0:.1f}" y2="18.0" stroke="#CBD5E1" stroke-width="0.6"/>',
    ]

    for idx, (key, _title, subtitle) in enumerate(selected):
        r, c = divmod(idx, cols)
        cx0 = start_x + c * (cell_w + gap_x)
        cy0 = start_y + r * (cell_h + gap_y)

        parts.append(
            f'<rect x="{cx0:.2f}" y="{cy0:.2f}" width="{cell_w:.2f}" height="{cell_h:.2f}" '
            f'rx="2.0" fill="{WHITE}" stroke="#DCE3EC" stroke-width="0.6"/>'
        )
        macro_sz = 44.0
        mx, my = cx0 + 7.5, cy0 + 6.5
        parts.append(
            f'<rect x="{mx:.2f}" y="{my:.2f}" width="{macro_sz:.2f}" height="{macro_sz:.2f}" '
            f'fill="none" stroke="#E8EEF5" stroke-width="0.45" stroke-dasharray="2.0 1.5"/>'
        )
        parts.append(render_icon(key, mx, my, macro_sz, stroke_pt=1.65))

        p18_x, p18_y = cx0 + 61.5, cy0 + 8.0
        parts.append(render_icon(key, p18_x, p18_y, 18.0, stroke_pt=0.84))
        parts.append(
            f'<text x="{p18_x + 9.0:.2f}" y="{p18_y + 21.8:.2f}" font-family="{MONO_SVG}" '
            f'font-size="4.6" font-weight="400" fill="#64748B" text-anchor="middle" dominant-baseline="central">18pt</text>'
        )

        p14_x, p14_y = cx0 + 63.8, cy0 + 34.5
        parts.append(render_icon(key, p14_x, p14_y, 13.5, stroke_pt=0.72))
        parts.append(
            f'<text x="{p14_x + 6.75:.2f}" y="{p14_y + 17.5:.2f}" font-family="{MONO_SVG}" '
            f'font-size="4.6" font-weight="400" fill="#64748B" text-anchor="middle" dominant-baseline="central">13.5pt</text>'
        )

        parts.append(
            f'<line x1="{cx0 + 4.0:.2f}" y1="{cy0 + 55.5:.2f}" x2="{cx0 + cell_w - 4.0:.2f}" y2="{cy0 + 55.5:.2f}" '
            f'stroke="#E8EEF5" stroke-width="0.45"/>'
        )
        parts.append(
            f'<text x="{cx0 + cell_w / 2.0:.2f}" y="{cy0 + 62.2:.2f}" font-family="{MONO_SVG}" '
            f'font-size="5.8" font-weight="400" fill="{INK}" text-anchor="middle" dominant-baseline="central">{escape(key)}</text>'
        )
        parts.append(
            f'<text x="{cx0 + cell_w / 2.0:.2f}" y="{cy0 + 70.6:.2f}" font-family="{SANS_SVG}" '
            f'font-size="5.5" font-weight="400" fill="#52606D" text-anchor="middle" dominant-baseline="central">{escape(subtitle)}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def build_macro_strip_svg(icon_names: list[str] | None = None, *, width: float = 394.0) -> str:
    """Build a compact single-row icon strip at exact `width` pt."""
    meta_map = {k: (k, t, sub) for k, t, sub in ICON_META}
    selected = [meta_map[k] for k in (icon_names or list_icons())]
    height = 55.0
    margin, gap = 3.0, 3.0
    n = max(1, len(selected))
    cell_w = (width - 2 * margin - (n - 1) * gap) / n
    icon_sz = min(23.0, cell_w - 8.0)

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.1f}pt" height="{height:.1f}pt" '
        f'viewBox="0 0 {width:.1f} {height:.1f}">',
        f'<rect x="0" y="0" width="{width:.1f}" height="{height:.1f}" fill="{WHITE}"/>',
    ]
    for i, (key, title, _sub) in enumerate(selected):
        x0 = margin + i * (cell_w + gap)
        cx = x0 + cell_w / 2.0
        parts.append(
            f'<rect x="{x0:.2f}" y="2.0" width="{cell_w:.2f}" height="51.0" rx="1.8" '
            f'fill="{WHITE}" stroke="#DCE3EC" stroke-width="0.55"/>'
        )
        parts.append(render_icon(key, cx - icon_sz / 2.0, 5.8, icon_sz, stroke_pt=0.96))
        parts.append(
            f'<text x="{cx:.2f}" y="35.6" font-family="{SANS_SVG}" font-size="5.20" font-weight="700" '
            f'fill="{INK}" text-anchor="middle" dominant-baseline="central">{escape(title)}</text>'
        )
        parts.append(
            f'<text x="{cx:.2f}" y="44.8" font-family="{MONO_SVG}" font-size="3.95" font-weight="400" '
            f'fill="#64748B" text-anchor="middle" dominant-baseline="central">{escape(key)}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def _render_via_cjs(svg_path: Path, pdf_path: Path, fonts_dir: str | None = None) -> None:
    render_cjs = Path(__file__).resolve().parent / "render_svg_to_pdf.cjs"
    node_bin = shutil.which("node")
    if not node_bin:
        raise RuntimeError("`node` executable not found on PATH.")
    cmd = [node_bin, str(render_cjs), "--strict", "--quiet", "--svg", str(svg_path), "--pdf", str(pdf_path)]
    if fonts_dir:
        cmd.extend(["--fonts-dir", fonts_dir])
    env = os.environ.copy()
    env.setdefault("TMPDIR", tempfile.gettempdir())
    res = subprocess.run(cmd, env=env, capture_output=True, text=True, check=True)
    if res.stdout.strip():
        print(res.stdout.strip())


def _rasterize_pdf(pdf_path: Path, png_path: Path, dpi: int) -> None:
    png_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        import pypdfium2 as pdfium

        with pdfium.PdfDocument(str(pdf_path)) as doc:
            doc[0].render(scale=dpi / 72.0).to_pil().save(png_path, format="PNG", optimize=True)
        return
    except ImportError:
        pass
    import pymupdf

    with pymupdf.open(str(pdf_path)) as doc:
        pix = doc[0].get_pixmap(dpi=dpi)
        pix.save(str(png_path))


def main() -> None:
    parser = argparse.ArgumentParser(description="Petite 24x24 editorial cartoon icon specimen CLI.")
    parser.add_argument("--list", action="store_true", help="List available icon keys and exit.")
    parser.add_argument("--specimen", type=Path, help="Output path for 400%-macro + 18pt/13.5pt specimen SVG.")
    parser.add_argument("--strip", type=Path, help="Output path for compact single-row strip SVG.")
    parser.add_argument("--icons", type=str, help="Comma-separated subset of icon keys.")
    parser.add_argument("--render-pdf", type=Path, help="Also render --specimen SVG to vector PDF via Chromium.")
    parser.add_argument("--png", type=Path, help="Also rasterize --render-pdf output to PNG.")
    parser.add_argument("--dpi", type=int, default=360, help="Rasterization DPI for --png (default: 360).")
    parser.add_argument("--fonts-dir", type=str, help="Optional font directory forwarded to render_svg_to_pdf.cjs.")
    args = parser.parse_args()

    if args.list:
        for key, title, sub in ICON_META:
            print(f"{key:18s} | {title:18s} | {sub}")
        return

    chosen = [k.strip() for k in args.icons.split(",") if k.strip()] if args.icons else None

    if not args.specimen and not args.strip:
        parser.error("Specify --list, --specimen <out.svg>, or --strip <out.svg>.")

    if args.specimen:
        args.specimen.parent.mkdir(parents=True, exist_ok=True)
        args.specimen.write_text(build_specimen_svg(chosen), encoding="utf-8")
        print(f"Wrote specimen SVG: {args.specimen}")

    if args.strip:
        args.strip.parent.mkdir(parents=True, exist_ok=True)
        args.strip.write_text(build_macro_strip_svg(chosen), encoding="utf-8")
        print(f"Wrote macro strip SVG: {args.strip}")

    if args.render_pdf:
        if not args.specimen:
            parser.error("--render-pdf requires --specimen <out.svg>.")
        _render_via_cjs(args.specimen, args.render_pdf, fonts_dir=args.fonts_dir)
        print(f"Wrote vector PDF: {args.render_pdf}")
        if args.png:
            _rasterize_pdf(args.render_pdf, args.png, dpi=args.dpi)
            print(f"Wrote raster PNG ({args.dpi} DPI): {args.png}")


if __name__ == "__main__":
    main()
