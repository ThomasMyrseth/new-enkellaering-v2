"""Voksende og avtagende · Matematikk 1T · Vekstfart og derivasjon · Topp- og bunnpunkter med derivasjon.

Content: server/knowledge_base/1t/vekstfart-og-derivasjon/drofting-med-derivasjon.md, rule «Voksende og
avtagende», and the key point on a fortegnslinje with one line per factor.
Exam task: Eksamen 1T vår 2023 (MAT1021, LK20), del 2, oppgave 6 a), Utdanningsdirektoratet, PDF page 21.
(The topic file rewrites it as x³ + 3x² − 4; the video uses the original f(x) = x³ − 3x² + 2.) The
solutions are our own. Every number was checked with sympy: f(x) = x³ − 3x gives f'(x) = 3x² − 3 =
3(x² − 1) = 3(x + 1)(x − 1), positive for x < −1 and x > 1, negative between, f(±1) = ∓2, f'(−1,6) =
4,68 > 0, f'(0) = −3 < 0, f'(−2) = 3 · (−1) · (−3) = 9; f(x) = x² − 6x gives f'(x) = 2x − 6 = 2(x − 3),
f'(0) = −6, f'(4) = 2 · 4 − 6 = 2, f(4) = 16 − 24 = −8, f(3) = −9; exam: f'(x) = 3x² − 6x = 3x(x − 2),
positive for x < 0 and x > 2, negative between, f(0) = 2, f(2) = 8 − 12 + 2 = −2.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/drofting-med-derivasjon/voksende_og_avtagende.py VoksendeOgAvtagende
Both passes:           ./render.sh scenes/1t/drofting-med-derivasjon/voksende_og_avtagende.py VoksendeOgAvtagende [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Når vokser og når avtar en funksjon? | 1T matematikk"
RULE = (r"f'(x) > 0 \;\Rightarrow\; f \text{ vokser}", r"f'(x) < 0 \;\Rightarrow\; f \text{ avtar}")
TOPIC_URL = "enkellaering.no/pensum/1t/vekstfart-og-derivasjon/drofting-med-derivasjon"
AGENDA = [
    "Hva sier regelen?",
    "Et eksempel steg for steg",
    "Flere faktorer",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Layout: the graph on the left with its fortegnslinje right under it, on the same x-scale;
# the algebra in a column on the right.
GRAPH_CENTER = LEFT * 2.6 + UP * 1.0
LABEL_X = -5.55  # right edge of the fortegnslinje names, just left of the graph
NUM_Y = -1.3  # the x-values of the zeros, above the fortegnslinje
ROW_Y = (-1.85, -2.45, -3.05)
RIGHT_X = 3.9  # centre of the right-hand column


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def cubic(x: float) -> float:
    return x**3 - 3 * x


def parabola(x: float) -> float:
    return x**2 - 6 * x


def exam_f(x: float) -> float:
    return x**3 - 3 * x**2 + 2


def graph_axes(x_range, y_range, hide=()) -> Axes:
    """The graph on the left. `hide` drops x-axis numbers that a guide line would run through."""
    return Axes(
        x_range=x_range, y_range=y_range, x_length=5.4, y_length=3.6,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": 20},
        x_axis_config={"numbers_to_exclude": [0, *hide]},
    ).move_to(GRAPH_CENTER)


def tangent(axes: Axes, x0: float, y0: float, slope: float, half: float = 1.0, arrow: bool = False) -> VMobject:
    """The tangent through (x0, y0), drawn with the same length on screen however steep it is."""
    p = axes.c2p(x0, y0)
    d = axes.c2p(x0 + 1, y0 + slope) - p
    d = d / np.linalg.norm(d) * half
    if arrow:  # pointing to the right: «går du mot høyre …»
        return Arrow(p - d, p + d, buff=0, color=ACCENT, stroke_width=5, max_tip_length_to_length_ratio=0.15)
    return Line(p - d, p + d, color=ACCENT, stroke_width=5)


def screen_xs(axes: Axes, zeros) -> list[float]:
    lo, hi = axes.x_range[:2]
    return [axes.c2p(x, 0)[0] for x in (lo, *zeros, hi)]


def sign_row(axes: Axes, y: float, name: str, zeros, signs, gap: float = 0.18) -> VGroup:
    """One line of a fortegnslinje on the graph's x-scale: solid where positive, dashed where negative, 0 at
    each zero. Parts: [0] the name, [1] one segment per interval, [2] the zeros."""
    xs = screen_xs(axes, zeros)
    parts = VGroup()
    for i, (a, b, positive) in enumerate(zip(xs, xs[1:], signs)):
        start = np.array([a + (gap if i else 0), y, 0])
        end = np.array([b - (gap if i < len(signs) - 1 else 0), y, 0])
        if positive:
            parts.add(Line(start, end, color=FG, stroke_width=4))
        else:
            parts.add(DashedLine(start, end, color=FG, stroke_width=4, dash_length=0.1, dashed_ratio=0.55))
    zero_marks = VGroup(*(MathTex("0", font_size=30).move_to([axes.c2p(z, 0)[0], y, 0]) for z in zeros))
    label = MathTex(name, font_size=32)
    label.move_to([LABEL_X - label.width / 2, y, 0])
    return VGroup(label, parts, zero_marks)


def zero_numbers(axes: Axes, zeros) -> VGroup:
    return VGroup(*(MathTex(f"{z:g}", font_size=28, color=MUTED).move_to([axes.c2p(z, 0)[0], NUM_Y, 0])
                    for z in zeros))


def interval_words(axes: Axes, y: float, zeros, words) -> VGroup:
    xs = screen_xs(axes, zeros)
    return VGroup(*(
        Text(w, font_size=24, color=ACCENT if w == "vokser" else MUTED).move_to([(a + b) / 2, y, 0])
        for a, b, w in zip(xs, xs[1:], words)
    ))


def guides(axes: Axes, points) -> VGroup:
    """Faint lines from the graph's turning points down to the x-values over the fortegnslinje."""
    return VGroup(*(
        DashedLine(axes.c2p(x, y), [axes.c2p(x, 0)[0], NUM_Y + 0.25, 0], color=AXIS, stroke_width=2,
                   stroke_opacity=0.6, dash_length=0.08)
        for x, y in points
    ))


