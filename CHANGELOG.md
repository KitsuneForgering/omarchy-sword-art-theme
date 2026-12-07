# Changelog

Notable changes to this theme, newest first. Versions before 0.4.0 were
informal milestones for readability, not `git tag` references; `0.4.0`
is this project's first tagged release.

## Unreleased

- Add two AI-generated, Aincrad-inspired landscapes with static versions,
  interface-inspired intros, and optional ambient animation loops.
- Match animated effects to the artwork on 4:3, 16:9 and wider displays.
- Update shell tokens for Omarchy 4.6 and soften supported app icon colors.
- Document artwork provenance, motion behavior, display crops and design sources.

## 0.5.0 — 2026-12-04

- Updated for Omarchy 4.6, which no longer reads `icons.theme`: themes ship
  no icons, and the icon set is chosen under Appearance > Icons. Removed
  `icons.theme`.
- Omarchy 4.6 colors its new boot splash and login screen from the palette;
  `unlock.png` now matters only on older releases.
- Removed the unreleased `50-icon-theme` hook. If you installed it from a
  checkout, see "Upgrading from the icon theme hook" in the README.
- Fixed the README install URL, so the theme installs under the name the
  README uses.

## 0.4.0 — 2026-09-14 to 2026-09-16

- Interface screenshots and compatibility notes in the README
  (`docs/screenshots/`).
- `shell.toml` validated against Omarchy's TOML schema and shell
  surface tokens in CI, with a matching unittest suite.
- Launcher now shares the `[menu]` surface instead of a separate one.
- Raised `muted` and `dark_foreground` contrast to WCAG AA (4.5:1+)
  against the `#08090a` background.
- Added an automated WCAG AA contrast gate to `tests/validate-config.py`,
  covering every text/background token pair, including alpha-blended
  highlights.
- Losslessly recompressed every tracked PNG (~80MB → ~72MB repo size).
- Reworked the Plymouth `unlock.png` wordmark with Aincrad-style HUD
  corner brackets and register lines.
- Synced `preview-unlock.png` with the new HUD-framed `unlock.png` so the
  Plymouth theme picker matches the actual unlock screen.
- Added `COMPATIBILITY.md` and a fan-project/unofficial disclaimer in
  the README.
- Added `[polkit]`, `[lock]`, and `[image-picker]` tokens to `shell.toml`,
  extending the carbon/cyan treatment to the auth prompt, lock screen,
  and background picker (new surfaces in Omarchy 4.0.4). Extended
  `tests/validate-config.py`'s schema and contrast checks to match.

## 0.3.0 — 2026-09-06 to 2026-09-12

- Added `tests/validate-config.py` and a CI workflow to run it.
- Reduced dependence on the `bright_*` color tokens.

## 0.2.0 — 2026-08-30

- README rewritten to describe the Aincrad-inspired interface and
  install steps; removed an unused preview asset.

## 0.1.0 — 2026-08-30

- Initial Sword Art Online–themed assets, wallpapers, and README.
