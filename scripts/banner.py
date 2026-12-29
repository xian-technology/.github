# /// script
# requires-python = ">=3.14"
# dependencies = ["fonttools==4.60.1", "brotli==1.1.0", "uharfbuzz==0.51.6"]
# ///
"""Draw the animated banner of the organization page.

An ink landscape made of small blocks, revealed as if drops of ink spread
across paper. Text becomes outlines, because an SVG shown as an image cannot
load fonts. Colours, mark and typeface come from the website checkout.

Usage: uv run scripts/banner.py [path to xian-technology-web]
"""

import math
import random
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

WIDTH, HEIGHT, CELL = 1600, 640, 8
COLUMNS, ROWS = WIDTH // CELL, HEIGHT // CELL
LEVELS = 8  # block sizes, from a speck to a full cell
MARK_WIDTH, MARK_HEIGHT = 435, 440  # the mark's own coordinates

type Point = tuple[float, float]


@dataclass(frozen=True)
class Theme:
    name: str
    paper: str
    ink: str
    muted: str
    seal: str


@dataclass(frozen=True)
class Sun:
    column: float = 160.5
    row: float = 32.5
    radius: float = 26
    mark: float = 33  # height of the monogram in cells


@dataclass(frozen=True)
class Range:
    """One mountain range; later ranges stand in front of earlier ones."""

    base: float  # row of the ridge without peaks
    peaks: tuple[tuple[float, float, float], ...]  # column, height, half width
    ink: float  # darkness at the ridge
    fade: float  # rows until the slope dissolves into mist
    seed: int


SUN = Sun()
RANGES = (
    Range(62, ((20, 5, 16), (62, 8, 20), (104, 10, 16), (132, 17, 11), (158, 8, 14), (189, 22, 9)), 0.42, 9, 3),
    Range(68, ((6, 13, 14), (40, 7, 15), (86, 11, 14), (118, 18, 11), (143, 12, 9), (195, 27, 9)), 0.72, 11, 11),
    Range(76, ((24, 11, 20), (66, 6, 16), (108, 9, 18), (136, 14, 12), (172, 21, 13), (199, 14, 11)), 1.0, 13, 29),
)

# Where drops of ink land: x, y, final radius, delay and duration in seconds.
DROPS = ((1284, 260, 1500, 0.3, 9.0), (330, 250, 1300, 1.2, 8.0), (760, 560, 1200, 2.4, 8.0))
STAMP_DELAY = 4.6
SPLASH = 190  # how far the ink's edge is torn; the ink needs this much room beyond the picture


class Noise:
    """Smooth value noise between 0 and 1."""

    def __init__(self, seed: int):
        self.values = random.Random(seed).choices(range(256), k=256)

    def corner(self, x: int, y: int) -> float:
        return self.values[(self.values[x % 256] + y) % 256] / 255

    def at(self, x: float, y: float = 0) -> float:
        column, row = math.floor(x), math.floor(y)
        u, v = (t * t * (3 - 2 * t) for t in (x - column, y - row))
        top = self.corner(column, row) * (1 - u) + self.corner(column + 1, row) * u
        bottom = self.corner(column, row + 1) * (1 - u) + self.corner(column + 1, row + 1) * u
        return top * (1 - v) + bottom * v


def ridge(mountains: Range, noise: Noise, column: float) -> float:
    """Row where a range begins at this column."""
    lift = max(height * math.exp(-(((column - at) / width) ** 2) * 1.6) for at, height, width in mountains.peaks)
    crags = (noise.at(column / 9) - 0.5) * 7 + (noise.at(column / 3.1, 7) - 0.5) * 3.4
    return mountains.base - lift - crags * (0.35 + lift / 22)


def slope(mountains: Range, noise: Noise, column: int, depth: float) -> float:
    """Darkness `depth` rows below the ridge: a dark edge that runs out into mist."""
    strokes = noise.at(column / 1.7 + depth * 0.45, depth / 7 + 40)
    return mountains.ink * math.exp(-depth / mountains.fade) * (0.5 + 0.75 * strokes)


