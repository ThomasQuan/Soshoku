#!/usr/bin/env python3
"""Build every Soshoku port from the Zed theme, which is the single source of truth.

    python3 scripts/build.py

Reads  themes/soshoku.json
Writes palette.json, docs/palette.js, vscode/themes/*.json, wezterm/*.toml
"""
import colorsys
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "themes" / "soshoku.json"
REPO_URL = "https://github.com/ThomasQuan/Soshoku"

# Swatches shown on the palette page, in display order: (id, name, kanji, role, zed key)
SWATCHES = [
    ("bengara", "Bengara", "弁柄", "Accent, cursor, constants", "syntax.constant"),
    ("kuchiba", "Kuchiba", "朽葉", "Numbers, attributes", "syntax.number"),
    ("matsuba", "Matsuba", "松葉", "Strings", "syntax.string"),
    ("rokusho", "Rokushō", "緑青", "Types, enums", "syntax.type"),
    ("ai", "Ai", "藍", "Functions, links", "syntax.function"),
    ("fuji", "Fuji", "藤", "Keywords", "syntax.keyword"),
    ("kakitsubata", "Kakitsubata", "杜若", "Escapes, preprocessor", "syntax.preproc"),
    ("nezumi", "Ai-nezumi", "藍鼠", "Properties", "syntax.property"),
    ("sumi", "Sumi-iro", "墨色", "Body text", "text"),
    ("haiiro", "Hai-iro", "灰色", "Comments, muted text", "syntax.comment"),
    ("usuzumi", "Usuzumi", "薄墨", "Line numbers, hints", "editor.line_number"),
    ("kuchinashi", "Kuchinashi", "梔子", "Selection", "players.0.selection"),
    ("overlay", "Overlay", "", "Menus, popovers", "elevated_surface.background"),
    ("ground", "Ground", "", "Editor background", "editor.background"),
    ("chrome", "Chrome", "", "Sidebar, tabs, status bar", "panel.background"),
    ("border", "Border", "", "Borders, dividers", "border"),
]
FLAVORS = {
    "Soshoku Washi": ("washi", "Washi", "和紙", "Warm parchment for daylight"),
    "Soshoku Sumi": ("sumi", "Sumi", "墨", "Ash-gray paper for a dim room"),
}


def get(style, key):
    if key.startswith("syntax."):
        return style["syntax"][key[7:]]["color"]
    if key.startswith("players."):
        _, i, k = key.split(".")
        return style["players"][int(i)][k]
    return style[key]


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    a, b = lum(a), lum(b)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def describe(h):
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    hh, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return {
        "rgb": f"rgb({r}, {g}, {b})",
        "hsl": f"hsl({round(hh * 360)}, {round(s * 100)}%, {round(l * 100)}%)",
    }


# ---------------------------------------------------------------- palette
def build_palette(themes):
    out = {}
    for t in themes:
        s = t["style"]
        fid, label, kanji, blurb = FLAVORS[t["name"]]
        ground = s["editor.background"]
        colors = []
        for sid, name, kj, role, key in SWATCHES:
            hexv = get(s, key)[:7].upper()
            colors.append({
                "id": sid, "name": name, "kanji": kj, "role": role, "hex": hexv,
                "contrast": round(contrast(hexv, ground), 2), **describe(hexv),
            })
        ui = {
            "ground": ground, "chrome": s["panel.background"],
            "overlay": s["elevated_surface.background"], "text": s["text"],
            "muted": s["text.muted"], "faint": s["editor.line_number"],
            "accent": s["text.accent"], "border": s["border"],
            "borderVariant": s["border.variant"], "selection": s["players"][0]["selection"],
            "activeLine": s["editor.active_line.background"], "hover": s["element.hover"],
            "added": s["created"], "deleted": s["deleted"], "modified": s["modified"],
        }
        syntax = {k: v["color"] for k, v in s["syntax"].items()}
        term = {k.split(".")[-1]: v for k, v in s.items() if k.startswith("terminal.ansi.")}
        out[fid] = {
            "name": t["name"], "label": label, "kanji": kanji, "blurb": blurb,
            "appearance": t["appearance"], "colors": colors, "ui": ui,
            "syntax": syntax, "terminal": term,
        }
    return out


# ---------------------------------------------------------------- vscode
def a(h, alpha):
    return h[:7] + alpha


