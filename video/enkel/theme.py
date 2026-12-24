"""The look of every video: the light palette of the Pensumhjelp figures.

Colours come from server/knowledge_base/r2/trigonometri/figurer/enhetssirkelen.html.
Import this module first in a scene file: it sets Manim's defaults on import.
"""

from pathlib import Path

from manim import DOWN, UP, DecimalNumber, FadeIn, FadeOut, ImageMobject, MarkupText, MathTex, Tex, Text, config

BG = "#ffffff"
FG = "#0c0a09"
MUTED = "#57534e"
LINE = "#e7e5e4"
AXIS = "#78716c"
FILL = "#fde68a"
ACCENT = "#ca8a04"
RED = "#b91c1c"  # "Vanlig feil" only
GREEN = "#15803d"  # the corrected step only

FONT = "Arial"

config.background_color = BG
Text.set_default(font=FONT, color=FG)
MarkupText.set_default(font=FONT, color=FG)  # otherwise white serif text
Tex.set_default(color=FG)
MathTex.set_default(color=FG)
DecimalNumber.set_default(color=FG)  # axis numbers; Manim draws them white by default


LOGO = Path(__file__).resolve().parent / "logo.png"  # from logo/logo enkel læring gjennomsiktig.png, 1000 px


def logo(height: float) -> ImageMobject:
    """Enkel Læring's logo. An ImageMobject: put it in a Group, not a VGroup."""
    return ImageMobject(str(LOGO)).set(height=height)


def end_card(scene) -> None:
    """The closing logo card, the same in every video. It comes after the last chapter, so it moves no agenda time."""
    if scene.mobjects:
        scene.play(*(FadeOut(m) for m in scene.mobjects), run_time=0.6)
    mark = logo(3.6).shift(UP * 0.4)
    site = Text("enkellaering.no", font_size=32, color=MUTED).next_to(mark, DOWN, 0.35)
    scene.play(FadeIn(mark, scale=0.9), FadeIn(site, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.5)
