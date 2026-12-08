# Soshoku 素色

Ink on paper for day and night reading. Soshoku is a family of editor themes colored with traditional Japanese pigments instead of neon, built to stay readable from a sunlit window to a lights-off room.

- **Washi 和紙**: warm parchment (`#E8DEC8`) and soft sumi ink (`#2C2825`), for daylight.
- **Sumi 墨**: the same page with the lamp turned down. Ash-gray paper (`#BDBAB3`) gives off a third less light, with brighter ink (`#403C37`) to match.
- **Ryū 龍**: inspired by wisteria at night in Kyoto. Kanagawa Dragon's grounds and chrome with Soshoku's text and syntax, for a familiar dark editor.

No pure white, no pure black. Washi keeps every colored token above the 4.5:1 WCAG contrast minimum; Sumi brightens its palette for dim-room reading, relaxing colored code to about 3.5:1. Ryū keeps every Soshoku text and syntax color above 4.5:1 on Dragon's `#181616` ground. Body text measures 10.9:1 in Washi and 5.7:1 in Sumi.

**[Live palette and preview →](https://thomasquan.github.io/Soshoku/)**

## Sumi

| Code                                                                | Git diff                                                           |
| ------------------------------------------------------------------- | ------------------------------------------------------------------ |
| ![Soshoku Sumi in Zed, Go source](assets/screenshots/sumi-code.png) | ![Soshoku Sumi in Zed, git diff](assets/screenshots/sumi-diff.png) |

## Washi

| Code                                                                  | Git diff                                                             |
| --------------------------------------------------------------------- | -------------------------------------------------------------------- |
| ![Soshoku Washi in Zed, Go source](assets/screenshots/washi-code.png) | ![Soshoku Washi in Zed, git diff](assets/screenshots/washi-diff.png) |

## Ryū

Kanagawa Dragon's grounds, chrome, diffs and diagnostics, with Soshoku's text and syntax. Screenshots coming soon.

| Pigment         | Role                      | Ryū       |
| --------------- | ------------------------- | --------- |
| Bengara 弁柄    | Constants, tags, headings | `#F66151` |
| Kuchiba 朽葉    | Numbers, attributes       | `#D9A24E` |
| Matsuba 松葉    | Strings                   | `#8FBF6A` |
| Rokushō 緑青    | Types, enums              | `#5FC2AE` |
| Kihada 黄檗     | Functions, links          | `#D98A5B` |
| Ukon 鬱金       | Keywords                  | `#E6C384` |
| Sakura 桜       | Escapes, preprocessor     | `#D9A0A8` |
| Fujiiro 藤色    | Properties                | `#9F94B8` |
| Sumi-iro 墨色   | Body text                 | `#E6E1D6` |
| Hai-iro 灰色    | Comments, muted text      | `#9A948C` |
| Usuzumi 薄墨    | Line numbers, hints       | `#807870` |
| Kuchinashi 梔子 | Selection                 | `#393836` |
| Ground          | Editor background         | `#181616` |
| Chrome          | Sidebar, tabs, status bar | `#12120f` |

Tags use Kanagawa Dragon's surimiOrange `#FFA066`.

## Palette

| Pigment          | Role                      | Washi     | Sumi      |
| ---------------- | ------------------------- | --------- | --------- |
| Bengara 弁柄     | Constants, tags, headings | `#9E4737` | `#944234` |
| Kuchiba 朽葉     | Numbers, attributes       | `#7F5110` | `#7F5110` |
| Matsuba 松葉     | Strings                   | `#4C6A3A` | `#476236` |
| Rokushō 緑青     | Types, enums              | `#35665C` | `#34635A` |
| Ai 藍            | Functions, links          | `#2F5278` | `#365D89` |
| Fuji 藤          | Keywords                  | `#5F4A7C` | `#675087` |
| Kakitsubata 杜若 | Escapes, preprocessor     | `#7A4A6E` | `#7C4B6F` |
| Ai-nezumi 藍鼠   | Properties                | `#476069` | `#465F67` |
| Sumi-iro 墨色    | Body text                 | `#2C2825` | `#403C37` |
| Hai-iro 灰色     | Comments, muted text      | `#5F574D` | `#3D3B38` |
| Usuzumi 薄墨     | Line numbers, hints       | `#7A7164` | `#55524E` |
| Kuchinashi 梔子  | Selection                 | `#D8C39E` | `#CAB98F` |
| Ground           | Editor background         | `#E8DEC8` | `#BDBAB3` |
| Chrome           | Sidebar, tabs, status bar | `#DFD3BA` | `#B4B1AA` |

In Sumi, the Bengara accent (cursor, links, focus borders) stays `#6D3C33`; only the constant/tag/heading syntax brightens to `#944234`.

Every value, with RGB, HSL and measured contrast, is in [`palette.json`](palette.json).

## Install

### Zed

1. Open `zed: extensions`, search for **Soshoku** and install it.
2. Open the theme selector (`cmd-k cmd-t`) and choose **Soshoku Washi**, **Soshoku Sumi** or **Soshoku Ryū**.

To install from source, run `zed: install dev extension` and pick the `zed` folder of this repo.

To follow macOS light and dark mode:

```json
"theme": {
  "mode": "system",
  "light": "Soshoku Washi",
  "dark": "Soshoku Ryū"
}
```

### VS Code

Copy the `vscode` folder into your extensions directory and reload:

```sh
cp -r vscode ~/.vscode/extensions/thomasquan.soshoku-0.2.0
```

Then pick **Soshoku Washi**, **Soshoku Sumi** or **Soshoku Ryū** under _Preferences: Color Theme_. To build a `.vsix` instead, run `npx @vscode/vsce package` inside `vscode/`.

### WezTerm

Copy the schemes into WezTerm's color directory and select one:

```sh
mkdir -p ~/.config/wezterm/colors
cp wezterm/*.toml ~/.config/wezterm/colors/
```

```lua
config.color_scheme = "Soshoku Ryū"
```

zsh, prompts and CLI tools pick their colors from the terminal's ANSI palette, so they follow whichever scheme WezTerm uses.

### Neovim

The colorscheme lives in [ThomasQuan/kickstart.nvim](https://github.com/ThomasQuan/kickstart.nvim) as `colors/soshoku-ryu.lua`. Copy it into your Neovim `colors/` directory and select it:

```lua
vim.cmd.colorscheme 'soshoku-ryu'
```

## Repository layout

| Path           | Contents                                                |
| -------------- | ------------------------------------------------------- |
| `zed/`         | The Zed theme extension (ID `soshoku-theme`).           |
| `vscode/`      | VS Code extension with all three themes.                |
| `wezterm/`     | WezTerm color schemes.                                  |
| `palette.json` | Every pigment with hex, RGB, HSL and measured contrast. |
| `docs/`        | The live palette preview served on GitHub Pages.        |

## License

[MIT](LICENSE)
