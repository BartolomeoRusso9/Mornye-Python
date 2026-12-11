# Mornye Premium — implementation and validation log

Branch: `redesign/premium-complete`
Base: `main`
Last updated: 2026-12-11

## Delivered in this slice

- Added `mornye/frontend/css/premium.css` as a progressive, shared visual layer.
- Loaded it after the existing console and music styles from `mornye/frontend/boot-head.js`.
- Added generated `font-ui`, `font-display`, and `font-mono` tokens in `mornye/branding_tokens.py` and updated the generated `css/tokens.css`; retained the legacy mono `font` token for compatibility.
- Updated `docs/styleguide.html` to load the production premium layer and demonstrate the three typography roles.
- Introduced a system-sans interface/display hierarchy while keeping technical diagnostics in the JetBrains Mono token.
- Refined shell/titlebar/sidebar/navigation, Home hero/search, artwork cards and track rows, Settings, Queue/History, Stats, Local files, Following, Logs, Radio/Podcasts/Audiobooks, persistent player and Now Playing.
- Added visible keyboard focus treatment and a reduced-motion override.
- Used existing semantic theme/accent variables for surfaces, borders, text and status; no new hard-coded palette was introduced.
- Left HTML IDs, data attributes, inline event contracts, JavaScript, Python bridge, provider APIs, and persistence untouched.

## Validation performed

Source-level checks:
- Confirmed the premium stylesheet is referenced by `boot-head.js` after the existing `music.css` layer.
- Confirmed CSS block braces are balanced.
- Confirmed the new layer contains no literal colour values or direct primitive palette references.
- Added `tests/test_frontend_premium_layer.py` to guard stylesheet load order, balanced blocks, semantic colours, motion ceiling, accessibility hooks, and primary screen coverage.
- Aligned the shared motion duration with the repository's 120ms motion-token ceiling.
- Added static tests for generated typography token use and the stylesheet's load/accessibility contracts; they enumerate every `view-*` route currently present in `index.html`.
- Removed one stale artwork ID selector after checking the markup.

## Validation still required

The GitHub source-editing session cannot launch pywebview, a browser session, or the local Python test environment. Therefore these checks are not claimed as passing:

- `pytest` including `tests/test_frontend_dom_contract.py`, token tests, and visual tests.
- Ruff, Black, mypy, and package build.
- Desktop pywebview rendering on supported operating systems.
- Browser/PWA rendering and service-worker behavior.
- Screenshot capture/compare across dark/light and desktop/tablet/phone breakpoints.
- Manual playback, queue, downloads, extensions, local library, settings, and keyboard workflows.

## Release gate

Keep this pull request in draft until CI and the visual/manual review above have been completed. Do not merge automatically. Any screenshot baseline update must be tied to a reviewed, intentional visual change.

## Current static view inventory

A final source sweep of `index.html` found 11 static view roots: Home, Explore, Logs, Player, Local, Following, Stats, Settings, Queue, Radio and History. The premium layer and its static contract test now explicitly cover all 11. Dynamic states and script-generated detail surfaces still need runtime screenshot and interaction review.
