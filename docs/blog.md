# Soshoku: an editor palette that reads like paper

Nov 27, 2026 · Thomas Quan

I built Soshoku (素色) so my editor stays calm from sunrise to a dark room. It is a family of 3 themes. Each theme matches one moment of the day. All 3 use traditional Japanese pigment colors instead of neon.

| Theme | Kanji | Moment | Ground |
| --- | --- | --- | --- |
| Washi | 和紙 | Daylight | `#E8DEC8` |
| Sumi | 墨 | Daybreak and sunset | `#BDBAB3` |
| Ryū | 龍 | Dark room | `#181616` |

The themes exist for Zed, VS Code and WezTerm. (Source: `README.md`)

## Why I wanted this

I read code for many hours each day. Most editor themes give me two choices: a bright light theme or a black dark theme. Both have a cost.

- **Glare.** Pure white (`#FFFFFF`) is the brightest object in a dim room. It fights the room.
- **Harsh edges.** Pure black text on pure white gives the strongest edge contrast possible. People often call the effect halation, a glow around the letters. It is widely reported as tiring, but I did not test it. (Source: not verified)
- **Bloom.** Light letters on a black ground can look like they glow. Thin strokes can look washed out.

My goal was one palette family that avoids both extremes. The rule is simple: no pure white and no pure black anywhere.

## The idea: paper and ink

Japanese books and notebooks use cream paper with soft dark ink. The page is matte, so it does not glare. The ink is not fully black, so the edges stay gentle. I wanted my editor to feel like that page.

Three Japanese words carry the whole idea:

- **Washi (和紙)** is traditional Japanese paper. Its natural color is a warm cream.
- **Sumi (墨)** is ink made from soot. It is a soft charcoal, not black.
- **Soshoku (素色)** is the name of the family. I read it as a plain, undecorated color. The word is more often used that way than as "raw fiber". (Source: my guess, not checked against a Japanese color reference)

## Washi: the cream reading tint

Washi is the daylight theme. The ground is a cream, `#E8DEC8`, close to the tint of natural washi. The text is sumi ink, `#2C2825`.

Use it when the room is bright. A sunlit desk, a cafe window or an office all work.

The numbers, calculated from the hex values (Source: `palette.json`):

- Body text contrast is 10.93:1. This is above the 7:1 AAA level, the strictest level of WCAG (Web Content Accessibility Guidelines).
- Every colored code token clears 4.5:1, the WCAG AA minimum for normal text. One exception is the line numbers at 3.59:1. They are reference marks, so I made them quieter on purpose.
- The ground has a relative luminance of 0.74. White has 1.0. The page emits about 26% less light than white. Relative luminance is a calculated brightness value and is not the same as perceived brightness.

## Sumi: the grayscale page for daybreak and sunset

Sumi is Washi with the color taken out. It is the same page in ash-gray paper, `#BDBAB3`, with slightly brighter ink, `#403C37`.

Use it at daybreak and at sunset. The light is soft at those times, and the cream of Washi starts to feel too warm and too bright. Gray paper sits quietly in that light.

### What changed from Washi

- **Less light.** The ground has a luminance of 0.49. That is 33% below the Washi ground and 51% below white.
- **Less yellow.** At full warmth the cream seemed to glow in a dim room. A near-neutral gray with a faint warm tint reads like ash-toned paper.
- **Warm selection.** Selection and hover keep a dimmed cream, so a selected line looks like a highlighter stroke on gray paper. A selection that is only darker would push code colors below the minimum highlight contrast of Zed. Zed would then repaint the text. (Source: my own testing in Zed)
- **Brighter pigments.** Every code color keeps its hue but moves toward the Washi value.

### The trade-off I accepted

Colored code in Sumi measures about 3.5:1, not 4.5:1. Body text is 5.65:1. I accepted lower contrast on colors so they stay clear and do not turn muddy on gray. (Source: `palette.json`)

### What I tried and dropped

1. **Dusk, `#C2B9A8`.** Half-desaturated cream. It still read as yellow.
2. **Hanshi, `#C8C5BE`.** A near-monochrome e-reader page. It was calm, but the code roles were too hard to tell apart.
3. **Three dark grounds** from traditional darks: Keshizumi `#242220`, Kon `#1D2130` and Kurotobi `#2A221F`. All were readable, but a dimmed page fit the idea better than a dark theme.

## Ryū: the dark paper of the wisteria season

Ryū is the dark room theme. The ground is `#181616`. It is a dark paper tone, not a flat black.

The inspiration is the wisteria season in Japan. In spring, wisteria hangs in soft violet clusters over dark gardens. The ground is that quiet garden after sunset. Warm pigments glow against it like lanterns. The wisteria itself stays in the background.