def build_vscode(t):
    s = t["style"]
    sx = {k: v["color"] for k, v in s["syntax"].items()}
    E, C, O = s["editor.background"], s["panel.background"], s["elevated_surface.background"]
    text, muted, faint = s["text"], s["text.muted"], s["editor.line_number"]
    acc, border, bvar = s["text.accent"], s["border"], s["border.variant"]
    sel = s["players"][0]["selection"]
    add, dele, mod = s["created"], s["deleted"], s["modified"]
    ansi = {k.split(".")[-1]: v for k, v in s.items() if k.startswith("terminal.ansi.")}
    ansi_vs = {}
    for name, v in ansi.items():
        if name.startswith("bright_"):
            ansi_vs["terminal.ansiBright" + name[7:].capitalize()] = v
        else:
            ansi_vs["terminal.ansi" + name.capitalize()] = v

    colors = {
        "foreground": text, "descriptionForeground": muted, "disabledForeground": s["text.disabled"],
        "focusBorder": acc, "errorForeground": s["error"], "icon.foreground": text,
        "selection.background": sel, "widget.shadow": "#00000022", "textLink.foreground": sx["link_uri"],
        "textLink.activeForeground": acc, "textCodeBlock.background": C,
        "editor.background": E, "editor.foreground": text,
        "editorLineNumber.foreground": faint, "editorLineNumber.activeForeground": text,
        "editorCursor.foreground": acc, "editor.lineHighlightBackground": s["editor.active_line.background"],
        "editor.lineHighlightBorder": "#00000000",
        "editor.selectionBackground": sel, "editor.selectionForeground": text,
        "editor.inactiveSelectionBackground": a(sel, "99"),
        "editor.selectionHighlightBackground": a(sel, "66"),
        "editor.wordHighlightBackground": a(sel, "66"), "editor.wordHighlightStrongBackground": a(sel, "AA"),
        "editor.findMatchBackground": a(s["search.match_background"], "88"),
        "editor.findMatchHighlightBackground": s["search.match_background"],
        "editor.rangeHighlightBackground": a(sel, "44"),
        "editorWhitespace.foreground": s["editor.invisible"],
        "editorIndentGuide.background1": s["editor.indent_guide"],
        "editorIndentGuide.activeBackground1": s["editor.indent_guide_active"],
        "editorRuler.foreground": s["editor.wrap_guide"],
        "editorBracketMatch.background": a(sel, "88"), "editorBracketMatch.border": "#00000000",
        "editorCodeLens.foreground": faint, "editorInlayHint.foreground": faint,
        "editorInlayHint.background": "#00000000", "editorGhostText.foreground": faint,
        "editorLink.activeForeground": acc,
        "editorError.foreground": s["error"], "editorWarning.foreground": s["warning"],
        "editorInfo.foreground": s["info"], "editorHint.foreground": s["hint"],
        "editorGutter.background": E, "editorGutter.addedBackground": add,
        "editorGutter.modifiedBackground": mod, "editorGutter.deletedBackground": dele,
        "editorOverviewRuler.border": "#00000000", "editorOverviewRuler.addedForeground": add,
        "editorOverviewRuler.modifiedForeground": mod, "editorOverviewRuler.deletedForeground": dele,
        "editorOverviewRuler.errorForeground": s["error"], "editorOverviewRuler.warningForeground": s["warning"],
        "diffEditor.insertedTextBackground": a(add, "55"), "diffEditor.removedTextBackground": a(dele, "55"),
        "diffEditor.insertedLineBackground": a(add, "26"), "diffEditor.removedLineBackground": a(dele, "26"),
        "diffEditor.diagonalFill": bvar,
        "editorWidget.background": O, "editorWidget.foreground": text, "editorWidget.border": border,
        "editorSuggestWidget.background": O, "editorSuggestWidget.border": border,
        "editorSuggestWidget.foreground": text, "editorSuggestWidget.selectedBackground": s["element.hover"],
        "editorSuggestWidget.highlightForeground": acc,
        "editorHoverWidget.background": O, "editorHoverWidget.border": border,
        "editorGroup.border": border, "editorGroupHeader.tabsBackground": C,
        "editorGroupHeader.noTabsBackground": C,
        "tab.activeBackground": E, "tab.inactiveBackground": C, "tab.activeForeground": text,
        "tab.inactiveForeground": muted, "tab.border": border, "tab.activeBorderTop": acc,
        "tab.hoverBackground": s["element.hover"], "tab.unfocusedActiveForeground": muted,
        "breadcrumb.foreground": muted, "breadcrumb.focusForeground": text,
        "breadcrumb.activeSelectionForeground": acc, "breadcrumb.background": E,
        "sideBar.background": C, "sideBar.foreground": text, "sideBar.border": border,
        "sideBarTitle.foreground": text, "sideBarSectionHeader.background": C,
        "sideBarSectionHeader.foreground": text, "sideBarSectionHeader.border": border,
        "activityBar.background": C, "activityBar.foreground": text,
        "activityBar.inactiveForeground": faint, "activityBar.border": border,
        "activityBar.activeBorder": acc, "activityBarBadge.background": acc,
        "activityBarBadge.foreground": O,
        "titleBar.activeBackground": C, "titleBar.activeForeground": text,
        "titleBar.inactiveBackground": C, "titleBar.inactiveForeground": muted, "titleBar.border": border,
        "statusBar.background": C, "statusBar.foreground": text, "statusBar.border": border,
        "statusBar.noFolderBackground": C, "statusBar.debuggingBackground": a(s["warning"], "33"),
        "statusBar.debuggingForeground": text, "statusBarItem.hoverBackground": s["element.hover"],
        "statusBarItem.remoteBackground": acc, "statusBarItem.remoteForeground": O,
        "panel.background": C, "panel.border": border, "panelTitle.activeForeground": text,
        "panelTitle.inactiveForeground": muted, "panelTitle.activeBorder": acc,
        "list.activeSelectionBackground": sel, "list.activeSelectionForeground": text,
        "list.inactiveSelectionBackground": a(sel, "99"), "list.inactiveSelectionForeground": text,
        "list.hoverBackground": s["element.hover"], "list.hoverForeground": text,
        "list.focusOutline": acc, "list.highlightForeground": acc,
        "list.errorForeground": s["error"], "list.warningForeground": s["warning"],
        "tree.indentGuidesStroke": bvar,
        "input.background": O, "input.foreground": text, "input.border": border,
        "input.placeholderForeground": s["text.placeholder"],
        "inputOption.activeBorder": acc, "inputOption.activeBackground": a(sel, "88"),
        "dropdown.background": O, "dropdown.foreground": text, "dropdown.border": border,
        "button.background": acc, "button.foreground": O, "button.hoverBackground": a(acc, "DD"),
        "button.secondaryBackground": s["element.active"], "button.secondaryForeground": text,
        "badge.background": acc, "badge.foreground": O,
        "checkbox.background": O, "checkbox.border": border,
        "menu.background": O, "menu.foreground": text, "menu.selectionBackground": s["element.hover"],
        "menu.selectionForeground": text, "menu.border": border, "menu.separatorBackground": bvar,
        "quickInput.background": O, "quickInput.foreground": text,
        "quickInputList.focusBackground": s["element.hover"],
        "pickerGroup.foreground": acc, "pickerGroup.border": bvar,
        "notifications.background": O, "notifications.foreground": text, "notifications.border": border,
        "peekView.border": acc, "peekViewEditor.background": O, "peekViewResult.background": C,
        "peekViewTitle.background": C, "peekViewEditor.matchHighlightBackground": a(sel, "AA"),
        "scrollbarSlider.background": s["scrollbar.thumb.background"],
        "scrollbarSlider.hoverBackground": s["scrollbar.thumb.hover_background"],
        "scrollbarSlider.activeBackground": s["scrollbar.thumb.hover_background"],
        "scrollbar.shadow": "#00000000",
        "minimap.selectionHighlight": sel,
        "gitDecoration.addedResourceForeground": add, "gitDecoration.modifiedResourceForeground": mod,
        "gitDecoration.deletedResourceForeground": dele, "gitDecoration.untrackedResourceForeground": add,
        "gitDecoration.ignoredResourceForeground": s["ignored"], "gitDecoration.conflictingResourceForeground": s["conflict"],
        "gitDecoration.renamedResourceForeground": s["renamed"],
        "terminal.background": s["terminal.background"], "terminal.foreground": s["terminal.foreground"],
        "terminal.selectionBackground": sel, "terminalCursor.foreground": acc,
        **ansi_vs,
    }

    def tok(scope, key, style=None):
        r = {"scope": scope, "settings": {"foreground": sx[key]}}
        if style:
            r["settings"]["fontStyle"] = style
        return r

    token_colors = [
        tok(["source", "variable", "meta.definition.variable", "variable.other.readwrite"], "variable"),
        tok(["comment", "punctuation.definition.comment"], "comment", "italic"),
        tok(["keyword", "storage.type", "storage.modifier", "keyword.control", "keyword.other"], "keyword"),
        tok(["keyword.operator", "punctuation.separator", "punctuation.accessor"], "operator"),
        tok(["punctuation", "meta.brace", "punctuation.definition.block"], "punctuation"),
        tok(["string", "punctuation.definition.string", "markup.inline.raw"], "string"),
        tok(["constant.character.escape", "constant.other.placeholder"], "string.escape"),
        tok(["string.regexp"], "string.regex"),
        tok(["constant.numeric"], "number"),
        tok(["constant.language", "constant.other", "variable.other.constant", "variable.other.enummember"], "constant"),
        tok(["entity.name.function", "support.function", "meta.function-call.generic", "entity.name.function.member"], "function"),
        tok(["entity.name.type", "entity.name.class", "support.type", "support.class", "entity.other.inherited-class",
             "storage.type.numeric.go", "storage.type.string.go", "storage.type.boolean.go", "storage.type.byte.go"], "type"),
        tok(["variable.other.property", "variable.other.object.property", "support.variable.property",
             "meta.object-literal.key", "entity.name.tag.yaml", "support.type.property-name"], "property"),
        tok(["entity.name.tag"], "tag"),
        tok(["entity.other.attribute-name"], "attribute"),
        tok(["meta.preprocessor", "keyword.control.directive", "keyword.control.import", "entity.name.import"], "preproc"),
        tok(["variable.language", "support.variable"], "variable.special"),
        tok(["markup.heading", "entity.name.section"], "title", "bold"),
        tok(["markup.bold"], "emphasis.strong", "bold"),
        tok(["markup.italic"], "emphasis", "italic"),
        tok(["markup.underline.link", "string.other.link"], "link_uri", "underline"),
        tok(["markup.list punctuation.definition.list.begin"], "punctuation.list_marker"),
        tok(["markup.inserted"], "string"),
        tok(["markup.deleted"], "constant"),
        tok(["markup.changed"], "number"),
    ]
    semantic = {
        "function": sx["function"], "method": sx["function"], "type": sx["type"], "class": sx["type"],
        "struct": sx["type"], "interface": sx["type"], "enum": sx["enum"], "enumMember": sx["variant"],
        "typeParameter": sx["type"], "property": sx["property"], "parameter": sx["variable"],
        "variable": sx["variable"], "variable.readonly": sx["constant"], "variable.defaultLibrary": sx["variable.special"],
        "namespace": sx["variable"], "keyword": sx["keyword"], "number": sx["number"], "string": sx["string"],
        "comment": {"foreground": sx["comment"], "italic": True}, "macro": sx["preproc"], "label": sx["label"],
    }
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": t["name"], "type": t["appearance"], "semanticHighlighting": True,
        "colors": colors, "tokenColors": token_colors, "semanticTokenColors": semantic,
    }


