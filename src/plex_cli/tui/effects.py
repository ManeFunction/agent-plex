"""Animated background effects that a theme can turn on (`effect = "rain"` or `"snow"`).

An effect is one screen-sized `Field`; backdrop.py turns it on and animates it.
Widgets that form the app's background (`EffectBackdrop`) draw their slice of it
into their empty cells, so it falls around messages, the input and the sidebar
without running behind any text.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from rich.segment import Segment
from rich.style import Style
from textual.containers import Vertical, VerticalScroll
from textual.geometry import Region
from textual.strip import Strip

# Half-width katakana (one cell wide, like the film's code) plus digits and a few symbols.
GLYPHS = "ｦｱｳｴｵｶｷｹｺｻｼｽｾｿﾀﾂﾃﾅﾆﾇﾈﾊﾋﾎﾏﾐﾑﾒﾓﾔﾕﾗﾘﾜ0123456789:.=*+-<>¦"

# Head first, then the trail fading out. Kept dim so it stays in the background.
SHADES = ["#3DAA55", "#13802C", "#0E6B23", "#0B581D", "#084516", "#063510", "#04260B"]

# Snowflakes from far to near: the bigger the flake, the faster it falls.
FLAKES = "·*✻"
SNOW_COLORS = ["#FFFFFF", "#5FD7E8", "#8EC5FF"]  # white, cyan, light blue

GAP = 2  # cells kept clear around text drawn by a backdrop widget (e.g. the welcome logo)


class Field:
    """A screen-sized grid of glyphs. Subclasses move things around in `_populate` and
    `_advance`, and fill `_glyphs` and `_shade`; this class draws them."""

    COLORS: list[str] = []

    def __init__(self) -> None:
        self.width = self.height = 0
        self._glyphs: list[list[str]] = []
        self._shade: list[list[int]] = []  # per cell: index into COLORS, or -1 for empty
        self._color_styles = [Style(color=c) for c in self.COLORS]
        self._rows: dict[tuple[int, Style], Strip] = {}  # full screen rows built this frame
        self._styles: dict[Style, list[Style]] = {}

    def resize(self, width: int, height: int) -> None:
        if (width, height) == (self.width, self.height):
            return
        self.width, self.height = width, height
        self._populate()
        self._rows.clear()

    def tick(self) -> None:
        if not self.width or not self.height:
            return
        self._advance()
        self._rows.clear()

    def _populate(self) -> None:
        """Fill the field from scratch for the current size."""
        raise NotImplementedError

    def _advance(self) -> None:
        """Move everything by one frame."""
        raise NotImplementedError

    def _row(self, y: int, base: Style) -> Strip:
        """One full screen row of the effect, built once per frame and shared by every backdrop."""
        key = (y, base)
        if (strip := self._rows.get(key)) is not None:
            return strip
        styles = self._styles.get(base)
        if styles is None:
            styles = self._styles[base] = [base + s for s in self._color_styles]
        shades, glyphs = self._shade[y], self._glyphs[y]
        segments: list[Segment] = []
        start = 0
        for x in range(1, self.width + 1):
            if x < self.width and shades[x] == shades[start]:
                continue
            idx = shades[start]
            if idx < 0:
                segments.append(Segment(" " * (x - start), base))
            else:
                segments.append(Segment("".join(glyphs[start:x]), styles[idx]))
            start = x
        strip = self._rows[key] = Strip(segments, self.width)
        return strip

    def strip(self, x0: int, y: int, width: int, base: Style) -> Strip:
        """Screen row `y`, columns x0..x0+width, drawn over the `base` (background) style."""
        if width <= 0:
            return Strip([], 0)
        if not 0 <= y < self.height or x0 < 0 or x0 + width > self.width:
            return Strip.blank(width, base)
        return self._row(y, base).crop(x0, x0 + width)

    def overlay(self, strip: Strip, x0: int, y: int) -> Strip:
        """Fill the blank cells of `strip` (screen row y, from column x0) with the effect,
        keeping any text plus a small margin around it clear."""
        text = strip.text
        width = strip.cell_length
        if len(text) != width:  # wide characters: leave the line alone
            return strip
        segments = list(strip)
        base = Style(bgcolor=segments[0].style.bgcolor) if segments and segments[0].style else Style()
        start = len(text) - len(text.lstrip(" "))
        if start == width:
            return self.strip(x0, y, width, base)
        end = len(text.rstrip(" "))
        left, right = max(0, start - GAP), min(width, end + GAP)
        return Strip.join([
            self.strip(x0, y, left, base),
            strip.crop(left, right),
            self.strip(x0 + right, y, width - right, base),
        ])


@dataclass
class Drop:
    y: float      # head row
    speed: float  # rows per tick
    length: int   # trail length


class RainField(Field):
    COLORS = SHADES
    DENSITY = 0.45  # share of columns with a drop falling at any moment

    def _populate(self) -> None:
        width, height = self.width, self.height
        self._glyphs = [[random.choice(GLYPHS) for _ in range(width)] for _ in range(height)]
        self._drops: list[Drop | None] = [
            self._new_drop(anywhere=True) if random.random() < self.DENSITY else None
            for _ in range(width)]
        self._update_shade()

    def _new_drop(self, anywhere: bool = False) -> Drop:
        h = self.height
        start = random.uniform(0, h) if anywhere else -random.uniform(0, h / 2)
        return Drop(y=start, speed=random.uniform(0.5, 1.4), length=random.randint(6, max(8, h // 2)))

    def _advance(self) -> None:
        w, h = self.width, self.height
        for x, drop in enumerate(self._drops):
            if drop is None:
                if random.random() < self.DENSITY / 20:
                    self._drops[x] = self._new_drop()
            else:
                drop.y += drop.speed
                if drop.y - drop.length > h:
                    self._drops[x] = None
        for _ in range(max(1, w * h // 60)):  # a few glyphs change in place, as in the film
            self._glyphs[random.randrange(h)][random.randrange(w)] = random.choice(GLYPHS)
        self._update_shade()

    def _update_shade(self) -> None:
        w, h = self.width, self.height
        shade = [[-1] * w for _ in range(h)]
        last = len(SHADES) - 1
        for x, drop in enumerate(self._drops):
            if drop is None:
                continue
            head = int(drop.y)
            for behind in range(drop.length):
                y = head - behind
                if 0 <= y < h:
                    shade[y][x] = 0 if behind == 0 else min(last, 1 + behind * last // drop.length)
        self._shade = shade


@dataclass
class Flake:
    x: float      # column it sways around
    y: float
    size: int     # index into FLAKES
    color: int    # index into SNOW_COLORS
    speed: float  # rows per tick
    phase: float  # position in the sway, in radians


class SnowField(Field):
    COLORS = SNOW_COLORS
    DENSITY = 0.02  # share of cells with a flake
    SWAY = 1.5      # columns a flake drifts to each side

    def _populate(self) -> None:
        count = round(self.width * self.height * self.DENSITY)
        self._flakes = [self._new_flake(random.uniform(0, self.height)) for _ in range(count)]
        self._place()

    def _new_flake(self, y: float = 0.0) -> Flake:
        size = random.choices(range(len(FLAKES)), weights=[5, 3, 2])[0]
        return Flake(x=random.uniform(0, self.width), y=y, size=size,
                     color=random.randrange(len(SNOW_COLORS)),
                     speed=0.08 + 0.07 * size + random.uniform(0, 0.05),
                     phase=random.uniform(0, math.tau))

    def _advance(self) -> None:
        for i, flake in enumerate(self._flakes):
            flake.y += flake.speed
            flake.phase += 0.08
            if flake.y >= self.height:
                self._flakes[i] = self._new_flake()
        self._place()

    def _place(self) -> None:
        w, h = self.width, self.height
        self._glyphs = [[" "] * w for _ in range(h)]
        self._shade = [[-1] * w for _ in range(h)]
        for flake in sorted(self._flakes, key=lambda f: f.size):  # near flakes cover far ones
            x, y = int(flake.x + self.SWAY * math.sin(flake.phase)), int(flake.y)
            if 0 <= x < w and 0 <= y < h:
                self._glyphs[y][x] = FLAKES[flake.size]
                self._shade[y][x] = flake.color


# Theme files pick one of these by name.
EFFECTS: dict[str, type[Field]] = {"rain": RainField, "snow": SnowField}


class EffectBackdrop:
    """Mixin for background widgets: draws the app's effect into their blank cells."""

    TEXTLESS = False  # True for containers: their own cells are all blank, so skip the text scan

    def render_lines(self, crop: Region) -> list[Strip]:
        backdrop = getattr(self.app, "backdrop", None)  # backdrop.Backdrop, on the plex app
        field: Field | None = backdrop.field if backdrop is not None else None
        if field is None:
            return super().render_lines(crop)  # type: ignore[misc]
        region = self.region  # type: ignore[attr-defined]
        x0, y0 = region.x + crop.x, region.y + crop.y
        if self.TEXTLESS:
            base = Style(bgcolor=self.rich_style.bgcolor)  # type: ignore[attr-defined]
            return [field.strip(x0, y0 + i, crop.width, base) for i in range(crop.height)]
        lines = super().render_lines(crop)  # type: ignore[misc]
        return [field.overlay(line, x0, y0 + i) for i, line in enumerate(lines)]


class BackdropVertical(EffectBackdrop, Vertical):
    TEXTLESS = True


class BackdropScroll(EffectBackdrop, VerticalScroll):
    TEXTLESS = True
