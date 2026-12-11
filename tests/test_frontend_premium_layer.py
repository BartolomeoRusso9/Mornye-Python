"""Static contracts for the progressive Mornye Premium stylesheet."""

from __future__ import annotations

import re
from pathlib import Path

FRONTEND = Path(__file__).resolve().parents[1] / "mornye" / "frontend"
CSS = FRONTEND / "css" / "premium.css"
BOOT = FRONTEND / "boot-head.js"


def test_premium_stylesheet_is_loaded_after_existing_visual_layers() -> None:
    boot = BOOT.read_text(encoding="utf-8")
    assert "css/music.css" in boot
    assert "css/premium.css" in boot
    assert boot.index("css/premium.css") > boot.index("css/music.css")


def test_premium_layer_has_balanced_css_blocks() -> None:
    css = re.sub(r"/\*[\s\S]*?\*/", "", CSS.read_text(encoding="utf-8"))
    assert css.count("{") == css.count("}")


def test_premium_layer_uses_semantic_palette_tokens() -> None:
    css = CSS.read_text(encoding="utf-8")
    assert not re.search(r"#[0-9a-fA-F]{3,8}\b", css)
    assert "var(--ground)" in css
    assert "var(--surface)" in css
    assert "var(--signal-strong)" in css
    assert "var(--rule)" in css
    tokens = (FRONTEND / "css" / "tokens.css").read_text(encoding="utf-8")
    assert "--font-ui:" in tokens
    assert "--font-display:" in tokens
    assert "--font-mono:" in tokens
    assert "var(--font-ui)" in css
    assert "var(--font-mono)" in css


def test_premium_layer_keeps_motion_within_design_token_ceiling() -> None:
    css = CSS.read_text(encoding="utf-8")
    match = re.search(r"--motion:\s*(\d+)ms\s*;", css)
    assert match is not None
    assert int(match.group(1)) <= 120


def test_premium_layer_preserves_accessible_focus_and_reduced_motion() -> None:
    css = CSS.read_text(encoding="utf-8")
    assert ":focus-visible" in css
    assert "@media (prefers-reduced-motion: reduce)" in css


def test_premium_layer_covers_the_primary_app_surfaces() -> None:
    css = CSS.read_text(encoding="utf-8")
    for selector in (
        "#sidebar",
        "#content",
        "#view-home",
        "#view-explore",
        "#view-player",
        "#home-hero",
        "#player-bar",
        "#np-view",
        "#view-settings",
        "#view-queue",
        "#view-stats",
        "#view-local",
        "#view-following",
        "#view-logs",
        "#view-history",
        "#view-radio",
    ):
        assert selector in css