def landscape() -> dict[Point, float]:
    """Darkness of every cell covered by mountains."""
    tones = {}
    for mountains in RANGES:
        noise = Noise(mountains.seed)
        for column in range(COLUMNS):
            start = ridge(mountains, noise, column)
            for row in range(max(0, math.ceil(start)), ROWS):
                tones[column, row] = slope(mountains, noise, column, row - start)
    return tones


def inside(polygon: list[Point], x: float, y: float) -> bool:
    """Even-odd test for a point in a polygon."""
    crossings = (
        (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1
        for (x1, y1), (x2, y2) in zip(polygon, polygon[1:] + polygon[:1], strict=True)
    )
    return sum(crossings) % 2 == 1


def sun_cells(mark: list[Point]) -> dict[Point, float]:
    """The red sun with the monogram left blank, like a carved seal."""
    scale = MARK_HEIGHT / SUN.mark
    cells = {}
    for column in range(COLUMNS):
        for row in range(ROWS):
            x, y = column + 0.5 - SUN.column, row + 0.5 - SUN.row
            carved = inside(mark, x * scale + MARK_WIDTH / 2, y * scale + MARK_HEIGHT / 2)
            if math.hypot(x, y) < SUN.radius and not carved:
                cells[column, row] = 1.0
    return cells


def blocks(tones: dict[Point, float], colour: str) -> str:
    """Cells as square dots, one path per block size."""
    by_level = defaultdict(list)
    for (column, row), tone in sorted(tones.items()):
        by_level[min(LEVELS, round(tone * LEVELS))].append(f"M{column} {row}h0")
    return "".join(
        f'<path stroke="{colour}" stroke-width="{0.9 * level / LEVELS:.3g}" d="{"".join(cells)}"/>'
        for level, cells in sorted(by_level.items())
        if level > 0
    )


def polygon(site: Path) -> list[Point]:
    """The monogram's corners from the website's Mark component."""
    source = (site / "src/components/Mark.astro").read_text()
    path = "".join(re.findall(r'^  "([^"]+)"', source, re.MULTILINE))
    return [(float(x), float(y)) for x, y in re.findall(r"[ML]([\d.]+) ([\d.]+)", path)]


def themes(site: Path) -> tuple[Theme, Theme]:
    """Light and dark colours from the website's stylesheet."""
    css = (site / "src/styles/site.css").read_text()
    variables = dict(re.findall(r"^(\.site|\.dark \.site) \{(.*?)^\}", css, re.MULTILINE | re.DOTALL))

    def theme(name: str, selector: str) -> Theme:
        colours = dict(re.findall(r"--([\w-]+): ([^;]+);", variables[selector]))
        return Theme(name, colours["bg-2"], colours["ink"], colours["ink-2"], colours["seal"])

    return theme("light", ".site"), theme("dark", ".dark .site")


class Type:
    """One cut of the website's variable font, set as outlines."""

    def __init__(self, site: Path, weight: float, stretch: float):
        import uharfbuzz as hb
        from fontTools.ttLib import TTFont
        from fontTools.varLib.instancer import instantiateVariableFont

        font = TTFont(site / "public/fonts/Archivo-Variable.woff2")
        self.font = instantiateVariableFont(font, {"wght": weight, "wdth": stretch})
        self.font.flavor = None
        data = BytesIO()
        self.font.save(data)
        self.hb, self.shaper = hb, hb.Font(hb.Face(data.getvalue()))
        self.units = self.font["head"].unitsPerEm

    def set(self, text: str, x: float, y: float, size: float, tracking: float = 0) -> tuple[str, float]:
        """Path data for a line starting at x, y, and the x where it ends."""
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.transformPen import TransformPen

        buffer = self.hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        self.hb.shape(self.shaper, buffer)
        glyphs, scale = self.font.getGlyphSet(), size / self.units
        pen = SVGPathPen(glyphs, ntos=lambda value: f"{value:.1f}".removesuffix(".0"))
        for glyph, position in zip(buffer.glyph_infos, buffer.glyph_positions, strict=True):
            outline = glyphs[self.font.getGlyphName(glyph.codepoint)]
            outline.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
            x += position.x_advance * scale + tracking * size
        return pen.getCommands(), x - tracking * size


def headline(site: Path, theme: Theme) -> str:
    """The website's opening line, with "Python" stamped in red."""
    display, text = Type(site, 850, 118), Type(site, 500, 100)
    left, size, tracking = 88, 100, -0.048
    first, _ = display.set("Smart contracts", left, 182, size, tracking)
    second, end = display.set("in plain", left, 292, size, tracking)
    python = end + 40
    word, right = display.set("Python", python, 292, size, tracking)
    lead, _ = text.set("An open-source blockchain for applications you can read.", left + 3, 380, 31)
    box = f'x="{python - 14:.0f}" y="208" width="{right - python + 28:.0f}" height="112"'
    centre = f"{(python + right) / 2:.0f}px 264px"
    return (
        f'<path fill="{theme.ink}" d="{first}{second}"/><path fill="{theme.muted}" d="{lead}"/>'
        f'<g class="stamp" style="transform-origin:{centre}">'
        f'<rect {box} fill="{theme.seal}"/><path fill="#fff" d="{word}"/></g>'
    )


def style() -> str:
    """The motion. Without it, or when motion is unwelcome, the picture is simply complete."""
    delays = "".join(
        f".d{index}{{animation-duration:{duration}s;animation-delay:{delay}s}}"
        for index, (*_, delay, duration) in enumerate(DROPS)
    )
    return (
        "@media (prefers-reduced-motion:no-preference){"
        ".drop{animation:spread both cubic-bezier(.45,.2,.6,1)}"
        + delays
        + f".stamp{{animation:stamp .45s {STAMP_DELAY}s both cubic-bezier(.2,.7,.1,1)}}"
        "}@keyframes spread{from{transform:scale(0)}}"
        "@keyframes stamp{from{opacity:0;transform:scale(1.5) rotate(-5deg)}}"
    )


def drops() -> str:
    return "".join(
        f'<g transform="translate({x} {y})"><circle class="drop d{index}" r="{radius}"/></g>'
        for index, (x, y, radius, *_) in enumerate(DROPS)
    )


def banner(site: Path, theme: Theme) -> str:
    mountains = landscape()
    sun = {cell: tone for cell, tone in sun_cells(polygon(site)).items() if cell not in mountains}
    canvas = f'width="{WIDTH}" height="{HEIGHT}"'
    room = f'x="{-SPLASH}" y="{-SPLASH}" width="{WIDTH + 2 * SPLASH}" height="{HEIGHT + 2 * SPLASH}"'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" {canvas}>'
        f"<title>Xian: smart contracts in plain Python</title><style>{style()}</style><defs>"
        f'<filter id="ink" filterUnits="userSpaceOnUse" {room}>'
        '<feTurbulence type="fractalNoise" baseFrequency=".011" numOctaves="4" seed="8" result="noise"/>'
        f'<feDisplacementMap in="SourceGraphic" in2="noise" scale="{SPLASH}" xChannelSelector="R" yChannelSelector="G"/>'
        f'</filter><mask id="reveal" maskUnits="userSpaceOnUse" x="0" y="0" {canvas}>'
        f'<g fill="#fff" filter="url(#ink)">{drops()}</g></mask></defs>'
        f'<g mask="url(#reveal)"><rect {canvas} fill="{theme.paper}"/>'
        f'<g transform="translate({CELL / 2} {CELL / 2}) scale({CELL})" stroke-linecap="square">'
        f"{blocks(sun, theme.seal)}{blocks(mountains, theme.ink)}</g>{headline(site, theme)}</g></svg>\n"
    )


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    site = Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent / "xian-technology-web"
    for theme in themes(site):
        target = root / f"profile/banner-{theme.name}.svg"
        target.write_text(banner(site, theme))
        print(target, target.stat().st_size)


if __name__ == "__main__":
    main()
