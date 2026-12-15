(This gonna be in the blog someday for now, it is a draft blog that is publicly visible.)

# Soshoku: an editor palette that reads like paper

| Theme | Kanji | Moment                 | Ground    |
| ----- | ----- | ---------------------- | --------- |
| Washi | 和紙  | Daylight, Bright Light | `#E8DEC8` |
| Sumi  | 墨    | Daybreak, sunset       | `#BDBAB3` |
| Ryū   | 龍    | Dark room              | `#181616` |

The themes exist for Zed, VS Code and WezTerm. (Source: `README.md`)

## Why I wanted this

I built Soshoku (素色) as a theme where you can actually switch from light and dark as time goes by seamlessly.

My workspace involve bright white light environment, daylight environment and pitch black dark environment. Using just a regular black theme (like catpucchino or Dracular) wouldn't cut it as colours would get blend into each other in certain condition. For example, when I was using Catpucchino Mocha, the purple/white/blue would sometime merge into one when I'm working at harsh daylight. Soshoku family theme help to ease that in a sense when you are working in all 3 condition (bright white light, harsh daylight, and dark environment).

- **Glare.** Pure white (`#FFFFFF`) is the brightest object in a dim room. It fights the room.
- **Harsh edges.** Pure black text on pure white gives the strongest edge contrast possible. People often call the effect halation, a glow around the letters. It is widely reported as tiring, but I did not test it. (Source: not verified)
- **Bloom.** Light letters on a black ground can look like they glow. Thin strokes can look washed out.

My goal was one palette family that avoids both extremes. The rule is simple: no pure white and no pure black anywhere.

## The idea: paper and ink

Japanese manga,comic book alike back in the day and now have this retro like paper colour with soft dark ink which makes reading things very gentle. I wanted my editor to feel that way, where I can read things gently without the harsh glare, eges, or bloom from text.

After some research, three Japanese words carry the whole idea:

- **Washi (和紙)** is traditional Japanese paper. Its natural color is a warm cream.
- **Sumi (墨)** is ink made from soot. It is a soft charcoal, not black.
- **Soshoku (素色)** is the name of the family. I read it as a plain, undecorated color. The word is more often used that way than as "raw fiber". (Source: my guess, not checked against a Japanese color reference)

## Washi: the retro reading tint

Washi is the daylight theme for when I'm working in the morning till noon. The ground is a cream, `#E8DEC8`, close to the tint of natural washi. The text is sumi ink, `#2C2825`.

Use it when the room is bright. A sunlit desk, a cafe window or an office all work.

## Sumi: the grayscale page for daybreak and sunset

Sumi is Washi with the color taken out. It is the same page in ash-gray paper, `#BDBAB3`, with slightly brighter ink, `#403C37`.

Use it at daybreak and at sunset. The light is soft at those times, and the cream of Washi starts to feel too warm and too bright. Gray paper sits quietly in that light.

When you are reading in Sumi, it might feel faded but that is the intention when viewing codes at daybreak or sunset or low light room. It reduces your eyes strain and need to focus much.

## Ryū: the dark paper of the wisteria season

This was an after thought when I drafted this theme, I try washi and sumi for day and night work but found it to be still a bit harsh in certain condition (pitch back enviroment).

The question here becomes how do you make white and black not look

Ryū is the dark room theme. The ground is `#181616`. It is a dark paper tone, not a flat black.

The inspiration is the wisteria season in Japan. In spring, wisteria hangs in soft violet clusters over dark gardens. The ground is that quiet garden after sunset. Warm pigments glow against it like lanterns. The wisteria itself stays in the background.

### The wisteria color

Property keys use Fujiiro (藤色), `#9F94B8`. It is a muted lavender.

My first choice for property keys was gray, `#A8A29A`. It blended into the ground. A bright sky blue, `#7FB4CA`, fixed the visibility but clashed with the warm ink. Wisteria gave the keys a clear hue at 6.35:1. Body text is 13.82:1, so keys stay secondary. (Source: `palette.json`)

### Colors

| Role                 | Pigment       | Hex       | Contrast              |
| -------------------- | ------------- | --------- | --------------------- |
| Body text            | Sumi-iro 墨色 | `#E6E1D6` | 13.82:1               |
| Comments, muted text | Hai-iro 灰色  | `#9A948C` | 6.00:1                |
| Keywords             | Ukon 鬱金     | `#E6C384` | 10.73:1               |
| Tags                 | Warm orange   | `#FFA066` | not in `palette.json` |
| Functions, links     | Kihada 黄檗   | `#D98A5B` | 6.64:1                |
| Types                | Rokushō 緑青  | `#5FC2AE` | 8.42:1                |
| Strings              | Matsuba 松葉  | `#8FBF6A` | 8.44:1                |
| Numbers              | Kuchiba 朽葉  | `#D9A24E` | 7.92:1                |
| Constants            | Bengara 弁柄  | `#F66151` | 5.79:1                |
| Escapes              | Sakura 桜     | `#D9A0A8` | 8.19:1                |
| Properties           | Fujiiro 藤色  | `#9F94B8` | 6.35:1                |
| Line numbers, hints  | Usuzumi 薄墨  | `#807870` | 4.15:1                |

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

| Claim                                   | Status                                                                                            | How I say it                                              |
| --------------------------------------- | ------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| Warm tones reduce eye fatigue           | Overstated. Reviews of blue-light filtering have not found clear evidence. (Source: not verified) | Gentler and lower glare. I do not say it prevents strain. |
| The page is about 20% dimmer than white | Measured. It is 26% for Washi.                                                                    | I quote 26%.                                              |
| Body text on Washi has 11.4:1 contrast  | Measured. The real value is 10.93:1.                                                              | I quote 10.93:1.                                          |
| Pure black on white causes halation     | Plausible and widely reported. Not tested.                                                        | A design choice, not a finding.                           |
| Kuchinashi is a soft gardenia tint      | Adapted. The traditional dye is a stronger yellow.                                                | Inspired by kuchinashi.                                   |
| Hex values for traditional colors       | Screen approximations. Sources differ.                                                            | Suggested screen values, not standards.                   |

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
