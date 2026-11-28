# Soshoku 素色

Ink on paper for day and night reading. Soshoku is a pair of editor themes colored with traditional Japanese pigments instead of neon, built to stay readable from a sunlit window to a lights-off room without switching to a dark theme.

- **Washi 和紙**: warm parchment (`#E8DEC8`) and soft sumi ink (`#2C2825`), for daylight.
- **Sumi 墨**: the same page with the lamp turned down. Ash-gray paper (`#BDBAB3`) gives off a third less light, with deeper ink (`#1F1D1B`) to match.

No pure white, no pure black, and every color that carries meaning clears the 4.5:1 WCAG contrast minimum against its ground. Body text measures 10.9:1 in Washi and 8.7:1 in Sumi.

**[Live palette and preview →](https://thomasquan.github.io/Soshoku/)**

## Sumi

| Code | Git diff |
| --- | --- |
| ![Soshoku Sumi in Zed, Go source](assets/screenshots/sumi-code.png) | ![Soshoku Sumi in Zed, git diff](assets/screenshots/sumi-diff.png) |

## Washi

| Code | Git diff |
| --- | --- |
| ![Soshoku Washi in Zed, Go source](assets/screenshots/washi-code.png) | ![Soshoku Washi in Zed, git diff](assets/screenshots/washi-diff.png) |

## Palette

| Pigment | Role | Washi | Sumi |
| --- | --- | --- | --- |
| Bengara 弁柄 | Accent, cursor, constants | `#9E4737` | `#6D3C33` |
| Kuchiba 朽葉 | Numbers, attributes | `#7F5110` | `#61431A` |
| Matsuba 松葉 | Strings | `#4C6A3A` | `#3D4E32` |
| Rokushō 緑青 | Types, enums | `#35665C` | `#314F49` |
| Ai 藍 | Functions, links | `#2F5278` | `#334B65` |
| Fuji 藤 | Keywords | `#5F4A7C` | `#514363` |
| Kakitsubata 杜若 | Escapes, preprocessor | `#7A4A6E` | `#5D4056` |
| Ai-nezumi 藍鼠 | Properties | `#476069` | `#3D4C51` |
| Sumi-iro 墨色 | Body text | `#2C2825` | `#1F1D1B` |
| Hai-iro 灰色 | Comments, muted text | `#5F574D` | `#3D3B38` |
| Usuzumi 薄墨 | Line numbers, hints | `#7A7164` | `#55524E` |
| Kuchinashi 梔子 | Selection | `#D8C39E` | `#CAB98F` |
| Ground | Editor background | `#E8DEC8` | `#BDBAB3` |
| Chrome | Sidebar, tabs, status bar | `#DFD3BA` | `#B4B1AA` |

Every value, with RGB, HSL and measured contrast, is in [`palette.json`](palette.json).

## Install

### Zed

Until it is published to the Zed extension registry, install it as a dev extension:

1. Clone this repo.
2. In Zed, run `zed: install dev extension` from the command palette and pick the `zed` folder inside the clone.
3. Open the theme selector (`cmd-k cmd-t`) and choose **Soshoku Washi** or **Soshoku Sumi**.

Or copy `zed/themes/soshoku.json` into `~/.config/zed/themes/`.

To follow macOS light and dark mode:

```json
"theme": {
  "mode": "system",
  "light": "Soshoku Washi",
  "dark": "Soshoku Sumi"
}
```

### VS Code

Copy the `vscode` folder into your extensions directory and reload:

```sh
cp -r vscode ~/.vscode/extensions/thomasquan.soshoku-0.1.0
```

Then pick **Soshoku Washi** or **Soshoku Sumi** under *Preferences: Color Theme*. To build a `.vsix` instead, run `npx @vscode/vsce package` inside `vscode/`.

### WezTerm

Copy the schemes into WezTerm's color directory and select one:

```sh
mkdir -p ~/.config/wezterm/colors
cp wezterm/*.toml ~/.config/wezterm/colors/
```

```lua
config.color_scheme = "Soshoku Sumi" -- or "Soshoku Washi"
```

zsh, prompts and CLI tools pick their colors from the terminal's ANSI palette, so they follow whichever scheme WezTerm uses.

## Repository layout

| Path | Contents |
| --- | --- |
| `zed/` | The Zed theme extension (ID `soshoku-theme`). This is the source of truth for every color. |
| `vscode/` | VS Code extension with both themes. |
| `wezterm/` | WezTerm color schemes. |
| `palette.json` | Every pigment with hex, RGB, HSL and measured contrast. |
| `docs/` | The live palette preview served on GitHub Pages. |

When a color changes in `zed/themes/soshoku.json`, update the same value in the VS Code themes, the WezTerm schemes, `palette.json` and `docs/palette.js`.

## Design notes

- **Why not a dark theme at night?** What helps in a dark room is less light, not inverted colors. Light letters on a dark ground can bloom in a dim room, so Sumi keeps dark ink on paper and lowers the paper's brightness instead.
- **Why gray at night?** A fully warm cream still reads as a glowing yellow page with the lights off. Sumi's paper is near-neutral with a faint warm tint, while selection and hover keep Washi's cream so highlights stay warm.
- **Why is the Sumi selection so light?** It is set to the same brightness as the page and differs by hue alone, like a highlighter stroke. A darker selection would drop code colors below Zed's minimum highlight contrast, and Zed would then repaint them in a lighter color.
- **Names.** Pigment names come from the traditional Japanese color vocabulary. The hex values are screen interpretations, not standards: traditional colors vary between sources.

## License

[MIT](LICENSE)
