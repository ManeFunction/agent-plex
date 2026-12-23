"""The app's animated background: which effect the theme has on, and when it animates.

effects.py draws the effects; this module decides when. The app creates one `Backdrop`,
calls `start` once mounted, `apply` whenever the theme changes, and `focus_changed` when the
terminal window gains or loses focus.
"""

from __future__ import annotations

from textual.app import App
from textual.timer import Timer

from .effects import EFFECTS, Field

FPS = 8


class Backdrop:
    def __init__(self, app: App, widgets: str) -> None:
        """`widgets` selects, on the app's main screen, the backdrop widgets
        (effects.EffectBackdrop) to redraw on every frame."""
        self._app = app
        self._widgets = widgets
        self.field: Field | None = None  # the effect that is on; read by the backdrop widgets
        self._timer: Timer | None = None

    @property
    def active(self) -> bool:
        """The theme has an effect on."""
        return self.field is not None

    @property
    def animating(self) -> bool:
        """Frames are being drawn: an effect is on and the terminal window has focus."""
        return self._timer is not None and self.active and self._app.app_focus

    def start(self) -> None:
        self._timer = self._app.set_interval(1 / FPS, self._tick, pause=True)
        self._sync()

    def apply(self, theme: object) -> None:
        """Switch to the effect of `theme`, or to none (a themes.PlexTheme sets `effect`)."""
        effect = EFFECTS.get(getattr(theme, "effect", None) or "")
        if effect is (type(self.field) if self.field is not None else None):
            return
        self.field = effect() if effect is not None else None
        if self.field is not None:
            self.field.resize(*self._app.size)
        self._sync()
        self._redraw()

    def focus_changed(self) -> None:
        self._sync()

    def _sync(self) -> None:
        if self._timer is not None:
            (self._timer.resume if self.animating else self._timer.pause)()

    def _tick(self) -> None:
        if self.field is None:
            return
        self.field.resize(*self._app.size)
        self.field.tick()
        self._redraw()

    def _redraw(self) -> None:
        main = self._app.screen_stack[0]  # the chat screen, even while a dialog is open
        for widget in main.query(self._widgets):
            widget.refresh()