def step(text: str, *body: Mobject, buff: float = 0.15) -> VGroup:
    """A numbered step in the right-hand column: a small grey caption over its maths."""
    return VGroup(Text(text, font_size=24, color=MUTED), *body).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def column(*items: Mobject, buff: float = 0.4) -> VGroup:
    col = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)
    fit(col, 5.8)
    return col.move_to([RIGHT_X, 0.1, 0])


class VoksendeOgAvtagende(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.the_rule()
        self.example()
        self.factors()
        self.mistakes()
        self.exam_task()
        self.summary()
        self.chapters.save()

    # --- helpers ---------------------------------------------------------------------------

    def clear(self):
        if self.mobjects:
            self.play(*(FadeOut(m) for m in self.mobjects), run_time=0.6)

    def section(self, number: int) -> Mobject:
        """Start a chapter: record its time and show its heading."""
        self.chapters.start(AGENDA[number - 1], self.renderer.time)
        return self.heading(number)

    def heading(self, number: int) -> Mobject:
        """The heading alone, for a chapter's second screen."""
        h = Text(f"{number}  {AGENDA[number - 1]}", font_size=30, color=MUTED).to_corner(UL, buff=0.5)
        rule = Line(h.get_left(), h.get_left() + RIGHT * 2.2, color=ACCENT, stroke_width=4).next_to(h, DOWN, 0.12, LEFT)
        group = VGroup(h, rule)
        self.play(FadeIn(group, shift=RIGHT * 0.2), run_time=0.6)
        return group

    def rule_card(self, font_size: int = 40) -> VGroup:
        rules = VGroup(*(MathTex(r, font_size=font_size) for r in RULE)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        card = SurroundingRectangle(rules, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rules)

    # --- intro: a tangent slides along a cubic and draws the fortegnslinje, then the agenda ---------

    def intro(self):
        axes = graph_axes([-2.2, 2.2, 1], [-3, 3, 1], hide=[-1])
        graph = axes.plot(cubic, x_range=[-2.1, 2.1], color=FG, stroke_width=5)
        a = ValueTracker(-2.0)
        line = always_redraw(lambda: tangent(axes, a.get_value(), cubic(a.get_value()), 3 * a.get_value() ** 2 - 3))
        dot = always_redraw(lambda: Dot(axes.c2p(a.get_value(), cubic(a.get_value())), radius=0.1, color=ACCENT))
        label = MathTex(r"f(x) = x^3 - 3x", font_size=36)
        states = {s: MathTex(rf"f'(x) {s} 0", font_size=36, color=ACCENT) for s in (">", "=", "<")}
        top = VGroup(label, states[">"]).arrange(RIGHT, buff=0.8).next_to(axes, UP, 0.2)
        for s in states.values():
            s.move_to(states[">"])
        readout = states[">"].copy()

        nums = zero_numbers(axes, [-1, 1])
        row = sign_row(axes, ROW_Y[0], "f'(x)", [-1, 1], [True, False, True])
        words = interval_words(axes, ROW_Y[0] - 0.6, [-1, 1], ["vokser", "avtar", "vokser"])
        lines = guides(axes, [(-1, 2), (1, -2)])

        title = fit(Text("Voksende og avtagende", font_size=56, weight=BOLD), 5.8)
        sub = fit(Text("Matematikk 1T · Vekstfart og derivasjon", font_size=26, color=MUTED), 5.8)
        card = self.rule_card()
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to([RIGHT_X, 0.2, 0])
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, line, dot, label, readout, row[0], right, brand)

        with self.voiceover(
            f"Se på tangenten som glir langs grafen. {mark('up')}Her heller den oppover. Stigningstallet, altså "
            "f derivert av x, er positivt, og grafen stiger. Under grafen tegner vi det som en heltrukken linje. "
            f"{mark('down')}Her blir tangenten vannrett, og så heller den nedover. f derivert er negativ, grafen "
            f"synker, og linja blir stiplet. {mark('up2')}Så blir den vannrett igjen, og grafen stiger. "
            f"{mark('rule')}Det er hele regelen: er f derivert positiv, vokser f. Er den negativ, avtar f. "
            f"{mark('line')}Og linja nederst, fortegnslinja for f derivert, viser deg hvor."
        ):
            self.play(Flash(dot, color=ACCENT, line_length=0.25), run_time=0.8)
            self.wait_until_bookmark("up")
            self.play(a.animate.set_value(-1), Create(row[1][0]), FadeIn(words[0]), run_time=3, rate_func=linear)
            self.play(Transform(readout, states["="]), FadeIn(row[2][0]), FadeIn(nums[0]), Create(lines[0]),
                      run_time=0.6)
            self.wait_until_bookmark("down")
            self.play(Transform(readout, states["<"]), run_time=0.4)
            self.play(a.animate.set_value(1), Create(row[1][1]), FadeIn(words[1]), run_time=4, rate_func=linear)
            self.play(Transform(readout, states["="]), FadeIn(row[2][1]), FadeIn(nums[1]), Create(lines[1]),
                      run_time=0.6)
            self.wait_until_bookmark("up2")
            self.play(Transform(readout, states[">"]), run_time=0.4)
            self.play(a.animate.set_value(2), Create(row[1][2]), FadeIn(words[2]), run_time=2.5, rate_func=linear)
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
            self.wait_until_bookmark("line")
            self.play(Indicate(row[1], color=ACCENT, scale_factor=1.03), run_time=1.2)
        line.clear_updaters()
        dot.clear_updaters()

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for name, t in zip(names, AGENDA):
            shown = self.chapters.shown(t)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva regelen sier, og hvorfor den stemmer. "
            f"{mark('r2')}Så regner vi et eksempel steg for steg, {mark('r3')}og ser hvordan du lager fortegnslinja "
            f"når f derivert har flere faktorer. {mark('r4')}Vi går gjennom de vanligste feilene, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, line, dot, label, readout, row, nums, words, lines, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, r in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier regelen ----------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        axes = graph_axes([-2.2, 2.2, 1], [-3, 3, 1])
        axes.move_to(GRAPH_CENTER + DOWN * 1.2)
        graph = axes.plot(cubic, x_range=[-2.1, 2.1], color=FG, stroke_width=5)
        label = MathTex(r"f(x) = x^3 - 3x", font_size=34).next_to(axes, UP, 0.15)
        up = tangent(axes, -1.6, cubic(-1.6), 3 * 1.6**2 - 3, half=1.0, arrow=True)
        down = tangent(axes, 0, 0, -3, half=1.0, arrow=True)
        up_dot = Dot(axes.c2p(-1.6, cubic(-1.6)), radius=0.09, color=ACCENT)
        down_dot = Dot(axes.c2p(0, 0), radius=0.09, color=ACCENT)
        up_note = MathTex(r"f' > 0", font_size=34, color=ACCENT).next_to(up.get_end(), LEFT, 0.2)
        down_note = MathTex(r"f' < 0", font_size=34, color=ACCENT).next_to(axes.c2p(0.5, 1.5), RIGHT, 0)

        what = Text("f′(x) er stigningstallet til tangenten", font_size=28)
        card = self.rule_card(44)
        how = VGroup(
            Text("Slik gjør du:", font_size=26, color=MUTED),
            Text("1  Deriver, og faktoriser f′(x)", font_size=26),
            Text("2  Lag fortegnslinje for f′", font_size=26),
            Text("3  Les av hvor f′ er positiv og negativ", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        col = column(what, card, how, buff=0.55)
        with self.voiceover(
            "Hvorfor stemmer regelen? f derivert av x er stigningstallet til tangenten. "
            f"{mark('up')}Er det positivt, heller tangenten oppover. Går du mot høyre langs grafen, går du oppover. "
            f"Da sier vi at f vokser. {mark('down')}Er stigningstallet negativt, heller tangenten nedover. Går du "
            f"mot høyre, går du nedover, og f avtar. {mark('rule')}Så regelen er: f derivert større enn null betyr "
            "at f vokser, og f derivert mindre enn null betyr at f avtar. Fortegnet til f derivert er alt du trenger."
        ):
            self.play(Create(axes), Create(graph), FadeIn(label), FadeIn(what), run_time=1.5)
            self.wait_until_bookmark("up")
            self.play(GrowFromCenter(up_dot), GrowArrow(up), FadeIn(up_note))
            self.wait_until_bookmark("down")
            self.play(GrowFromCenter(down_dot), GrowArrow(down), FadeIn(down_note))
            self.wait_until_bookmark("rule")
            self.play(FadeIn(card[0]), Write(card[1][0]))
            self.play(Write(card[1][1]))
        with self.voiceover(
            f"Hvor er f derivert positiv, og hvor er den negativ? Det finner du i tre steg. {mark('s1')}Deriver, og "
            f"faktoriser f derivert. {mark('s2')}Lag en fortegnslinje for f derivert. {mark('s3')}Og les av hvor "
            "den er positiv og negativ. La oss se det på et eksempel."
        ):
            self.play(FadeIn(how[0]))
            for i in (1, 2, 3):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(how[i], shift=RIGHT * 0.2), run_time=0.5)
        self.clear()

    # --- 2 · et eksempel steg for steg ---------------------------------------------------------

    def example(self):
        self.section(2)
        axes = graph_axes([-1, 7, 1], [-10, 4, 2])
        graph = axes.plot(parabola, x_range=[-0.2, 6.2], color=FG, stroke_width=5)
        nums = zero_numbers(axes, [3])
        row = sign_row(axes, ROW_Y[0], "f'(x)", [3], [False, True])
        words = interval_words(axes, ROW_Y[0] - 0.6, [3], ["avtar", "vokser"])
        guide = guides(axes, [(3, -9)])

        f = MathTex(r"f(x) = x^2 - 6x", font_size=44)
        d = MathTex(r"f'(x) = 2x - 6 = 2(x - 3)", font_size=40)
        test = MathTex(r"f'(0) = -6 < 0, \qquad f'(4) = 2 > 0", font_size=36)
        res = VGroup(
            MathTex(r"f \text{ avtar for } x < 3", font_size=40),
            MathTex(r"f \text{ vokser for } x > 3", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        steps = (step("1  Deriver og faktoriser", d), step("2  Fortegnslinje for f′", test), step("3  Les av", res, buff=0.35))  # room for the box round res
        col = column(f, *steps, buff=0.5)
        res_box = SurroundingRectangle(res, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Ta f av x lik x i andre minus seks x. {mark('s1')}Steg én: deriver og faktoriser. f derivert av x er "
            f"to x minus seks, {mark('fac')}og det er det samme som to ganger parentes x minus tre. "
            f"{mark('zero')}f derivert er null når x er tre. Bare der kan fortegnet skifte."
        ):
            self.play(Create(axes), Write(f), run_time=1.5)
            self.wait_until_bookmark("s1")
            self.play(FadeIn(steps[0][0]), Write(d[0][:10]))  # f'(x) = 2x - 6
            self.wait_until_bookmark("fac")
            self.play(Write(d[0][10:]))
            self.wait_until_bookmark("zero")
            self.play(FadeIn(row[0]), FadeIn(nums), FadeIn(row[2]))
        with self.voiceover(
            f"{mark('s2')}Steg to: fortegnslinja. Er x mindre enn tre, er x minus tre negativ, og da er f derivert "
            f"negativ. Det tegner vi stiplet. {mark('pos')}Er x større enn tre, er f derivert positiv: heltrukken "
            f"linje. {mark('test')}Er du usikker, setter du inn et tall på hver side. f derivert av null er minus "
            f"seks, og f derivert av fire er to. {mark('s3')}Steg tre: les av. f avtar når x er mindre enn tre, og "
            f"vokser når x er større enn tre. {mark('graph')}Grafen bekrefter det: den synker helt ned til x lik "
            "tre, og stiger etterpå."
        ):
            self.wait_until_bookmark("s2")
            self.play(FadeIn(steps[1][0]), Create(row[1][0]), FadeIn(words[0]))
            self.wait_until_bookmark("pos")
            self.play(Create(row[1][1]), FadeIn(words[1]))
            self.wait_until_bookmark("test")
            self.play(Write(test))
            self.wait_until_bookmark("s3")
            self.play(FadeIn(steps[2][0]), Write(res), Create(res_box))
            self.wait_until_bookmark("graph")
            self.play(Create(graph), run_time=2)
            self.play(Create(guide))
        self.wait(1.5)  # let the finished graph and fortegnslinje sit
        self.clear()

    # --- 3 · flere faktorer --------------------------------------------------------------------

    def factors(self):
        self.section(3)
        axes = graph_axes([-2.2, 2.2, 1], [-3, 3, 1], hide=[-1])
        graph = axes.plot(cubic, x_range=[-2.1, 2.1], color=FG, stroke_width=5)
        nums = zero_numbers(axes, [-1, 1])
        rows = VGroup(
            sign_row(axes, ROW_Y[0], "x + 1", [-1], [False, True]),
            sign_row(axes, ROW_Y[1], "x - 1", [1], [False, True]),
            sign_row(axes, ROW_Y[2], "f'(x)", [-1, 1], [True, False, True]),
        )
        words = interval_words(axes, ROW_Y[2] - 0.55, [-1, 1], ["vokser", "avtar", "vokser"])
        lines = guides(axes, [(-1, 2), (1, -2)])

        f = MathTex(r"f(x) = x^3 - 3x", font_size=42)
        d1 = MathTex(r"f'(x) = 3x^2 - 3", font_size=40)
        d2 = MathTex(r"= 3(x^2 - 1)", font_size=40)
        d3 = MathTex(r"= 3(x + 1)(x - 1)", font_size=40)
        three = Text("3 er positiv: endrer ikke fortegnet", font_size=24, color=MUTED)
        signs = MathTex(r"(-)\cdot(-) = +, \quad (+)\cdot(-) = -", font_size=36)
        res = VGroup(
            MathTex(r"f \text{ vokser for } x < -1 \text{ og } x > 1", font_size=38),
            MathTex(r"f \text{ avtar for } -1 < x < 1", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col = column(f, VGroup(d1, d2, d3, three).arrange(DOWN, aligned_edge=LEFT, buff=0.2), signs, res, buff=0.5)
        d2.align_to(d1[0][5], LEFT)  # under the = of the line above
        d3.align_to(d1[0][5], LEFT)
        res_box = SurroundingRectangle(res, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            "Ofte har f derivert flere faktorer. Da lager du én linje for hver. "
            f"{mark('f')}Vi går tilbake til grafen fra starten: f av x er lik x i tredje minus tre x. "
            f"{mark('d')}f derivert av x er tre x i andre minus tre. {mark('fac')}Sett tre utenfor, "
            f"{mark('conj')}og bruk konjugatsetningen: tre ganger x pluss én, ganger x minus én. "
            f"{mark('three')}Treeren er positiv, så den endrer aldri fortegnet. Den trenger ingen egen linje."
        ):
            self.play(Create(axes), Write(f), run_time=1.5)
            self.wait_until_bookmark("d")
            self.play(Write(d1))
            self.wait_until_bookmark("fac")
            self.play(Write(d2))
            self.wait_until_bookmark("conj")
            self.play(Write(d3), run_time=1.5)
            self.wait_until_bookmark("three")
            self.play(FadeIn(three))
        with self.voiceover(
            f"{mark('r1')}x pluss én er null når x er minus én. Den er negativ til venstre og positiv til høyre. "
            f"{mark('r2')}x minus én er null når x er én, og igjen negativ til venstre og positiv til høyre. "
            f"{mark('r3')}Linja for f derivert får du ved å gange fortegnene i hvert intervall. "
            f"{mark('a')}Helt til venstre er begge negative, og minus ganger minus er pluss. "
            f"{mark('b')}I midten er det pluss ganger minus, altså minus. {mark('c')}Og til høyre er begge positive."
        ):
            self.wait_until_bookmark("r1")
            self.play(FadeIn(nums[0]), FadeIn(rows[0][0]), FadeIn(rows[0][2]), Create(rows[0][1]))
            self.wait_until_bookmark("r2")
            self.play(FadeIn(nums[1]), FadeIn(rows[1][0]), FadeIn(rows[1][2]), Create(rows[1][1]))
            self.wait_until_bookmark("r3")
            self.play(FadeIn(rows[2][0]), FadeIn(rows[2][2]))
            self.wait_until_bookmark("a")
            self.play(Create(rows[2][1][0]), Write(signs[0][:10]))
            self.wait_until_bookmark("b")
            self.play(Create(rows[2][1][1]), Write(signs[0][10:]))
            self.wait_until_bookmark("c")
            self.play(Create(rows[2][1][2]))
        with self.voiceover(
            f"{mark('read')}Les av: f vokser når x er mindre enn minus én, avtar mellom minus én og én, og vokser "
            f"igjen når x er større enn én. {mark('graph')}Akkurat som tangenten viste deg i starten."
        ):
            self.wait_until_bookmark("read")
            self.play(Write(res), Create(res_box), FadeIn(words))
            self.wait_until_bookmark("graph")
            self.play(Create(graph), run_time=1.8)
            self.play(Create(lines))
        self.wait(1.5)  # let the finished graph and fortegnslinje sit
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        axes = graph_axes([-1, 7, 1], [-10, 4, 2])
        axes.move_to(GRAPH_CENTER + DOWN * 1.2)
        graph = axes.plot(parabola, x_range=[-0.2, 6.2], color=FG, stroke_width=5)
        dot = Dot(axes.c2p(4, -8), radius=0.1, color=ACCENT)
        point = MathTex(r"(4,\ -8)", font_size=30, color=ACCENT).next_to(dot, RIGHT, 0.2)
        line = tangent(axes, 4, -8, 2, half=1.1)

        f = MathTex(r"f(x) = x^2 - 6x", font_size=42)
        wrong = VGroup(
            MathTex(r"f(4) = 16 - 24 = -8 < 0", font_size=40, color=RED),
            MathTex(r"\Rightarrow\ f \text{ avtar?}", font_size=40, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        right = VGroup(
            MathTex(r"f'(4) = 2 \cdot 4 - 6 = 2 > 0", font_size=40, color=GREEN),
            MathTex(r"\Rightarrow\ f \text{ vokser i } x = 4", font_size=40, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        note = Text("f < 0: grafen ligger under x-aksen\nf′ < 0: grafen synker", font_size=24, color=MUTED,
                    line_spacing=1.2)
        col = column(f, wrong, right, note, buff=0.5)
        with self.voiceover(
            "Den vanligste feilen er å se på fortegnet til f, i stedet for f derivert. "
            f"{mark('f')}Ta x i andre minus seks x igjen, og se på x lik fire. {mark('w')}f av fire er seksten minus "
            "tjuefire, altså minus åtte. Grafen ligger under x-aksen, og mange konkluderer med at f avtar. "
            f"{mark('x')}Det er feil. {mark('r')}f derivert av fire er to, og det er positivt. "
            f"{mark('t')}Tangenten heller oppover, så f vokser i x lik fire. {mark('n')}At f er negativ, betyr bare at "
            "grafen ligger under x-aksen. Om den stiger eller synker, er det f derivert som avgjør."
        ):
            self.play(Create(axes), Create(graph), Write(f), run_time=1.5)
            self.wait_until_bookmark("f")
            self.play(GrowFromCenter(dot), FadeIn(point))
            self.wait_until_bookmark("w")
            self.play(Write(wrong))
            self.wait_until_bookmark("x")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("r")
            self.play(Write(right[0]))
            self.wait_until_bookmark("t")
            self.play(Create(line), Write(right[1]))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("n")
            self.play(FadeIn(note))
        self.clear()

        self.heading(4)
        axes = graph_axes([-2.2, 2.2, 1], [-3, 3, 1])
        axes.move_to(GRAPH_CENTER + DOWN * 1.2)
        graph = axes.plot(cubic, x_range=[-2.1, 2.1], color=FG, stroke_width=5)
        dot = Dot(axes.c2p(-2, -2), radius=0.1, color=ACCENT)
        line = tangent(axes, -2, -2, 9, half=0.8)
        d = MathTex(r"f'(x) = 3(x + 1)(x - 1)", font_size=42)
        wrong = VGroup(
            MathTex(r"x - 1 < 0 \text{ for } x < 1", font_size=40, color=RED),
            MathTex(r"\Rightarrow\ f \text{ avtar for } x < 1", font_size=40, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        check = MathTex(r"f'(-2) = 3 \cdot (-1) \cdot (-3) = 9 > 0", font_size=40)
        right = VGroup(
            MathTex(r"f \text{ vokser for } x < -1", font_size=40, color=GREEN),
            MathTex(r"f \text{ avtar for } -1 < x < 1", font_size=40, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        col = column(d, wrong, check, right, buff=0.5)
        with self.voiceover(
            "Den andre feilen er å glemme en faktor. "
            f"{mark('d')}Her er f derivert lik tre ganger x pluss én, ganger x minus én. {mark('w')}Noen ser bare på "
            "x minus én. Den er negativ når x er mindre enn én, så de skriver at f avtar for alle x mindre enn én. "
            f"{mark('c')}Men sjekk x lik minus to: tre ganger minus én ganger minus tre er ni. Positivt! "
            f"{mark('g')}Og på grafen stiger tangenten bratt der. {mark('r')}For x mindre enn minus én er begge "
            "faktorene negative, og minus ganger minus er pluss. Derfor trenger du én linje for hver faktor."
        ):
            self.play(Create(axes), Create(graph), Write(d), run_time=1.5)
            self.wait_until_bookmark("w")
            self.play(Write(wrong))
            self.wait_until_bookmark("c")
            self.play(Write(check))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("g")
            self.play(GrowFromCenter(dot), Create(line))
            self.wait_until_bookmark("r")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2023 · Del 2 · Oppgave 6", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # Word for word from the task (bokmål, PDF page 21); the dialogue between them belongs to b).
        inner = VGroup(
            MarkupText("Funksjonen <i>f</i> er gitt ved", font_size=30),
            MathTex(r"f(x) = x^3 - 3x^2 + 2", font_size=46),
            MarkupText("Bestem koordinatene til eventuelle topp- og bunnpunkter\npå grafen til <i>f</i>.",
                       font_size=30),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        inner[1].set_x(inner.get_x())
        box = SurroundingRectangle(inner, color=LINE, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        task = VGroup(
            Text("Trym og Eira arbeider med oppgaven nedenfor.", font_size=30),
            VGroup(box, inner),
            Text("…", font_size=30, color=MUTED),
            Text("a) Løs oppgaven elevene arbeider med.", font_size=30),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        fit(task, config.frame_width - 2.2).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2023, del 2. "
            f"{mark('task')}To elever, Trym og Eira, arbeider med denne oppgaven: Funksjonen f er gitt ved f av x lik "
            "x i tredje minus tre x i andre pluss to. Bestem koordinatene til eventuelle topp- og bunnpunkter på "
            f"grafen til f. {mark('a')}I oppgave a skal du løse oppgaven elevene arbeider med. "
            f"{mark('hint')}Et toppunkt er der f slutter å vokse og begynner å avta. Så fortegnslinja for f derivert "
            "er nøkkelen. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(Write(task[0]), FadeIn(task[1][0]), Write(task[1][1]), run_time=2.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(task[2]), Write(task[3]), run_time=1.2)
            self.wait_until_bookmark("hint")
            self.play(Circumscribe(task[1], color=ACCENT, fade_out=True), run_time=1.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        axes = graph_axes([-1.2, 3.2, 1], [-3, 3, 1])
        graph = axes.plot(exam_f, x_range=[-1.1, 3.1], color=FG, stroke_width=5)
        nums = zero_numbers(axes, [0, 2])
        rows = VGroup(
            sign_row(axes, ROW_Y[0], "3x", [0], [False, True]),
            sign_row(axes, ROW_Y[1], "x - 2", [2], [False, True]),
            sign_row(axes, ROW_Y[2], "f'(x)", [0, 2], [True, False, True]),
        )
        words = interval_words(axes, ROW_Y[2] - 0.55, [0, 2], ["vokser", "avtar", "vokser"])
        lines = guides(axes, [(0, -3), (2, -2)])  # x = 0 starts at the bottom: the y-axis is already there

        d1 = MathTex(r"f'(x) = 3x^2 - 6x", font_size=40)
        d2 = MathTex(r"= 3x(x - 2)", font_size=40)
        res = VGroup(
            MathTex(r"f \text{ vokser for } x < 0 \text{ og } x > 2", font_size=38),
            MathTex(r"f \text{ avtar for } 0 < x < 2", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col = column(VGroup(d1, d2).arrange(DOWN, aligned_edge=LEFT, buff=0.2), res, buff=0.6).to_edge(UP, buff=1.6)
        d2.align_to(d1[0][5], LEFT)
        res_box = SurroundingRectangle(res, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Vi starter med å derivere. {mark('d')}f derivert av x er tre x i andre minus seks x. "
            f"{mark('fac')}Sett tre x utenfor: tre x ganger parentes x minus to. Så f derivert er null når x er null, "
            f"og når x er to. {mark('r1')}Tre x er negativ til venstre for null og positiv til høyre. "
            f"{mark('r2')}x minus to er negativ til venstre for to og positiv til høyre. "
            f"{mark('r3')}Gang fortegnene: pluss, minus, pluss. "
            f"{mark('read')}Altså vokser f når x er mindre enn null, avtar mellom null og to, og vokser igjen når x "
            f"er større enn to. {mark('graph')}Grafen viser det samme."
        ):
            self.play(Create(axes))
            self.wait_until_bookmark("d")
            self.play(Write(d1))
            self.wait_until_bookmark("fac")
            self.play(Write(d2))
            self.wait_until_bookmark("r1")
            self.play(FadeIn(nums[0]), FadeIn(rows[0][0]), FadeIn(rows[0][2]), Create(rows[0][1]))
            self.wait_until_bookmark("r2")
            self.play(FadeIn(nums[1]), FadeIn(rows[1][0]), FadeIn(rows[1][2]), Create(rows[1][1]))
            self.wait_until_bookmark("r3")
            self.play(FadeIn(rows[2][0]), FadeIn(rows[2][2]), Create(rows[2][1]), run_time=1.5)
            self.wait_until_bookmark("read")
            self.play(Write(res), Create(res_box), FadeIn(words))
            self.wait_until_bookmark("graph")
            self.play(Create(graph), run_time=1.8)
            self.play(Create(lines))

        top = Dot(axes.c2p(0, 2), radius=0.1, color=ACCENT)
        bottom = Dot(axes.c2p(2, -2), radius=0.1, color=ACCENT)
        top_label = MathTex(r"(0,\ 2)", font_size=30, color=ACCENT).next_to(top, UR, 0.1).shift(RIGHT * 0.15)  # clear of the y-axis tip
        bottom_label = MathTex(r"(2,\ -2)", font_size=30, color=ACCENT).next_to(bottom, DR, 0.05)  # clear of the guide line under it
        t1 = MathTex(r"x = 0:\ \ f' \text{ går fra } + \text{ til } -", font_size=36)
        t2 = MathTex(r"f(0) = 0 - 0 + 2 = 2", font_size=36)
        b1 = MathTex(r"x = 2:\ \ f' \text{ går fra } - \text{ til } +", font_size=36)
        b2 = MathTex(r"f(2) = 8 - 12 + 2 = -2", font_size=36)
        answer = VGroup(
            MathTex(r"\text{Toppunkt: } (0,\ 2)", font_size=40),
            MathTex(r"\text{Bunnpunkt: } (2,\ -2)", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col2 = column(VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.15),
                      VGroup(b1, b2).arrange(DOWN, aligned_edge=LEFT, buff=0.15), answer, buff=0.5)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        with self.voiceover(
            f"Nå til topp- og bunnpunktene. {mark('t')}I x lik null går f fra å vokse til å avta. Da er det et "
            f"toppunkt. {mark('t2')}y-verdien finner du i f, ikke i f derivert: f av null er to. "
            f"{mark('b')}I x lik to går f fra å avta til å vokse. Det er et bunnpunkt. {mark('b2')}f av to er åtte "
            f"minus tolv pluss to, altså minus to. {mark('ans')}Toppunktet er null, to, og bunnpunktet er to, minus "
            "to. Dette er del 2, så du kan gjerne kontrollere svaret med CAS eller ved å tegne grafen."
        ):
            self.play(FadeOut(VGroup(d1, d2, res, res_box)))
            self.wait_until_bookmark("t")
            self.play(Write(t1), GrowFromCenter(top))
            self.wait_until_bookmark("t2")
            self.play(Write(t2), FadeIn(top_label))
            self.wait_until_bookmark("b")
            self.play(Write(b1), GrowFromCenter(bottom))
            self.wait_until_bookmark("b2")
            self.play(Write(b2), FadeIn(bottom_label))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card = self.rule_card(52).shift(UP * 1.4)
        recap = VGroup(
            Text("1. f′(x) er stigningstallet til tangenten", font_size=28),
            Text("2. Deriver, og faktoriser f′(x)", font_size=28),
            Text("3. Én linje for hver faktor, gang fortegnene", font_size=28),
            Text("4. Se på fortegnet til f′, ikke til f", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: f derivert av x er stigningstallet til tangenten. Er f derivert positiv, vokser f. "
            "Er den negativ, avtar f. For å finne ut hvor, deriverer og faktoriserer du, lager én linje for hver "
            "faktor, og ganger fortegnene til en linje for f derivert. Og husk: det er fortegnet til f derivert du "
            f"ser på, ikke fortegnet til f. {mark('more')}Vil du øve mer, finner du oppgaver med hint og "
            "løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
