"""Draw assets/tn-light.svg and assets/tn-dark.svg: how many of 102 bank and call-centre formats each system reads
right. Numbers from github.com/dorukdumlu/tr-voice-eval (results/RESULTS.md).

  python scripts/chart.py
"""

import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
TOTAL = 102
# label, note, as shipped, with my changes (None if I did not change it)
ROWS = [
    ("num2words", "", 10, None),
    ("Qwen 2.5 7B", "4-bit, laptop GPU", 17, None),
    ("Qwen 2.5 72B", "4-bit, A100", 43, None),
    ("espeak-ng", "phonemizer behind Piper", 49, 81),
    ("NeMo TN", "Turkish grammar I wrote", None, 85),
    ("Claude Opus 5.5", "", 98, None),
]
THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "bar": "#c8d1da", "mine": "#0969da", "grid": "#e6eaef"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "bar": "#3d444d", "mine": "#4493f8", "grid": "#262c36"},
}
W, LABEL, BAR, ROW, TOP = 720, 210, 420, 34, 58
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def svg(t: dict) -> str:
    h = TOP + ROW * len(ROWS) + 34
    x0 = LABEL
    scale = BAR / TOTAL
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
        f'font-family="{FONT}" role="img" aria-label="Bank and call-centre formats read right, of {TOTAL}">',
        f'<text x="0" y="20" font-size="15" font-weight="600" fill="{t["text"]}">'
        f"Turkish bank and call-centre formats read right before TTS, of {TOTAL}</text>",
        f'<text x="0" y="40" font-size="12" fill="{t["muted"]}">Amounts, dates, times, rates, IBAN. '
        f'<tspan fill="{t["mine"]}">Blue</tspan>: with my changes.</text>',
    ]
    for k in (0, 25, 50, 75, 100):
        x = x0 + k * scale
        out.append(f'<line x1="{x:.1f}" y1="{TOP - 6}" x2="{x:.1f}" y2="{TOP + ROW * len(ROWS) - 6}" '
                   f'stroke="{t["grid"]}"/>')
    for i, (name, note, base, mine) in enumerate(ROWS):
        y = TOP + i * ROW
        out.append(f'<text x="0" y="{y + 13}" font-size="13" fill="{t["text"]}">{name}</text>')
        if note:
            out.append(f'<text x="0" y="{y + 26}" font-size="10.5" fill="{t["muted"]}">{note}</text>')
        if base:
            out.append(f'<rect x="{x0}" y="{y}" width="{base * scale:.1f}" height="18" rx="2" fill="{t["bar"]}"/>')
        if mine:
            start = base or 0
            out.append(f'<rect x="{x0 + start * scale:.1f}" y="{y}" width="{(mine - start) * scale:.1f}" height="18" '
                       f'rx="2" fill="{t["mine"]}"/>')
        value = f"{base} → {mine}" if base and mine else str(mine or base)
        end = x0 + (mine or base) * scale + 8
        out.append(f'<text x="{end:.1f}" y="{y + 13}" font-size="12.5" font-weight="600" fill="{t["text"]}">'
                   f"{value}</text>")
    y = TOP + ROW * len(ROWS) + 14
    out.append(f'<text x="0" y="{y}" font-size="10.5" fill="{t["muted"]}">Scored against readings checked by hand. '
               "Data, scripts and every answer: github.com/dorukdumlu/tr-voice-eval</text>")
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    for name, theme in THEMES.items():
        with open(os.path.join(OUT, f"tn-{name}.svg"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(svg(theme))


if __name__ == "__main__":
    main()
