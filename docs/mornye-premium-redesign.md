# Mornye Premium — complete GUI redesign

Status: in progress — Phase 0 source audit completed; Phase 1 typography tokens/styleguide and Phase 2 shell/shared styling integrated; first styling pass covers all 11 static `view-*` routes. Runtime visual QA, state-by-state polish and regression validation remain open.
Target branch: `redesign/premium-complete`
Base: `main`
Scope: complete visual and UX redesign of the GUI in `mornye/frontend/`.

## Product direction

Mornye should feel like a carefully art-directed premium desktop music product: calm, tactile, editorial, music-first, and unmistakably its own. Use Apple Music, Plexamp, and TIDAL as quality references, not as templates to copy.

The redesign is a complete pass over the interface and user experience. It is not a backend rewrite and it is not a framework migration.

## Non-negotiable constraints

- Preserve the Python download engine, provider/extension system, API contracts, persistence formats, and existing user data.
- Preserve the current desktop (pywebview) and browser/PWA modes.
- Keep the existing HTML/CSS/vanilla-JS architecture unless a narrowly scoped change is proven necessary.
- Preserve DOM IDs, data attributes, event hooks, bridge methods, and JS contracts consumed by `app.js` and the Python bridge. Check `tests/test_frontend_dom_contract.py` and its inventory before changing markup.
- Do not silently remove settings, workflows, keyboard shortcuts, or accessibility behavior.
- Do not add a build step or runtime dependency just for visual polish.
- Work on this branch only. Do not commit to `main` or merge automatically.
- Never replace screenshot baselines merely to make a failing visual test green. Review intentional diffs and record why they changed.

## Design principles

1. **Music is the content.** Artwork, artist, album, track, and playback state lead; chrome and metadata support them.
2. **Quiet hierarchy.** Strong page titles, clear section rhythm, restrained labels, readable secondary text, and generous but purposeful spacing.
3. **Warm premium surfaces.** Deep charcoal rather than absolute black; nuanced light surfaces; subtle separators; restrained depth; no gratuitous glass, gradients, or glow.
4. **One purposeful accent.** Use the accent to communicate selection, playback, progress, and primary actions—not to decorate every control.
5. **Artwork-led color.** Album art may influence contextual player/album surfaces, but must never compromise text contrast or consistency.
6. **Consistent interaction language.** Buttons, menus, fields, dialogs, popovers, toasts, empty states, loading states, and errors share a coherent component grammar.
7. **Responsive by design.** Desktop is the primary canvas; narrow windows and phone widths get deliberate layouts, not squeezed desktop columns.
8. **Accessible and calm.** Keyboard navigation, visible focus, semantic controls, reduced motion, contrast, and useful feedback are first-class.

## Visual direction

- Typography: a high-quality system sans/display face for interface and editorial hierarchy; reserve monospace for technical values, paths, IDs, sample rates, bit depth, and diagnostics.
- Palette: layered charcoal/graphite dark theme and soft neutral light theme, with semantic text/surface/border/status tokens and a configurable restrained accent.
- Shape: moderate radii and consistent control heights; avoid both sharp utilitarian defaults and excessive pill styling.
- Depth: mostly flat surfaces with fine borders; elevation reserved for overlays, menus, and dialogs.
- Motion: short, subtle transitions for navigation, hover, selection, queue changes, and player state; respect `prefers-reduced-motion`.
- Iconography: one consistent stroke/weight system and consistent optical sizing.
- Density: compact enough for a desktop utility, spacious enough to feel premium. Offer clear density behavior where existing preferences require it.

## Screen inventory to audit and redesign

Audit every reachable GUI view and meaningful state, including at minimum:

