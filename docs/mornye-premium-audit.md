# Mornye GUI — initial source audit

Audit date: 2026-12-11
Audited ref: `main`
Redesign branch: `redesign/premium-complete`

This is a source-level audit. The repository was inspected through GitHub source access; the application and test suite were not executed in this audit. Runtime observations and screenshot-based judgments are therefore intentionally left open.

## Current frontend shape

- Desktop shell: Python entry point and pywebview; the same frontend also supports browser/PWA mode.
- Frontend: HTML + classic JavaScript files sharing a global scope; no bundler or frontend framework.
- Main markup: `mornye/frontend/index.html`.
- Startup: `boot-head.js` loads production stylesheets; `boot-tail.js` loads the split application scripts.
- Core application logic: `app.js`, with feature scripts for areas such as albums, library, queue, player, settings, search, radio, extensions, and services.
- Production styling is already split into shell/shared files and per-view files under `css/views/`.
- Existing visual regression infrastructure: `tests/visual/capture_gui.py` and baseline images under `tests/visual/baseline/gui`.
- Existing structural safety net: `tests/test_frontend_dom_contract.py` plus `tests/frontend_dom_contract.json`.

## Useful foundations already present

1. **Semantic token source.** `mornye/branding_tokens.py` generates `css/tokens.css`; `tests/test_brand_tokens.py` checks token usage and contrast pairs.
2. **Theme and appearance support.** Dark/light themes, accents, density, and interface style are applied before/after startup by the boot scripts and app logic.
3. **View-level CSS separation.** The current loader includes dedicated stylesheets for Home, Queue, Settings, Local, Following, Explore, Stats, Player, and Logs, alongside layout, feedback, legacy, utilities, and the optional music look.
4. **Visual testing.** The capture tool covers desktop, tablet-like, and phone widths in dark and light themes, with a compare mode.
5. **DOM contract tests.** IDs, handlers, and script dependencies are explicitly guarded; this is essential because the frontend uses global functions and markup-bound handlers.
6. **A component/styleguide experiment.** `css/base.css`, `css/components.css`, and `docs/styleguide.html` define a more semantic token-based component vocabulary.

## Initial design-system gaps to investigate

- The production loader currently loads the view stylesheets and legacy compatibility layer, but does not load `base.css` or `components.css`. The component vocabulary is therefore a reference/styleguide foundation, not yet the shared production component layer.
- Existing production screens still rely on a large set of established class names and view-specific styling. A redesign must map those patterns to reusable component contracts gradually, rather than doing a risky global markup rewrite.
- The current console token typography is JetBrains Mono across the interface. The music-style tokens use a system sans stack and larger editorial headings. For the premium direction, use a sans family for interface and display hierarchy, retaining monospace for technical values and diagnostics.
- The codebase supports multiple appearance preferences. The redesign must preserve user choices and migrations; do not force a new style or reset saved settings as a shortcut.
- The existing styleguide and production sheets need to converge: components should be documented using the same tokens and states that production views actually consume.
- The source contains both a console-oriented look and a music-oriented look. The redesign decision is to deliver one coherent premium product language across the app, while preserving compatibility with existing saved appearance preferences during migration.

## Contract and regression risks

- `index.html` contains IDs and `data-on*` hooks consumed by the JavaScript global scope.
- `app.js` and feature scripts create markup dynamically; static HTML inspection alone is insufficient to identify every component/state.
- The Python bridge and web shim are part of the GUI's behavior. Visual changes must not alter bridge method names or web-mode behavior.
- Settings and extension forms include dynamically generated controls and provider-specific fields. Their behavior and validation must survive restyling.
- Player/Now Playing includes synchronized lyrics, artwork-derived surfaces, playback state, queue behavior, and system integration. It needs dedicated state-by-state visual QA.
- CSS is loaded in a deliberate order. Reordering or deleting sheets can change specificity and cascade behavior even when individual declarations appear redundant.

## Recommended implementation sequence

1. Complete a live view/state inventory from `index.html`, script-generated markup, and view-switching functions.
2. Capture and inspect the current application at the existing visual-test viewport/theme matrix.
3. Finalize the premium tokens and typography in the generator source, not by hand-editing generated `tokens.css`.
4. Bring the production component primitives and styleguide into alignment; do not load unused component CSS until its reset/selector impact is understood.
5. Redesign the app shell and a small set of high-value shared primitives.
6. Migrate one view at a time, beginning with Home/detail and Player/Now Playing, then Library/Explore and operational views.
7. Run DOM-contract, token, Python, and visual-regression checks after each meaningful slice.

## Explicitly not concluded yet

- No claim is made about which screens look worst in a live run; screenshots have not been rendered and reviewed here.
- No claim is made that the test suite currently passes; it has not been run.
- No frontend framework migration is proposed.
- No Python engine, REST API, extension contract, or persistence changes are proposed.


## Implementation progress — 2026-12-11

The first production-facing visual layer is now implemented on
`redesign/premium-complete`:

- Added `mornye/frontend/css/premium.css`, loaded after the existing console
  and music styles from `boot-head.js`.
- Applied a shared typography, spacing, radius and surface system across the
  shell, navigation, Home, cards, forms, queue/history, Settings, Stats,
  local files, Following, Logs, persistent player and Now Playing.
- Kept the existing theme and accent variables as the source of colour, so
  stored appearance choices continue to flow through the semantic tokens.
- Kept the existing HTML structure, IDs, event handlers, JavaScript globals,
  Python bridge, and persistence untouched.

Static checks performed against the committed stylesheet:
- CSS braces are balanced.
- No hard-coded colour literals or direct primitive palette references were
  introduced; the layer consumes the existing semantic tokens.
- The stylesheet is wired after `music.css`, so its shared refinements win
  over both existing interface styles.

Not yet verified: browser rendering, desktop pywebview rendering, mobile/PWA
rendering, screenshot diffs, and the Python test suite. These require running
the application and its tests; they must not be described as passing yet.
