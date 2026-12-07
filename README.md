# Sword Art Omarchy

An [Omarchy](https://omarchy.org/) theme inspired by Season 1 of Sword Art
Online: dark panels, cyan "Link Start" accents, and original AI-generated
landscapes viewed from within Aincrad.

| Terrace | Forest path |
|---|---|
| ![A terrace overlooking a valley and distant town beneath an Aincrad level](backgrounds/1-terraco.png) | ![A forest path toward a settlement beneath an Aincrad level](backgrounds/2-floresta.png) |

The images above are still artwork. Each scene also has a separate animated
wallpaper with subtle environmental effects. Use `omarchy theme bg-switcher`
to choose between the still and animated versions. **A selected video keeps
looping when background intros or global animations are disabled**; select its
still counterpart to stop the motion.

## System interface

`shell.toml` adds an Aincrad-inspired interface to Omarchy versions with
support for shell surface themes:

- Pale, translucent notification cards and tooltips with dark text.
- Thin borders with a stronger left edge on menus, launcher, and popups.
- Cyan hover, keyboard focus, and selection treatments on dark controls.
- An HP-inspired green notification lifetime indicator; critical alerts
  retain their red urgency color.
- The polkit auth prompt, lock screen, and background/theme picker also
  carry the carbon/cyan treatment, with the same HP-red error state.

The terminal palette stays dark. Shell geometry follows Omarchy's components;
the theme does not add custom HUD widgets or change window-manager settings.

## Historical interface screenshots

The following screenshots show the earlier design, not the landscapes above.
Captured on Omarchy **4.0.3-1**, at **1920×1080**, with the repository's
`shell.toml` applied. The local shell override sets `[font] base-size = 14`;
bar layout and installed applications reflect the capture machine.

![Overview: bar, menu, launcher and notification over the theme wallpaper](docs/screenshots/overview.png)

The overview above is a composite: real crops of the bar, menu, launcher, and
notification from the captures below, placed over the theme wallpaper.

| Desktop and bar | Main menu |
|---|---|
| ![Desktop and bar](docs/screenshots/desktop.png) | ![Main menu with cyan selection](docs/screenshots/menu.png) |

| Application launcher | Demonstration notification |
|---|---|
| ![Application launcher](docs/screenshots/launcher.png) | ![Pale notification card](docs/screenshots/notification.png) |

These captures show the desktop, menu selection, launcher, and normal
notification surface. Critical urgency, tooltips, and the lifetime animation
still require separate visual verification.

## Install

This theme targets **Omarchy 4 (Quattro)** and its Quickshell interface.
The shell tokens were checked against the installed **4.6.0-1** source;
earlier version coverage is documented separately. Omarchy 3 and older are not supported by this package.
See the [upstream Quattro overview](https://github.com/omacom/omarchy/pull/6231)
for the shell transition, and [COMPATIBILITY.md](COMPATIBILITY.md) for
which Omarchy versions have actually been checked.

Check your installed version with `omarchy version`, then install:

```bash
omarchy theme install https://github.com/KitsuneForgering/omarchy-sword-art-theme
```

Omarchy derives the name `sword-art` from this URL. Its installer replaces an
existing theme directory with that name; back up any local changes before
reinstalling.

On Omarchy 4.6, menu and application grid surfaces use `[menu]`; the theme
also supplies `[launcher]` values matching the current template. Machine-wide
overrides in `~/.config/omarchy/shell.toml` take precedence.

## Palette

| | |
|---|---|
| Background | `#08090a` |
| Panel | `#16181b` |
| Accent (cyan) | `#3ee8ff` |
| Foreground | `#e9f2f5` |
| HP (red) | `#ff3b5c` |
| MP (blue) | `#4f8dff` |

## Icons

Omarchy 4.6 manages its app icon set separately from themes. Choose one with
`omarchy icons list` and `omarchy icons set <name>`; compatible icon templates
are colored from this theme's palette. The Papercraft icon roles use muted
steel-cyan and rose while the interface keeps the brighter Link Start accent.
GTK uses Adwaita icons in 4.6.

### Upgrading from the old icon hook

Earlier versions offered an optional `50-icon-theme` hook. It is no longer
included in the theme and can conflict with Omarchy 4.6's icon sets. If you
installed it previously, inspect `~/.config/omarchy/hooks/theme-set.d/50-icon-theme`
before deciding whether to disable or remove it. The older hook could also
create links and state under `~/.local/share/icons/.omarchy-theme-icons/` and
`~/.local/state/omarchy/icon-theme-farm/`; review those paths before cleaning
up anything, since they are part of your existing configuration.

The `papirus-icon-theme` package is no longer required by this theme. Keep it
if another theme or application uses it.

## Backgrounds

Two original AI-generated scenes place the viewer inside an imagined Aincrad:

- `1-terraco.png`: a stone terrace looking over a valley and distant town.
- `2-floresta.png`: a forest path facing a settlement and the next floor above.

Both use foreground, middle distance, and distant layers to suggest a place
one can inhabit, rather than a view of the fortress from outside. They are
artistic interpretations, not recreations of specific anime frames. See
[ARTWORK.md](docs/ARTWORK.md) for sources, generation prompts and limitations.

Each still is 1920 × 1080, enlarged from an AI-generated 1672 × 941 source;
enlarging does not add native detail. Omarchy fills each monitor while
preserving image proportions, cropping the edges when needed. At 800 × 600,
the 16:9 still is center-cropped to 4:3; at 1600 × 900 and 1920 × 1080 it
fits the display ratio. Different aspect ratios on multiple monitors may
show different parts of the same image.

Each still has a matching short intro in `backgrounds/intros/`. Intros run
when the background is selected if they and Hyprland animations are enabled;
the still remains when animations are disabled. Control intros with:

```bash
omarchy theme bg intro enable
omarchy theme bg intro disable
```

The two `*-animado.mp4` files are separate, continuously looping wallpapers.
They keep the viewpoint fixed while small, slow atmospheric effects move
locally; their motion is an interpretation inspired by Aincrad, not a claim
about the anime's original animation. Choose a still or a loop with
`omarchy theme bg-switcher`, or cycle with `omarchy theme bg next`.

**A selected video loop continues even when global animations or background
intros are disabled.** Select its still counterpart for a truly static
background. The theme does not change your monitor, display scale or global
animation preferences. Earlier original artwork is retained in
`legacy-backgrounds/` and `legacy-generated-art/`, outside the wallpaper rotation.

## Fan project

Sword Art Omarchy is an unofficial, non-commercial fan project. It is not
affiliated with, endorsed by, or produced in association with Reki
Kawahara, ASCII Media Works, A-1 Pictures, Aniplex, or any other rights
holder of the *Sword Art Online* franchise. "Sword Art Online," "Aincrad,"
and related names and marks are trademarks of their respective owners,
used here only to describe the visual inspiration for this theme. This
repository includes AI-generated artwork and grants no rights to any *Sword Art Online* trademark or copyrighted asset.

## Development

Run the package checks locally with **Python 3.11+**, **ImageMagick**,
and **ShellCheck** installed:

```bash
shellcheck tests/validate-theme.sh
python3 -m unittest discover -s tests -p 'test_*.py'
bash tests/validate-theme.sh
```

GitHub Actions runs the same validation on every push and pull request.
The checks cover TOML parsing, the semantic palette, required shell sections,
unknown keys, color formats, alpha ranges, border widths, and image formats.
The shell validator covers the subset used by this theme; extend its schema
when adding new supported Omarchy tokens.


### Visual verification

Automated checks do not verify rendering. The interface screenshots above
record the captured states; the artwork previews are not UI evidence.
Before adding screenshots or publishing a visual update:

1. Apply the repository version of the theme and record `omarchy version`.
2. Check the bar, application launcher, menus, and popups, including mouse
   hover, keyboard focus, and selected items.
3. Check normal and critical notifications: pale cards, legible dark text,
   a green lifetime indicator, and preserved red urgency. Check tooltips too.
4. Record any machine-wide shell overrides. Capture only the intended UI,
   with no private windows or notification content, into `docs/screenshots/`.
5. Embed the screenshots here with captions naming the surface and Omarchy
   version. Keep the existing picker previews as artwork.
