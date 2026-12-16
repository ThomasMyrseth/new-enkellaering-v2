"""The look of every video: the light palette of the Pensumhjelp figures.

Colours come from server/knowledge_base/r2/trigonometri/figurer/enhetssirkelen.html.
Import this module first in a scene file: it sets Manim's defaults on import.
"""

from manim import DecimalNumber, MarkupText, MathTex, Tex, Text, config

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
