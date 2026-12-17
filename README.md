<h1 align="center">Soshoku 素色</h1>

<p align="center">
  Ink on paper. Three themes for daylight, dusk, and lights-off coding.
</p>

<p align="center">
  <a href="https://thomasquan.github.io/Soshoku/">Live preview</a>
  ·
  <a href="#themes">Themes</a>
  ·
  <a href="#palette">Palette</a>
  ·
  <a href="#install">Install</a>
</p>

Inspired by the yellow-tinted pages of books and manga I read in the early 2000s. Warm paper, soft dark ink, and that slightly faded look. I wanted my editor to feel a bit like that.

Catppuccin felt too purple for me, Nord too blue, and Dracula felt like staring into the void. Pure black was not what I wanted either. So I started with manga paper and went from there.

**Washi** came first for daylight. **Sumi** followed when I wanted something less bright around sunrise and sunset. **Ryū** came last, because even gray paper was too much with the lights off.

Available for **Zed**, **VS Code**, and **WezTerm**, with **Ryū for Neovim**.

## Themes

### Washi 和紙

**Cream paper · soft ink · daylight**

The one that started it all. A yellow-tinted page with earthy reds, pine greens, indigo, and muted purple. This is what I use near a bright window or under office lights.

Paper `#E8DEC8` · Ink `#2C2825`

| Code | Git diff |
| --- | --- |
| ![Soshoku Washi in Zed, Go source](assets/screenshots/washi-code.png) | ![Soshoku Washi in Zed, git diff](assets/screenshots/washi-diff.png) |

### Sumi 墨

**Ash-gray paper · softer color · daybreak and sunset**

Washi, with the yellow taken out of the page. The same pigment family on a gray background, for when the cream starts feeling too bright.

It looks a little faded. That is the point.

Paper `#BDBAB3` · Ink `#403C37`

| Code | Git diff |
| --- | --- |
| ![Soshoku Sumi in Zed, Go source](assets/screenshots/sumi-code.png) | ![Soshoku Sumi in Zed, git diff](assets/screenshots/sumi-diff.png) |

### Ryū 龍

**Dark red-gray · warm ink · lights off**

The late addition. I tried making Washi and Sumi work at night, but eventually wanted a proper dark theme.

Ryū starts with a near-black, red-tinted background rather than pure black. Orange, gold, green, and a little muted lavender give it a warmer feel.

Paper `#181616` · Ink `#E6E1D6`

| Code | Git diff |
| --- | --- |
| ![Soshoku Ryū in Zed, Go source](assets/screenshots/ryu-code.png) | ![Soshoku Ryū in Zed, git diff](assets/screenshots/ryu-diff.png) |

## Palette

Colors inspired by Japanese pigments, paper, and ink. These are screen interpretations, not exact reproductions of traditional dyes.

Washi and Sumi share Bengara red, Kuchiba ochre, Matsuba green, Rokushō green-blue, Ai indigo, and Fuji purple.

Ryū keeps the reds and greens, with Kihada for functions, Ukon for keywords, Sakura for escapes, and Fujiiro for properties.

<details>
<summary><b>View pigment names and hex values</b></summary>

| Pigment / role | Washi | Sumi | Ryū |
| --- | --- | --- | --- |
| Bengara 弁柄 · constants | `#9E4737` | `#944234` | `#F66151` |
| Kuchiba 朽葉 · numbers | `#7F5110` | `#7F5110` | `#D9A24E` |
| Matsuba 松葉 · strings | `#4C6A3A` | `#476236` | `#8FBF6A` |
| Rokushō 緑青 · types | `#35665C` | `#34635A` | `#5FC2AE` |
| Ai 藍 · functions | `#2F5278` | `#365D89` | — |
| Kihada 黄檗 · functions | — | — | `#D98A5B` |
| Fuji 藤 · keywords | `#5F4A7C` | `#675087` | — |
| Ukon 鬱金 · keywords | — | — | `#E6C384` |
| Kakitsubata 杜若 · escapes | `#7A4A6E` | `#7C4B6F` | — |
| Sakura 桜 · escapes | — | — | `#D9A0A8` |
| Ai-nezumi 藍鼠 · properties | `#476069` | `#465F67` | — |
| Fujiiro 藤色 · properties | — | — | `#9F94B8` |
| Sumi-iro 墨色 · body text | `#2C2825` | `#403C37` | `#E6E1D6` |
| Hai-iro 灰色 · comments | `#5F574D` | `#3D3B38` | `#9A948C` |
| Usuzumi 薄墨 · line numbers, hints | `#7A7164` | `#55524E` | `#807870` |
| Selection · Kuchinashi-inspired in Washi and Sumi | `#D8C39E` | `#CAB98F` | `#393836` |
| Editor background | `#E8DEC8` | `#BDBAB3` | `#181616` |
| Sidebar, tabs, status bar | `#DFD3BA` | `#B4B1AA` | `#12120f` |

Washi and Sumi use Bengara for tags and headings too. Ryū uses a separate warm orange, `#FFA066`, for tags.

Sumi keeps a darker Bengara, `#6D3C33`, for the cursor, links, and focus borders.

</details>

The full palette lives in [`palette.json`](palette.json). For a visual version, open the [live preview](https://thomasquan.github.io/Soshoku/).

## Install

### Zed

1. Open `zed: extensions`, search for **Soshoku**, and install it.
2. Open the theme selector (`cmd-k cmd-t`).
3. Pick **Soshoku Washi**, **Soshoku Sumi**, or **Soshoku Ryū**.

For a source installation, run `zed: install dev extension` and select the `zed` folder.

To follow macOS light and dark mode:

```json
"theme": {
  "mode": "system",
  "light": "Soshoku Washi",
  "dark": "Soshoku Ryū"
}
```

Switch to Sumi manually when you want the gray page.

### VS Code

Copy the `vscode` folder into your extensions directory:

```sh
cp -r vscode ~/.vscode/extensions/thomasquan.soshoku-0.2.0
```

Reload VS Code, then pick **Soshoku Washi**, **Soshoku Sumi**, or **Soshoku Ryū** under **Preferences: Color Theme**.

To build a `.vsix` package instead, run this inside `vscode/`:

```sh
npx @vscode/vsce package
```

### WezTerm

Copy the schemes into your colors directory:

```sh
mkdir -p ~/.config/wezterm/colors
cp wezterm/*.toml ~/.config/wezterm/colors/
```

Then choose one in your WezTerm configuration:

```lua
config.color_scheme = "Soshoku Ryū"
```

Use `"Soshoku Washi"` or `"Soshoku Sumi"` for the light variants.

Prompts and command-line tools that use the terminal palette follow the selected scheme.

### Neovim

Ryū lives in [ThomasQuan/kickstart.nvim](https://github.com/ThomasQuan/kickstart.nvim) as `colors/soshoku-ryu.lua`.

Copy it into your Neovim `colors/` directory, then select it:

```lua
vim.cmd.colorscheme 'soshoku-ryu'
```

## AI disclaimer

AI helped with the initial color research, preview page, and original writing. I reviewed and edited the results by hand to fit the palette and my own experience using it.

## License

[MIT](LICENSE)