### The wisteria color

Property keys use Fujiiro (藤色), `#9F94B8`. It is a muted lavender.

My first choice for property keys was gray, `#A8A29A`. It blended into the ground. A bright sky blue, `#7FB4CA`, fixed the visibility but clashed with the warm ink. Wisteria gave the keys a clear hue at 6.35:1. Body text is 13.82:1, so keys stay secondary. (Source: `palette.json`)

### Colors

| Role | Pigment | Hex | Contrast |
| --- | --- | --- | --- |
| Body text | Sumi-iro 墨色 | `#E6E1D6` | 13.82:1 |
| Comments, muted text | Hai-iro 灰色 | `#9A948C` | 6.00:1 |
| Keywords | Ukon 鬱金 | `#E6C384` | 10.73:1 |
| Tags | Warm orange | `#FFA066` | not in `palette.json` |
| Functions, links | Kihada 黄檗 | `#D98A5B` | 6.64:1 |
| Types | Rokushō 緑青 | `#5FC2AE` | 8.42:1 |
| Strings | Matsuba 松葉 | `#8FBF6A` | 8.44:1 |
| Numbers | Kuchiba 朽葉 | `#D9A24E` | 7.92:1 |
| Constants | Bengara 弁柄 | `#F66151` | 5.79:1 |
| Escapes | Sakura 桜 | `#D9A0A8` | 8.19:1 |
| Properties | Fujiiro 藤色 | `#9F94B8` | 6.35:1 |
| Line numbers, hints | Usuzumi 薄墨 | `#807870` | 4.15:1 |

Every text and syntax color clears 4.5:1 except line numbers and hints. Those stay faint on purpose. (Source: `palette.json`)

The surfaces are the ground `#181616`, the chrome `#12120f`, raised panels `#1d1c19` and borders and selection `#393836`.

## How I got here

The palette came from 6 steps. I started with AI search answers for Japanese paper and ink tones. I then checked and changed the results by hand.

1. **First research round.** I looked for Japanese paper and ink pairings. The candidates were Kinari (生成り), Torinoko (鳥の子), Usukō (薄香) and Keshizumi (消炭). Each is a cream or charcoal with a soft ink.
2. **Second research round.** I looked for one palette for every light level. It suggested a raw parchment ground with charcoal ink and an iron-oxide red accent.
3. **Measure, do not guess.** I calculated the contrast ratio for each text and syntax color. I darkened comments, ochre, slate and others until they cleared 4.5:1.
4. **Original pigments.** The research gave only the base colors. I chose the code hues myself and took the names from Japanese pigment tradition: Ai (indigo), Fuji (wisteria), Rokushō (verdigris), Matsuba (pine) and others.
5. **A night page.** I tested Washi with the lights off. I compared a warm page, a gray page, an e-ink page and three dark grounds side by side. The gray page won and became Sumi. I first called it "Dusk Gray" and renamed it so the pair reads as paper and ink.
6. **A dark theme.** Ryū came last. It gives the family a true dark room option with the same pigments.

## What I can and cannot claim

Both research rounds were AI search answers. I did not verify them against outside sources. I recalculated every number that comes from a hex value. (Source: `palette.json`)

| Claim | Status | How I say it |
| --- | --- | --- |
| Warm tones reduce eye fatigue | Overstated. Reviews of blue-light filtering have not found clear evidence. (Source: not verified) | Gentler and lower glare. I do not say it prevents strain. |
| The page is about 20% dimmer than white | Measured. It is 26% for Washi. | I quote 26%. |
| Body text on Washi has 11.4:1 contrast | Measured. The real value is 10.93:1. | I quote 10.93:1. |
| Pure black on white causes halation | Plausible and widely reported. Not tested. | A design choice, not a finding. |
| Kuchinashi is a soft gardenia tint | Adapted. The traditional dye is a stronger yellow. | Inspired by kuchinashi. |
| Hex values for traditional colors | Screen approximations. Sources differ. | Suggested screen values, not standards. |

What holds firm: no pure white, no pure black, a matte warm ground, measured contrast on text, and names from real Japanese color traditions.

## Use it

Install steps for Zed, VS Code, WezTerm and Neovim are in the `README.md`. A live palette preview is at <https://thomasquan.github.io/Soshoku/>.

To follow macOS light and dark mode in Zed, add this to your settings:

```json
"theme": {
  "mode": "system",
  "light": "Soshoku Washi",
  "dark": "Soshoku Ryū"
}
```

Zed reloads theme files on save, so edits to the JSON show up live. For daybreak and sunset, switch to Soshoku Sumi by hand in the theme selector.
