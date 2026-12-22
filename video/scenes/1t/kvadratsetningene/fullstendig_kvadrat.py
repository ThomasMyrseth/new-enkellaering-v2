"""Fullstendig kvadrat · Matematikk 1T · Algebra, identiteter og bevis · Kvadratsetningene og faktorisering.

Content: server/knowledge_base/1t/algebra/kvadratsetningene.md, rule «Fullstendig kvadrat».
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 2, Utdanningsdirektoratet, PDF page 13 (bokmål).
The KB's exam tasks for this topic (area identities) don't use the rule, so the video uses this one instead.
The solutions are our own. Every number was checked with sympy: x² + bx = (x + b/2)² − (b/2)²;
x² + 6x + 9 = (x + 3)², so x² + 6x = (x + 3)² − 9; x² − 4x = (x − 2)² − 4;
x² + 6x + 5 = (x + 3)² − 9 + 5 = (x + 3)² − 4, bunnpunkt (−3, −4); (x + 3)² = 4 gives x = −1 or −5,
and (x + 3)² − 2² = (x + 1)(x + 5); at x = 0, (x + 3)² + 5 = 14 but x² + 6x + 5 = 5;
(x + 6)² − 36 = x² + 12x, and 2x² + 12x + 10 = 2(x² + 6x + 5) = 2(x + 3)² − 8;
x² − 4x − 12 = (x − 2)² − 4 − 12 = (x − 2)² − 16 < 0 gives −4 < x − 2 < 4, so −2 < x < 6
(sympy's solve_univariate_inequality agrees), bunnpunkt (2, −16), roots −2 and 6.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/kvadratsetningene/fullstendig_kvadrat.py FullstendigKvadrat
With voice:            uv run manim -ql scenes/1t/kvadratsetningene/fullstendig_kvadrat.py FullstendigKvadrat
Final:                 uv run manim -qh scenes/1t/kvadratsetningene/fullstendig_kvadrat.py FullstendigKvadrat
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# \Big instead of \left/\right: MathTex sets each part on its own, and \left( can't stand alone.
RULE = ["x^2 + bx", "=", r"\Big(x + ", r"\frac{b}{2}", r"\Big)^2", "-", r"\Big(", r"\frac{b}{2}", r"\Big)^2"]
TOPIC_URL = "enkellaering.no/pensum/1t/algebra/kvadratsetningene"
AGENDA = [
    "Hva er fullstendig kvadrat?",
    "Eksempel: finn bunnpunktet",
    "Løs en likning",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def example_axes(x_length=6.0, y_length=5.0, font_size=22) -> Axes:
    """Axes for y = x² + 6x + 5. The y numbers sit right of the axis, where the graph never goes;
    −5 and −1 are left out because the graph crosses there (a scene labels them itself)."""
    return Axes(
        x_range=[-7, 1, 1], y_range=[-6, 6, 2], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": font_size},
        x_axis_config={"numbers_to_exclude": [-5, -1, 0]},
        y_axis_config={"label_direction": RIGHT},
    )


def example_graph(axes: Axes) -> Mobject:
    """y = x² + 6x + 5 = (x + 3)² − 4, from x = −6 to 0 (y = 5 at both ends)."""
    return axes.plot(lambda x: x * x + 6 * x + 5, x_range=[-6, 0], color=FG, stroke_width=5)


def box(w: float, h: float, ul: np.ndarray, fill: str, opacity: float) -> Rectangle:
    """A rectangle with its upper-left corner at ul: one piece of the area picture."""
    r = Rectangle(width=w, height=h, stroke_color=FG, stroke_width=3, fill_color=fill, fill_opacity=opacity)
    return r.move_to(ul + np.array([w / 2, -h / 2, 0]))


def quarter_turn_pivot(start: np.ndarray, end: np.ndarray) -> np.ndarray:
    """The point a clockwise quarter turn must pivot on to carry the centre start to end."""
    ux, uy = (end - start)[:2]
    d = np.array([-(ux + uy) / 2, (ux - uy) / 2, 0])
    return start - d


class FullstendigKvadrat(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.solve()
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

    def stack(self, first: Mobject, *rest: Mobject, buff=0.4) -> VGroup:
        """Lines under first with their leading "=" under first's "=" (the last glyph of first[0])."""
        anchor = first[0][-1]
        prev = first
        for line in rest:
            line.next_to(prev, DOWN, buff)
            line.shift(RIGHT * (anchor.get_x() - line[0][0].get_x()))
            prev = line
        return VGroup(first, *rest)

    # --- intro: a bottom point you can read off, then the agenda ------------------------------

    def intro(self):
        axes = example_axes().shift(LEFT * 3.4 + DOWN * 0.4)
        graph = example_graph(axes)
        label = MathTex("y", "=", "x^2 + 6x + 5", font_size=40).next_to(axes, UP, 0.15)

        title = fit(Text("Fullstendig kvadrat", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Kvadratsetningene", font_size=26, color=MUTED)
        formula = fit(MathTex(*RULE, font_size=44), 5.6)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label, right, brand)

        dot = Dot(axes.c2p(-3, -4), radius=0.12, color=ACCENT)
        dot_label = MathTex("(-3,\\ -4)", font_size=34, color=ACCENT).next_to(dot, DOWN, 0.2)
        rewritten = MathTex("y", "=", "(x + 3)^2 - 4", font_size=40).move_to(label)
        with self.voiceover(
            f"Hvor ligger bunnpunktet på denne grafen? {mark('pt')}Her, i punktet minus tre, minus fire. "
            f"{mark('eq')}Det kan du finne uten å derivere. Skriv x i andre pluss seks x pluss fem om til "
            "x pluss tre i andre, minus fire, så leser du det rett av. "
            f"{mark('f')}Den omskrivingen kalles fullstendig kvadrat."
        ):
            self.play(Indicate(graph, color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("pt")
            self.play(GrowFromCenter(dot), Flash(dot, color=ACCENT, line_length=0.25), FadeIn(dot_label), run_time=0.8)
            self.wait_until_bookmark("eq")
            self.play(TransformMatchingTex(label, rewritten))
            self.wait_until_bookmark("f")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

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
            f"I denne videoen ser vi først {mark('r1')}hva fullstendig kvadrat er, med en figur. "
            f"{mark('r2')}Så bruker vi det til å finne et bunnpunkt, {mark('r3')}og til å løse en likning. "
            f"{mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, rewritten, dot, dot_label, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er det: the area picture ---------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        X, T = 2.8, 1.2  # the side x, and the 3 that is half of 6
        ul = np.array([-5.6, 2.0, 0])
        sq = box(X, X, ul, FILL, 0.9)
        strip = box(2 * T, X, ul + RIGHT * X, LINE, 1)
        r1 = box(T, X, ul + RIGHT * X, LINE, 1)
        r2 = box(T, X, ul + RIGHT * (X + T), LINE, 1)
        gap = RIGHT * 0.3

        top_x = MathTex("x", font_size=40).next_to(sq, UP, 0.15)
        left_x = MathTex("x", font_size=40).next_to(sq, LEFT, 0.15)
        top_6 = MathTex("6", font_size=40).next_to(strip, UP, 0.15)
        in_sq = MathTex("x^2", font_size=48).move_to(sq)
        in_strip = MathTex("6x", font_size=44).move_to(strip)
        top_3a = MathTex("3", font_size=40).next_to(r1, UP, 0.15)
        top_3b = MathTex("3", font_size=40).next_to(r2, UP, 0.15).shift(gap)
        in_r1 = MathTex("3x", font_size=40).move_to(r1)
        in_r2 = MathTex("3x", font_size=40).move_to(r2).shift(gap)

        with self.voiceover(
            "Fullstendig kvadrat handler om uttrykk som x i andre pluss seks x. "
            f"{mark('sq')}Tenk på x i andre som arealet av et kvadrat med side x. "
            f"{mark('strip')}Seks x er arealet av et rektangel som er x høyt og seks bredt. "
            f"{mark('split')}Del rektangelet i to like deler. Hver del er tre bred, og har arealet tre x. "
            f"{mark('move')}Så flytter vi den ene delen ned under kvadratet."
        ):
            self.wait_until_bookmark("sq")
            self.play(DrawBorderThenFill(sq), FadeIn(top_x), FadeIn(left_x), Write(in_sq))
            self.wait_until_bookmark("strip")
            self.play(DrawBorderThenFill(strip), FadeIn(top_6), Write(in_strip))
            self.wait_until_bookmark("split")
            self.remove(strip)
            self.add(r1, r2, in_strip)
            self.play(
                r2.animate.shift(gap),
                ReplacementTransform(in_strip, VGroup(in_r1, in_r2)),
                ReplacementTransform(top_6, VGroup(top_3a, top_3b)),
            )
            self.wait_until_bookmark("move")
            target = box(X, T, ul + DOWN * X, LINE, 1)
            pivot = quarter_turn_pivot(r2.get_center(), target.get_center())
            self.play(FadeOut(in_r2), FadeOut(top_3b), run_time=0.4)
            r2.set_z_index(1)
            self.play(Rotate(r2, -PI / 2, about_point=pivot), run_time=1.4)
            r2.set_z_index(0)  # back under its label
            left_3 = MathTex("3", font_size=40).next_to(r2, LEFT, 0.15)
            in_r2.move_to(r2)
            self.play(FadeIn(in_r2), FadeIn(left_3), run_time=0.5)

        corner_ul = ul + RIGHT * X + DOWN * X
        hole = DashedVMobject(box(T, T, corner_ul, BG, 0), num_dashes=20).set_stroke(ACCENT, 4)
        corner = box(T, T, corner_ul, ACCENT, 0.85)
        in_corner = MathTex("9", font_size=44).move_to(corner)
        whole = Square(X + T, stroke_color=ACCENT, stroke_width=6).move_to(ul + np.array([(X + T) / 2, -(X + T) / 2, 0]))
        brace = Brace(whole, DOWN, color=MUTED)
        brace_label = MathTex("x + 3", font_size=40).next_to(brace, DOWN, 0.1)
        eq1 = MathTex("x^2 + 6x", "+", "9", "=", "(x + 3)^2", font_size=52).move_to(RIGHT * 3.5 + UP * 1.2)
        eq1[2].set_color(ACCENT)
        with self.voiceover(
            "Nå er figuren nesten et stort kvadrat med side x pluss tre. "
            f"{mark('corner')}Bare hjørnet mangler: et lite kvadrat med side tre, og areal tre ganger tre, altså ni. "
            f"{mark('fill')}Fyller vi hjørnet, har vi et fullstendig kvadrat. "
            f"{mark('eq1')}Arealet er x i andre pluss seks x pluss ni, og det er det samme som x pluss tre i andre."
        ):
            self.play(GrowFromCenter(brace), FadeIn(brace_label))
            self.wait_until_bookmark("corner")
            self.play(Create(hole))
            self.wait_until_bookmark("fill")
            self.play(FadeIn(corner), Write(in_corner), FadeOut(hole))
            self.play(Create(whole))
            self.wait_until_bookmark("eq1")
            self.play(Write(eq1), run_time=1.6)

        eq2 = MathTex("x^2 + 6x", "=", "(x + 3)^2", "-", "9", font_size=52).next_to(eq1, DOWN, 0.7)
        eq2[3:].set_color(ACCENT)
        eq2_box = SurroundingRectangle(eq2, color=ACCENT, buff=0.2, corner_radius=0.08)
        half = MathTex(r"3 = \frac{6}{2}", font_size=44, color=MUTED).next_to(eq2_box, DOWN, 0.6)
        with self.voiceover(
            f"{mark('eq2')}Men nitallet fantes ikke i uttrykket vi startet med. Vi la det til selv, så vi må "
            "trekke det fra igjen: x i andre pluss seks x er lik x pluss tre i andre, minus ni. "
            f"{mark('half')}Og legg merke til tretallet: det er halvparten av seks."
        ):
            self.wait_until_bookmark("eq2")
            self.play(Write(eq2), run_time=1.6)
            self.play(Create(eq2_box))
            self.wait_until_bookmark("half")
            self.play(Indicate(top_3a, color=ACCENT), FadeIn(half, shift=UP * 0.15))
        self.clear()

        self.heading(1)
        rule = MathTex(*RULE, font_size=72).shift(UP * 1.0)
        rule_box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        half_label = Text("halvparten av b", font_size=30, color=ACCENT).next_to(rule[3], DOWN, 0.45)
        examples = VGroup(
            *(
                VGroup(MathTex(lhs, font_size=42, color=MUTED), MathTex(tex, font_size=54)).arrange(RIGHT, buff=0.6)
                for lhs, tex in (
                    (r"b = 6:", r"x^2 + 6x = (x + 3)^2 - 9"),
                    (r"b = -4:", r"x^2 - 4x = (x - 2)^2 - 4"),
                )
            )
        ).arrange(DOWN, buff=0.55)
        for row in examples[1:]:
            row[1].align_to(examples[0][1], LEFT)
            row[0].next_to(row[1], LEFT, 0.6)
        examples.next_to(rule_box, DOWN, 1.0)
        with self.voiceover(
            f"Slik er det alltid. {mark('rule')}x i andre pluss b x er lik x pluss b delt på to, i andre, minus "
            f"b delt på to i andre. {mark('half')}Du halverer tallet foran x, {mark('sub')}og trekker fra "
            "kvadratet av halvparten."
        ):
            self.wait_until_bookmark("rule")
            self.play(FadeIn(rule_box), Write(rule), run_time=2.5)
            self.wait_until_bookmark("half")
            self.play(rule[3].animate.set_color(ACCENT), rule[7].animate.set_color(ACCENT), FadeIn(half_label))
            self.wait_until_bookmark("sub")
            self.play(Circumscribe(rule[5:], color=ACCENT), run_time=1.2)

        with self.voiceover(
            f"{mark('ex1')}Med seks x fikk vi x pluss tre i andre, minus ni. {mark('ex2')}Er tallet negativt, "
            "som minus fire x, er halvparten minus to. Da får du x minus to i andre, minus fire. "
            "Det du trekker fra, er alltid positivt, for et tall i andre blir aldri negativt."
        ):
            self.wait_until_bookmark("ex1")
            self.play(FadeOut(half_label), FadeIn(examples[0], shift=UP * 0.15))
            self.wait_until_bookmark("ex2")
            self.play(FadeIn(examples[1], shift=UP * 0.15))
        self.clear()

    # --- 2 · eksempel: bunnpunkt ------------------------------------------------------------------

    def example(self):
        self.section(2)
        s0 = MathTex("f(x) =", "x^2 + 6x", "+ 5", font_size=46)
        s1 = MathTex("=", "(x + 3)^2 - 9", "+ 5", font_size=46)
        s2 = MathTex("=", "(x + 3)^2 - 4", font_size=46)
        lines = self.stack(s0, s1, s2)
        lines.move_to(LEFT * 3.6 + UP * 1.3)
        first = SurroundingRectangle(s0[1], color=ACCENT, buff=0.1, corner_radius=0.06)
        with self.voiceover(
            "Ta funksjonen f av x er lik x i andre pluss seks x pluss fem. "
            f"{mark('first')}De to første leddene er akkurat det vi hadde i figuren. "
            f"{mark('l1')}De blir x pluss tre i andre, minus ni, og femtallet henger bare med. "
            f"{mark('l2')}Minus ni pluss fem er minus fire. Så f av x er lik x pluss tre i andre, minus fire."
        ):
            self.play(Write(s0))
            self.wait_until_bookmark("first")
            self.play(Create(first))
            self.wait_until_bookmark("l1")
            self.play(Write(s1), run_time=1.4)
            self.wait_until_bookmark("l2")
            self.play(FadeOut(first), Write(s2), run_time=1.4)
            self.play(Create(SurroundingRectangle(s2[1], color=ACCENT, buff=0.1, corner_radius=0.06)))

        n1 = MathTex(r"(x + 3)^2 \geq 0", font_size=42, color=MUTED)
        n2 = MathTex(r"f(-3) = 0 - 4 = -4", font_size=42)
        n3 = MathTex(r"(x + 3)^2 - 4", r"\ \Rightarrow\ ", r"(-3,\ -4)", font_size=42)
        n3[2].set_color(ACCENT)
        notes = VGroup(n1, n2, n3).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(lines, DOWN, 0.7).align_to(lines, LEFT)
        axes = example_axes(5.6, 5.0).move_to(RIGHT * 3.6 + DOWN * 0.5)
        graph = example_graph(axes)
        vertex = axes.c2p(-3, -4)
        guides = VGroup(
            DashedLine(axes.c2p(-3, -1), vertex, color=AXIS),  # stops under the axis number −3
            DashedLine(axes.c2p(0, -4), vertex, color=AXIS),
        )
        dot = Dot(vertex, radius=0.11, color=ACCENT)
        dot_label = MathTex(r"(-3,\ -4)", font_size=32, color=ACCENT).next_to(dot, DOWN, 0.2)
        with self.voiceover(
            f"Hvorfor er denne formen så nyttig? {mark('sq')}Et tall i andre er aldri negativt. Det minste x pluss "
            "tre i andre kan bli, er null, og det skjer når x er minus tre. "
            f"{mark('min')}Da er f av x lik null minus fire, altså minus fire. Mindre kan det aldri bli. "
            f"{mark('graph')}Bunnpunktet er derfor minus tre, minus fire, og det ser du på grafen også. "
            f"{mark('read')}Du kan lese det rett av: x-verdien er tallet i parentesen med motsatt fortegn, "
            "og y-verdien er tallet bak."
        ):
            self.wait_until_bookmark("sq")
            self.play(FadeIn(n1, shift=UP * 0.15))
            self.wait_until_bookmark("min")
            self.play(Write(n2))
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(graph), run_time=1.5)
            self.play(Create(guides), GrowFromCenter(dot), FadeIn(dot_label))
            self.wait_until_bookmark("read")
            self.play(Write(n3))
            self.play(Circumscribe(n3[2], color=ACCENT), run_time=1)
        self.clear()

    # --- 3 · løs en likning -----------------------------------------------------------------------

    def solve(self):
        self.section(3)
        t0 = MathTex(r"x^2 + 6x + 5 = 0", font_size=46)
        t1 = MathTex(r"(x + 3)^2 - 4 = 0", font_size=46)
        t2 = MathTex(r"(x + 3)^2 = 4", font_size=46)
        t3 = MathTex(r"x + 3 = 2", r"\quad \text{eller} \quad", r"x + 3 = -2", font_size=46)
        t4 = MathTex(r"x = -1", r"\quad \text{eller} \quad", r"x = -5", font_size=46)
        lines = VGroup(t0, t1, t2, t3, t4).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        lines.move_to(LEFT * 3.6 + UP * 0.2)
        axes = example_axes(5.2, 4.4, 20).move_to(RIGHT * 3.6 + UP * 0.1)
        graph = example_graph(axes)
        dots = VGroup(*(Dot(axes.c2p(x, 0), radius=0.1, color=ACCENT) for x in (-5, -1)))
        # above the axis, inside the interval: the graph is below the axis there
        root_labels = VGroup(
            MathTex("-5", font_size=28, color=ACCENT).next_to(dots[0], UR, 0.08),
            MathTex("-1", font_size=28, color=ACCENT).next_to(dots[1], UL, 0.08),
        )
        with self.voiceover(
            "Fullstendig kvadrat løser også likninger. Når er f av x lik null? "
            f"{mark('l1')}Bruk den nye formen: x pluss tre i andre, minus fire, er lik null. "
            f"{mark('l2')}Legg fire til på begge sider. Da er x pluss tre i andre lik fire."
        ):
            self.play(Write(t0))
            self.wait_until_bookmark("l1")
            self.play(Write(t1), run_time=1.4)
            self.wait_until_bookmark("l2")
            self.play(Write(t2), run_time=1.2)

        with self.voiceover(
            f"{mark('l3')}Hvilke tall blir fire når du kvadrerer dem? To, men også minus to. Så x pluss tre er to, "
            f"eller x pluss tre er minus to. {mark('l4')}Det gir x lik minus én, eller x lik minus fem. "
            f"{mark('graph')}Akkurat der grafen krysser x-aksen."
        ):
            self.wait_until_bookmark("l3")
            self.play(Write(t3), run_time=1.6)
            self.wait_until_bookmark("l4")
            self.play(Write(t4), run_time=1.4)
            self.play(Create(SurroundingRectangle(t4, color=ACCENT, buff=0.15, corner_radius=0.06)))
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(graph), run_time=1.5)
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4), FadeIn(root_labels))

        fac = MathTex(r"x^2 + 6x + 5 = (x + 3)^2 - 2^2 = (x + 1)(x + 5)", font_size=42).to_edge(DOWN, buff=0.55)
        note = Text("konjugatsetningen", font_size=24, color=MUTED).next_to(fac, UP, 0.15)
        with self.voiceover(
            f"{mark('fac')}Og en bonus: fire er to i andre. Da gir konjugatsetningen deg faktoriseringen, "
            "x pluss én, ganger x pluss fem."
        ):
            self.wait_until_bookmark("fac")
            self.play(FadeIn(note), Write(fac), run_time=2)
        self.clear()

    # --- 4 · vanlige feil -------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong1 = MathTex(r"x^2 + 6x + 5 = (x + 3)^2 + 5", font_size=52, color=RED)
        check = MathTex(r"x = 0:", r"\quad 0^2 + 6 \cdot 0 + 5 = 5", r"\quad \text{men} \quad", r"(0 + 3)^2 + 5 = 14",
                        font_size=42, color=MUTED)
        check[3].set_color(RED)
        right1 = MathTex(r"x^2 + 6x + 5 = (x + 3)^2", r"- 9", r"+ 5", font_size=52, color=GREEN)
        rows = VGroup(wrong1, check, right1).arrange(DOWN, buff=0.75).shift(DOWN * 0.2)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            "Den vanligste feilen er å legge til ni for å få kvadratet, men glemme å trekke det fra igjen. "
            f"{mark('wrong')}Da står det x pluss tre i andre, pluss fem. "
            f"{mark('check')}Sjekk med x lik null. Venstre side blir fem, men høyre side blir tre i andre pluss fem, "
            f"altså fjorten. Uttrykket har endret seg. {mark('right')}Nitallet som fylte hjørnet, må trekkes fra "
            "igjen: x pluss tre i andre, minus ni, pluss fem."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong1))
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=2)
            self.play(Create(Cross(wrong1, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right1))
            self.play(Create(SurroundingRectangle(right1, color=GREEN, buff=0.15)), Indicate(right1[1], color=GREEN))
        self.clear()

        self.heading(4)
        wrong2 = MathTex(r"2x^2 + 12x + 10 = (x + 6)^2 - 36 + 10", font_size=48, color=RED)
        why = MathTex(r"(x + 6)^2 = ", r"x^2", r" + 12x + 36", font_size=42, color=MUTED)
        why[1].set_color(RED)
        right2a = MathTex(r"2x^2 + 12x + 10", r"= 2(x^2 + 6x + 5)", font_size=48, color=GREEN)
        right2b = MathTex(r"= 2\big((x + 3)^2 - 4\big) = 2(x + 3)^2 - 8", font_size=48, color=GREEN)
        right2b.next_to(right2a, DOWN, 0.3)
        right2b.shift(RIGHT * (right2a[1][0].get_x() - right2b[0][0].get_x()))
        right2 = VGroup(right2a, right2b)
        rows = VGroup(wrong2, why, right2).arrange(DOWN, buff=0.7).shift(DOWN * 0.3)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            "Den andre feilen skjer når det står et tall foran x i andre. "
            f"{mark('wrong')}Mange halverer tolv og skriver x pluss seks i andre. "
            f"{mark('why')}Men x pluss seks i andre gir bare x i andre, ikke to x i andre. "
            f"{mark('right')}Faktoriser ut totallet først. Inni parentesen står da eksemplet vårt, "
            f"x i andre pluss seks x pluss fem. {mark('r2')}Det er x pluss tre i andre, minus fire. "
            "Ganger du med to, får du to ganger x pluss tre i andre, minus åtte."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.wait_until_bookmark("why")
            self.play(Write(why))
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2a), run_time=1.4)
            self.wait_until_bookmark("r2")
            self.play(Write(right2b), run_time=1.8)
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave ----------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 1 · Oppgave 2", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Løs ulikheten", font_size=32),
            MathTex(r"x^2 - 4x - 12 < 0", font_size=52),
        ).arrange(DOWN, buff=0.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.5, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2025, del én, uten hjelpemidler. "
            f"{mark('task')}Løs ulikheten x i andre minus fire x minus tolv er mindre enn null. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2)
        self.wait(1)
        self.clear()

        self.heading(5)
        rows = [
            (MathTex(r"x^2 - 4x - 12", r"= (x - 2)^2 - 4 - 12", r"= (x - 2)^2 - 16", font_size=50),
             "Først fullstendig kvadrat. Her er b minus fire. Halvparten er minus to, så parentesen blir x minus to, "
             "i andre. Minus to i andre er fire, og det trekker vi fra. Minus fire minus tolv er minus seksten."),
            (MathTex(r"(x - 2)^2 - 16 < 0", r"\quad \Leftrightarrow \quad", r"(x - 2)^2 < 16", font_size=50),
             "Ulikheten blir x minus to i andre, minus seksten, mindre enn null. Legg seksten til på begge sider: "
             "x minus to i andre er mindre enn seksten."),
            (MathTex(r"-4 < x - 2 < 4", font_size=50),
             "Når er et tall i andre mindre enn seksten? Når tallet ligger mellom minus fire og fire. Husk den "
             "negative siden også: minus fem i andre er tjuefem, og det er for mye."),
            (MathTex(r"-2 < x < 6", r"\qquad x \in \langle -2,\ 6 \rangle", font_size=50),
             "Legg til to i alle tre ledd. Da ligger x mellom minus to og seks."),
        ]
        stack = VGroup(*(r[0] for r in rows)).arrange(DOWN, buff=0.8).next_to(UP * 2.3, DOWN, 0)
        fit(stack, config.frame_width - 1.2)
        for eq, speech in rows:
            with self.voiceover(speech):
                self.play(Write(eq), run_time=1.6)
        answer = rows[-1][0]
        with self.voiceover(
            f"{mark('ans')}Svaret er det åpne intervallet fra minus to til seks. Endepunktene er ikke med, "
            "for der er uttrykket lik null, ikke mindre enn null."
        ):
            self.wait_until_bookmark("ans")
            self.play(Create(SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)))
        self.clear()

        axes = Axes(
            x_range=[-3, 7, 1], y_range=[-20, 8, 4], x_length=7.4, y_length=5.2,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 22},
            # −2 and 6 are labelled above the axis (the graph crosses there); y numbers would sit on the graph
            x_axis_config={"numbers_to_exclude": [-2, 0, 6]},
            y_axis_config={"include_numbers": False},
        ).shift(DOWN * 0.6)
        graph = axes.plot(lambda x: x**2 - 4 * x - 12, x_range=[-2.85, 6.85], color=FG, stroke_width=4)
        under = axes.get_area(graph, x_range=[-2, 6], color=FILL, opacity=0.7).set_z_index(-1)  # under the axis numbers
        interval = Line(axes.c2p(-2, 0), axes.c2p(6, 0), color=ACCENT, stroke_width=8)
        ends = VGroup(
            *(Circle(radius=0.1, color=ACCENT, stroke_width=4).set_fill(BG, 1).move_to(axes.c2p(x, 0)) for x in (-2, 6))
        )
        end_labels = VGroup(
            MathTex("-2", font_size=30, color=ACCENT).next_to(ends[0], UR, 0.08),
            MathTex("6", font_size=30, color=ACCENT).next_to(ends[1], UL, 0.08),
        )
        vertex = Dot(axes.c2p(2, -16), radius=0.1, color=ACCENT)
        vertex_label = MathTex(r"(2,\ -16)", font_size=30, color=ACCENT).next_to(vertex, DOWN, 0.15)
        top = MathTex(r"y = x^2 - 4x - 12 = (x - 2)^2 - 16", font_size=44).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Grafen viser det samme. "
            f"{mark('vertex')}Bunnpunktet er to, minus seksten, rett fra x minus to i andre, minus seksten. "
            f"{mark('under')}Og grafen ligger under x-aksen akkurat mellom minus to og seks."
        ):
            self.play(Write(top), Create(axes), Create(graph), run_time=2)
            self.wait_until_bookmark("vertex")
            self.play(GrowFromCenter(vertex), FadeIn(vertex_label))
            self.wait_until_bookmark("under")
            self.play(FadeIn(under), Create(interval), FadeIn(ends), FadeIn(end_labels))
        self.clear()

    # --- 6 · oppsummering -------------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(*RULE, font_size=64).shift(UP * 1.4)
        box_ = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Halver tallet foran x", font_size=28),
            Text("2. Skriv parentesen i andre", font_size=28),
            Text("3. Trekk fra halvparten i andre igjen", font_size=28),
            Text("4. Tall foran x²? Faktoriser det ut først", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box_, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: halver tallet foran x, skriv parentesen i andre, og trekk fra kvadratet av "
            "halvparten igjen. Står det et tall foran x i andre, faktoriserer du det ut først. Da kan du lese av "
            f"bunnpunktet, løse likninger og ulikheter, og faktorisere. {mark('more')}Vil du øve mer, finner du "
            "oppgaver med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box_), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
