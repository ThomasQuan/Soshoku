# Soshoku 素色

Ink on paper for day and night reading. Soshoku is a family of editor themes colored with traditional Japanese pigments instead of neon, built to stay readable from a sunlit window to a lights-off room.

- **Washi 和紙**: the cream reading tint of Japanese paper (`#E8DEC8`) with soft sumi ink (`#2C2825`), for daylight.
- **Sumi 墨**: the grayscale version of Washi, for daybreak and sunset. Ash-gray paper (`#BDBAB3`) gives off a third less light than Washi, with brighter ink (`#403C37`) to match.
- **Ryū 龍**: dark, paper-like ground inspired by the wisteria season in Japan, for a dark room.

Don't really like the purple tint from Cappuchino and Dark Grey theme from VSCode, Dracula make me want to stare into the void and generally just don't like the blue from Nord :( so I drafted one with cream yellow tint from manga paper and went from there. Ryu came as a dark theme alternative for when I want to read code in a dark room. Base on dark red tone #181616 in Kyoto.

**[Live palette and preview →](https://thomasquan.github.io/Soshoku/)** · **[Read the story →](docs/blog.md)**

## Sumi

| Code                                                                | Git diff                                                           |
| ------------------------------------------------------------------- | ------------------------------------------------------------------ |
| ![Soshoku Sumi in Zed, Go source](assets/screenshots/sumi-code.png) | ![Soshoku Sumi in Zed, git diff](assets/screenshots/sumi-diff.png) |

## Washi

| Code                                                                  | Git diff                                                             |
| --------------------------------------------------------------------- | -------------------------------------------------------------------- |
| ![Soshoku Washi in Zed, Go source](assets/screenshots/washi-code.png) | ![Soshoku Washi in Zed, git diff](assets/screenshots/washi-diff.png) |

## Ryū

| Code                                                              | Git diff                                                         |
| ----------------------------------------------------------------- | ---------------------------------------------------------------- |
| ![Soshoku Ryu in Zed, Go source](assets/screenshots/ryu-code.png) | ![Soshoku Ryu in Zed, git diff](assets/screenshots/ryu-diff.png) |

## Palette

| Pigment          | Role                      | Washi     | Sumi      | Ryū       |
| ---------------- | ------------------------- | --------- | --------- | --------- |
| Bengara 弁柄     | Constants, tags, headings | `#9E4737` | `#944234` | `#F66151` |
| Kuchiba 朽葉     | Numbers, attributes       | `#7F5110` | `#7F5110` | `#D9A24E` |
| Matsuba 松葉     | Strings                   | `#4C6A3A` | `#476236` | `#8FBF6A` |
| Rokushō 緑青     | Types, enums              | `#35665C` | `#34635A` | `#5FC2AE` |
| Ai 藍            | Functions, links          | `#2F5278` | `#365D89` | `#D98A5B` |
| Fuji 藤          | Keywords                  | `#5F4A7C` | `#675087` | `#E6C384` |
| Kakitsubata 杜若 | Escapes, preprocessor     | `#7A4A6E` | `#7C4B6F` | `#D9A0A8` |
| Ai-nezumi 藍鼠   | Properties                | `#476069` | `#465F67` | `#9F94B8` |
| Sumi-iro 墨色    | Body text                 | `#2C2825` | `#403C37` | `#E6E1D6` |
| Hai-iro 灰色     | Comments, muted text      | `#5F574D` | `#3D3B38` | `#9A948C` |
| Usuzumi 薄墨     | Line numbers, hints       | `#7A7164` | `#55524E` | `#807870` |
| Kuchinashi 梔子  | Selection                 | `#D8C39E` | `#CAB98F` | `#393836` |
| Ground           | Editor background         | `#E8DEC8` | `#BDBAB3` | `#181616` |
| Chrome           | Sidebar, tabs, status bar | `#DFD3BA` | `#B4B1AA` | `#12120f` |

In Sumi, the Bengara accent (cursor, links, focus borders) stays `#6D3C33`; only the constant/tag/heading syntax brightens to `#944234`.

Every value, with RGB, HSL and measured contrast, is in [`palette.json`](palette.json).

Ryū uses Kihada 黄檗 for functions and links, Ukon 鬱金 for keywords, Sakura 桜 for escapes and preprocessor, and Fujiiro 藤色 for properties. Tags use a warm orange, `#FFA066`.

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

## AI Disclaimer

Wanted to throw a disclaimer that the Colour contrast discovery, static page, and original writing where AI generated to speed up the research and development. All revision afterward are hand review and edited to fit the narrative of the colour pallete.

## License

[MIT](LICENSE)
