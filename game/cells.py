"""Draws the tic-tac-toe cells. Run `python3 game/cells.py` after changing the colours in assets/build.py."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "assets"))
from build import THEMES

OUT = pathlib.Path(__file__).parent
X = '<path class="s" pathLength="1" d="M32 32L64 64"/><path class="s b" pathLength="1" d="M64 32L32 64"/>'
O = '<circle class="s" pathLength="1" cx="48" cy="48" r="18"/>'

def cell(mark, won, t):
    ink = "#ffffff" if won else t["accent"] if mark == X else t["ink"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96">
<style>.s{{fill:none;stroke:{ink};stroke-width:9;stroke-linecap:round;stroke-dasharray:1;animation:d .5s ease-out}}.b{{animation:d .9s ease-out}}
@keyframes d{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}@media(prefers-reduced-motion:reduce){{.s{{animation:none}}}}</style>
<rect x="1" y="1" width="94" height="94" rx="12" fill="{t["accent"] if won else t["bg"]}" stroke="{t["accent"] if won else t["line"]}" stroke-width="1.5"/>{mark}</svg>'''

for theme, t in THEMES.items():
    for name, mark, won in (("empty", "", False), ("x", X, False), ("o", O, False), ("x-win", X, True), ("o-win", O, True)):
        (OUT / f"{name}-{theme}.svg").write_text(cell(mark, won, t), encoding="utf-8")