- App shell: titlebar, sidebar/navigation, collapsed navigation, responsive navigation, player bar, download dock.
- Home: URL/search entry, album/playlist/artist/track detail, search results, recent items, selection and fetch states.
- Explore: source/feed selection, sections, artwork grids, loading, empty and provider-error states.
- Library and local files: songs/albums/artists, folder selection, scan progress, missing artwork, empty library.
- Player and Now Playing: playback controls, queue context, artwork, metadata, lyrics (line and word synced), device/output states.
- Queue and downloads: staged items, active jobs, progress, paused, completed, failed, retry, batch actions.
- History/fetches, Following, Stats, Logs.
- Settings: every category and subsection, extension configuration, profiles, network destinations, appearance, status and advanced controls.
- Shared overlays: dialogs, confirmations, context menus, drawers, toasts, tooltips, empty/loading/error states.

Do not assume the names above exactly match current navigation; discover the actual routes, DOM, and JS view-switching logic before implementation.

## Work plan

### Phase 0 — Baseline and contract audit
- Confirm the exact base commit and inspect current branch history.
- Run the existing test suite and visual capture tooling where the environment permits.
- Inventory views, settings sections, overlays, responsive breakpoints, theme/accent/density preferences, and user-facing interactions.
- Map each DOM ID/data attribute/handler to its JS/Python consumer.
- Capture representative desktop, narrow-window, and phone screenshots in dark and light themes.
- Record known visual defects and untested states. Do not change product behavior in this phase.

### Phase 1 — Design system
- Define semantic color, typography, spacing, radius, border, elevation, motion, and sizing tokens.
- Decide the typography roles: interface/display sans plus monospace for technical data.
- Define component specifications and states for buttons, fields, segmented controls, navigation, cards, rows, menus, dialogs, toasts, badges, artwork placeholders, progress, and empty states.
- Build/extend the styleguide using the actual production tokens and components.
- Verify dark/light themes, accents, contrast, focus, reduced motion, and responsive behavior before applying broadly.

### Phase 2 — App shell and shared components
- Redesign titlebar, sidebar, navigation groups, responsive navigation, player bar, and download dock.
- Implement shared component primitives and remove inconsistent one-off styling where safe.
- Keep DOM contracts and runtime behavior intact.

### Phase 3 — Screen redesign
- Redesign each screen from the inventory, one view at a time.
- Start with Home and the album/detail flow, then Player/Now Playing, Library/Explore, Queue/Downloads, and remaining utility/settings views.
- For every view, cover loading, empty, success, error, disabled, hover, focus, selected, and narrow layouts where applicable.
- Revisit information architecture in Settings without deleting or hiding capabilities.

### Phase 4 — UX polish and consistency
- Review navigation clarity, action priority, feedback, discoverability, keyboard behavior, and error recovery.
- Remove redundant messages and duplicate actions only when confirmed as redundant behavior, not merely visually similar.
- Add restrained motion and transitions; preserve reduced-motion support.
- Check localization/long labels and realistic content lengths.

### Phase 5 — Regression and release readiness
- Run Python tests, frontend DOM-contract tests, lint/type checks, and visual capture/compare tooling.
- Manually exercise the desktop bridge and browser/PWA mode.
- Check dark/light, accent variants, collapsed sidebar, resizing, phone layout, and all high-risk flows.
- Review every screenshot diff. Update baselines only for reviewed, intentional changes.
- Summarize changed files, behavior preserved, tests run, known gaps, and remaining work in the pull request.

## Definition of done

- Every reachable GUI screen has the same coherent premium visual language.
- The interface is clearly improved at normal desktop size and remains intentional at narrow sizes.
- Dark and light themes are equally finished.
- Core music workflows and all existing settings remain functional.
- DOM/API/bridge contracts remain compatible.
- No known regression in download, playback, queue, library, extension, or web-mode behavior.
- Automated checks pass, and visual diffs have been reviewed rather than blindly accepted.

## Implementation discipline

Make small, reviewable commits by phase and view. Prefer deleting obsolete CSS only after proving it is unused and confirming computed-style behavior. Avoid broad selector rewrites, mass markup changes, and speculative component abstractions. When a visual choice conflicts with a functional contract, preserve the contract and redesign around it.