# ---------------------------------------------------------------- wezterm
def build_wezterm(t):
    s = t["style"]
    order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
    ansi = [s[f"terminal.ansi.{c}"] for c in order]
    brights = [s[f"terminal.ansi.bright_{c}"] for c in order]
    q = lambda xs: "[" + ", ".join(f'"{x}"' for x in xs) + "]"
    C = s["panel.background"]
    return f"""# {t['name']}: generated by scripts/build.py from themes/soshoku.json
[colors]
foreground = "{s['terminal.foreground']}"
background = "{s['terminal.background']}"
cursor_bg = "{s['text.accent']}"
cursor_border = "{s['text.accent']}"
cursor_fg = "{s['elevated_surface.background']}"
selection_bg = "{s['players'][0]['selection']}"
selection_fg = "{s['text']}"
scrollbar_thumb = "{s['border']}"
split = "{s['border']}"
compose_cursor = "{s['text.accent']}"
ansi = {q(ansi)}
brights = {q(brights)}

[colors.tab_bar]
background = "{C}"

[colors.tab_bar.active_tab]
bg_color = "{C}"
fg_color = "{s['text.accent']}"

[colors.tab_bar.inactive_tab]
bg_color = "{C}"
fg_color = "{s['editor.line_number']}"

[colors.tab_bar.inactive_tab_hover]
bg_color = "{C}"
fg_color = "{s['text']}"

[colors.tab_bar.new_tab]
bg_color = "{C}"
fg_color = "{s['editor.line_number']}"

[metadata]
name = "{t['name']}"
author = "Thomas Quan"
origin_url = "{REPO_URL}"
"""


def main():
    themes = json.load(open(SRC))["themes"]
    palette = build_palette(themes)
    (ROOT / "palette.json").write_text(json.dumps(palette, indent=2, ensure_ascii=False) + "\n")
    (ROOT / "docs" / "palette.js").write_text(
        "// Generated by scripts/build.py. Do not edit.\nwindow.SOSHOKU = "
        + json.dumps(palette, indent=2, ensure_ascii=False) + ";\n")
    for t in themes:
        slug = t["name"].lower().replace(" ", "-")
        (ROOT / "vscode" / "themes" / f"{slug}-color-theme.json").write_text(
            json.dumps(build_vscode(t), indent=2, ensure_ascii=False) + "\n")
        (ROOT / "wezterm" / f"{slug}.toml").write_text(build_wezterm(t))
    for fid, f in palette.items():
        print(f"{f['name']}:")
        for c in f["colors"]:
            print(f"  {c['name']:12} {c['hex']}  {c['contrast']:>5}:1  {c['role']}")


if __name__ == "__main__":
    main()
