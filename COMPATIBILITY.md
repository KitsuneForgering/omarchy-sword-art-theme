# Compatibility

Sword Art Omarchy targets Omarchy 4 and the Quickshell interface. Omarchy 3
and earlier are not supported.

| Omarchy version | Status | Evidence |
|---|---|---|
| 4.0.3–4.0.4 | Previously tested | Earlier shell configuration and screenshots. |
| 4.1–4.5 | Not tested | |
| 4.6.0-1 | Configuration checked | Compared against the installed shell template and QML; automated validation and theme preview run locally. Live UI states are not all visually verified. |

The package validator checks the keys this theme uses, not the entire Omarchy
schema. Machine-wide `~/.config/omarchy/shell.toml` overrides can change the
result. In 4.6, icons are managed separately with `omarchy icons`; the older
`icons.theme` convention and legacy icon hook are not included in this release. Existing user-installed hooks remain under the user's control.
