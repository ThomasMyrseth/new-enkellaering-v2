"""A 5-second scene without voiceover, for checking the look and the toolchain (LaTeX, cairo, ffmpeg)."""

from enkel.theme import ACCENT, AXIS, FILL, MUTED  # noqa: I001  (sets Manim defaults on import)
from manim import Axes, Create, FadeIn, MathTex, Scene, Text, VGroup, Write, DOWN, UP


class ThemeCheck(Scene):
    def construct(self):
        title = Text("Enkel Læring · æøå", font_size=40).to_edge(UP)
        formula = MathTex(r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}", font_size=56)
        formula[0][0].set_color(ACCENT)
        note = Text("Desimalkomma: 2,5", font_size=28, color=MUTED)
        axes = Axes(x_range=[-1, 5], y_range=[-4, 6], x_length=5, y_length=2.5, axis_config={"color": AXIS})
        graph = axes.plot(lambda x: x**2 - 4 * x + 1, x_range=[-0.4, 4.4], color=ACCENT)
        VGroup(formula, note, VGroup(axes, graph)).arrange(DOWN, buff=0.4).next_to(title, DOWN)
        self.play(FadeIn(title), Write(formula))
        self.play(FadeIn(note), Create(axes), Create(graph))
        self.add(axes.get_area(graph, x_range=[2 - 3**0.5, 2 + 3**0.5], color=FILL, opacity=0.6), graph)
        self.wait(1)
