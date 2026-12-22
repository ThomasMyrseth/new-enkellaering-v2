"""Toppunktform · Matematikk 1T · Funksjoner · Andregradsfunksjoner.

Content: server/knowledge_base/1t/funksjoner/andregradsfunksjoner.md, rule «Toppunktform».
Exam task: Eksamen 1T vår 2023 (MAT1021, LK20), del 2, oppgave 2c, Utdanningsdirektoratet, PDF page 17.
The KB's exam tasks for this topic use the nullpunktform (1T V24 del 1 oppgave 5) or are taken by
other videos, so the video uses this one: its maximum area is the vertex of A(x) = x(80 − 2x).
The solutions are our own. Every number was checked with sympy: 2(x − 2)² − 2 = 2x² − 8x + 6
= 2(x² − 4x) + 6 = 2((x − 2)² − 4) + 6 = 2(x − 2)² − 8 + 6, and 2(x² − 4x + 4) − 2 = 2x² − 8x + 6;
p = −(−8)/(2·2) = 2, q = f(2) = 8 − 16 + 6 = −2; x² → (x − 2)² → (x − 2)² − 2 → 2(x − 2)² − 2 keeps
the vertex at (2, −2) from the second step; −(x − 1)² + 4 has toppunkt (1, 4) and (x + 3)² + 1 has
bunnpunkt (−3, 1), x + 3 = x − (−3); f(−2) = 2·16 − 2 = 30; f(0) = 2·4 − 2 = 6;
A(x) = x(80 − 2x) = −2x² + 80x = −2(x − 20)² + 800, p = −80/(2·(−2)) = 20, A(20) = 20·40 = 800,
zeros 0 and 40, lengde 80 − 40 = 40 = 2·20.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/andregradsfunksjoner/toppunktform.py Toppunktform
With voice:            uv run manim -ql scenes/1t/andregradsfunksjoner/toppunktform.py Toppunktform
Final:                 uv run manim -qh scenes/1t/andregradsfunksjoner/toppunktform.py Toppunktform
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = ["f(x) = ", "a", "(x - ", "p", ")^2 + ", "q"]
A_, P_, Q_ = 1, 3, 5  # indices of a, p and q in MathTex(*RULE)
TOPIC_URL = "enkellaering.no/pensum/1t/funksjoner/andregradsfunksjoner"
AGENDA = [
    "Hva er toppunktform?",
    "Les av topp- og bunnpunkt",
    "Fra standardform til toppunktform",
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


def grid(x_range, y_range, x_length, y_length, y_numbers, font_size=22, x_numbers=None) -> Axes:
    return Axes(
        x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": font_size},
        x_axis_config={"numbers_to_include": x_numbers} if x_numbers else {},
        y_axis_config={"numbers_to_include": y_numbers},
    )


def example_axes(x_length=6.0, y_length=5.4, font_size=22) -> Axes:
    """Axes for f(x) = 2(x − 2)² − 2: bunnpunkt (2, −2), f(0) = 6."""
    return grid([-1, 5, 1], [-3, 7, 1], x_length, y_length, [-2, 2, 4, 6], font_size)


def parabola(axes: Axes, a: float, p: float, q: float, color=FG, width=5) -> Mobject:
    """y = a(x − p)² + q, cut where it leaves the axes."""
    (x0, x1), (y0, y1) = axes.x_range[:2], axes.y_range[:2]
    half = (((y1 if a > 0 else y0) - q) / a) ** 0.5
    return axes.plot(lambda x: a * (x - p) ** 2 + q, x_range=[max(x0, p - half), min(x1, p + half)],
                     color=color, stroke_width=width)


def camp(bottom: Mobject, side: Mobject, top: Mobject | None = None, w=3.6, h=2.2) -> VGroup:
    """The exam's sketch seen from above: the river on the left, the rope (accent) on the other three sides."""
    river = Rectangle(width=0.6, height=h + 0.6, stroke_width=0, fill_color=LINE, fill_opacity=1)
    river_label = Text("elv", font_size=22, color=MUTED).rotate(PI / 2).move_to(river)
    field = Rectangle(width=w, height=h, stroke_width=0, fill_color=FILL, fill_opacity=0.35).next_to(river, RIGHT, 0)
    corners = [field.get_corner(c) for c in (UL, UR, DR, DL)]
    rope = VMobject(stroke_color=ACCENT, stroke_width=6).set_points_as_corners(corners)
    posts = VGroup(*(Dot(c, radius=0.08, color=FG) for c in corners))
    parts = VGroup(river, river_label, field, rope, posts, bottom.next_to(field, DOWN, 0.2), side.next_to(field, RIGHT, 0.2))
    if top is not None:
        parts.add(top.next_to(field, UP, 0.2))
    return parts


class Toppunktform(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.read_off()
        self.from_standard()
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
        graph = parabola(axes, 2, 2, -2)
        label = MathTex("y", "=", "2x^2 - 8x + 6", font_size=40).next_to(axes, UP, 0.15)

        title = fit(Text("Toppunktform", font_size=80, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Andregradsfunksjoner", font_size=26, color=MUTED)
        formula = MathTex(*RULE, font_size=54)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label, right, brand)

        dot = Dot(axes.c2p(2, -2), radius=0.12, color=ACCENT)
        dot_label = MathTex(r"(2,\ -2)", font_size=34, color=ACCENT).next_to(dot, DR, 0.1)  # under the branch
        rewritten = MathTex("y", "=", "2(x - 2)^2 - 2", font_size=40).move_to(label)
        with self.voiceover(
            f"Hvor ligger bunnpunktet på denne grafen? {mark('pt')}Her, i punktet to, minus to. "
            f"{mark('eq')}Fra uttrykket to x i andre minus åtte x pluss seks er det ikke lett å se. Men skriver du "
            "det som to ganger x minus to i andre, minus to, står tallene der allerede. "
            f"{mark('f')}Den formen kalles toppunktform."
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
            f"I denne videoen ser vi først {mark('r1')}hva toppunktform er, og hvordan tallene flytter grafen. "
            f"{mark('r2')}Så leser vi av topp- og bunnpunkter, {mark('r3')}og gjør om fra standardform til "
            f"toppunktform. {mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, "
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

    # --- 1 · hva er det: x² moved and stretched ------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        axes = grid([-3, 5, 1], [-3, 7, 1], 6.4, 5.6, [-2, 2, 4, 6]).shift(LEFT * 3.3 + DOWN * 0.45)
        a, p, q = ValueTracker(1), ValueTracker(0), ValueTracker(0)
        graph = always_redraw(lambda: parabola(axes, a.get_value(), p.get_value(), q.get_value()))
        dot = always_redraw(lambda: Dot(axes.c2p(p.get_value(), q.get_value()), radius=0.12, color=ACCENT))

        forms = [
            MathTex("y", "=", "x^2", font_size=60),
            MathTex("y", "=", "(x - 2)^2", font_size=60),
            MathTex("y", "=", "(x - 2)^2", "- 2", font_size=60),
            MathTex("y", "=", "2", "(x - 2)^2", "- 2", font_size=60),
        ]
        for f in forms:
            f.move_to(RIGHT * 3.6 + UP * 2.0)
        vertex_text = Text("bunnpunkt:", font_size=28, color=MUTED)
        vertices = [MathTex(t, font_size=40, color=ACCENT) for t in (r"(0,\ 0)", r"(2,\ 0)", r"(2,\ -2)")]
        vertex_row = VGroup(vertex_text, vertices[0]).arrange(RIGHT, buff=0.25).next_to(forms[0], DOWN, 0.5)
        for v in vertices[1:]:
            v.move_to(vertices[0], LEFT)
        notes = VGroup(
            VGroup(Text("2 steg til høyre", font_size=30),
                   MathTex(r"x - 2 = 0 \ \text{for}\ x = 2", font_size=34, color=MUTED)).arrange(DOWN, buff=0.15),
            Text("2 steg ned", font_size=30),
            Text("dobbelt så bratt", font_size=30),
        ).arrange(DOWN, buff=0.4).next_to(vertex_row, DOWN, 0.7)

        with self.voiceover(
            "Start med den enkleste parabelen: y er lik x i andre. Bunnpunktet ligger i origo. "
            f"{mark('p')}Bytt ut x med x minus to. Da flytter hele grafen seg to steg til høyre. "
            f"{mark('why')}Til høyre, selv om det står minus? Ja, for parentesen blir null når x er to, "
            "og der ligger bunnpunktet nå."
        ):
            first = parabola(axes, 1, 0, 0)
            self.play(Create(axes), Write(forms[0]), run_time=1.2)
            self.play(Create(first), FadeIn(vertex_row))
            self.remove(first)
            self.add(graph)  # the same picture, now following a, p and q
            self.play(GrowFromCenter(dot))
            self.wait_until_bookmark("p")
            self.play(TransformMatchingTex(forms[0], forms[1]))
            self.play(p.animate.set_value(2), Transform(vertices[0], vertices[1]), FadeIn(notes[0][0]), run_time=2)
            self.wait_until_bookmark("why")
            self.play(Write(notes[0][1]))

        with self.voiceover(
            f"{mark('q')}Trekk fra to bak parentesen. Da flytter grafen seg to steg ned. Et pluss hadde flyttet "
            f"den opp. {mark('a')}Til slutt ganger vi med to foran parentesen. Grafen blir dobbelt så bratt, og "
            f"parabelen blir smalere. {mark('stay')}Men bunnpunktet står stille, i to, minus to."
        ):
            self.wait_until_bookmark("q")
            self.play(TransformMatchingTex(forms[1], forms[2]))
            self.play(q.animate.set_value(-2), Transform(vertices[0], vertices[2]), FadeIn(notes[1]), run_time=2)
            self.wait_until_bookmark("a")
            self.play(TransformMatchingTex(forms[2], forms[3]))
            self.play(a.animate.set_value(2), FadeIn(notes[2]), run_time=2)
            self.wait_until_bookmark("stay")
            self.play(Flash(dot.get_center(), color=ACCENT, line_length=0.3), Circumscribe(vertex_row, color=ACCENT))
        graph.clear_updaters()
        dot.clear_updaters()
        self.clear()

        self.heading(1)
        rule = MathTex(*RULE, font_size=84).shift(UP * 1.5)
        for i in (A_, P_, Q_):
            rule[i].set_color(ACCENT)
        labels = VGroup(
            Text("strekker / snur", font_size=26, color=ACCENT).next_to(rule[A_], UP, 0.35),
            Text("sidelengs", font_size=26, color=ACCENT).next_to(rule[P_], DOWN, 0.35),
            Text("opp / ned", font_size=26, color=ACCENT).next_to(rule[Q_], UP, 0.35),
        )
        point = MathTex(r"\text{topp- eller bunnpunkt:}\ \ (p,\ q)", font_size=50)
        point_box = SurroundingRectangle(point, color=ACCENT, buff=0.25, corner_radius=0.08,
                                         fill_color=FILL, fill_opacity=0.25)
        VGroup(point_box, point).next_to(rule, DOWN, 1.0)
        with self.voiceover(
            "Generelt skriver vi toppunktformen slik: f av x er lik a ganger x minus p i andre, pluss q. "
            f"{mark('p')}p flytter grafen sidelengs, {mark('q')}q flytter den opp eller ned, "
            f"{mark('a')}og a gjør den smalere eller bredere. Er a negativ, snur parabelen. "
            f"{mark('pt')}Topp- eller bunnpunktet er alltid p, q."
        ):
            self.play(Write(rule), run_time=2.2)
            for key, i in (("p", 1), ("q", 2), ("a", 0)):
                self.wait_until_bookmark(key)
                self.play(FadeIn(labels[i], shift=UP * 0.1), run_time=0.5)
            self.wait_until_bookmark("pt")
            self.play(FadeIn(point_box), Write(point))

        why = VGroup(
            MathTex(r"(x - p)^2 \geq 0", font_size=44, color=MUTED),
            MathTex(r"f(p) = a \cdot 0 + q = q", font_size=44),
        ).arrange(RIGHT, buff=1.2)
        signs = VGroup(
            VGroup(MathTex(r"a > 0", font_size=40), Text("bunnpunkt", font_size=28)).arrange(RIGHT, buff=0.25),
            VGroup(MathTex(r"a < 0", font_size=40), Text("toppunkt", font_size=28)).arrange(RIGHT, buff=0.25),
        ).arrange(RIGHT, buff=1.5)
        VGroup(why, signs).arrange(DOWN, buff=0.5).next_to(point_box, DOWN, 0.6)
        with self.voiceover(
            f"{mark('sq')}Hvorfor? x minus p i andre er et tall i andre, og det blir aldri negativt. Det minste det "
            f"kan bli, er null, og det skjer når x er lik p. {mark('min')}Da står bare q igjen. "
            f"{mark('pos')}Er a positiv, er q den minste verdien funksjonen kan ha, og p, q er et bunnpunkt. "
            f"{mark('neg')}Er a negativ, er q den største, og p, q er et toppunkt."
        ):
            self.wait_until_bookmark("sq")
            self.play(FadeIn(why[0], shift=UP * 0.15))
            self.wait_until_bookmark("min")
            self.play(Write(why[1]))
            self.wait_until_bookmark("pos")
            self.play(FadeIn(signs[0], shift=UP * 0.15))
            self.wait_until_bookmark("neg")
            self.play(FadeIn(signs[1], shift=UP * 0.15))
        self.clear()

    # --- 2 · les av --------------------------------------------------------------------------------

    def read_off(self):
        self.section(2)
        axes = grid([-5, 4, 1], [-3, 6, 1], 6.0, 5.4, [-2, 2, 4, 6], 20).move_to(RIGHT * 3.6 + DOWN * 0.4)
        cases = [  # (a, p, q, label direction of the vertex)
            (2, 2, -2, DOWN),
            (-1, 1, 4, UP),
            (1, -3, 1, DOWN),
        ]
        graphs = [parabola(axes, a, p, q, width=4) for a, p, q, _ in cases]
        dots = [Dot(axes.c2p(p, q), radius=0.11, color=ACCENT) for _, p, q, _ in cases]
        tags = [
            MathTex(t, font_size=30, color=ACCENT).next_to(d, side, 0.15)
            for t, d, (*_, side) in zip((r"(2,\ -2)", r"(1,\ 4)", r"(-3,\ 1)"), dots, cases)
        ]
        tags[2].move_to(axes.c2p(-3, 2.6))  # inside the cup: below the dot it would sit on the x-axis

        def row(tex, sign, kind, point, *extra):
            result = VGroup(MathTex(sign, font_size=34, color=MUTED), Text(kind, font_size=26, color=MUTED),
                            MathTex(point, font_size=38, color=ACCENT)).arrange(RIGHT, buff=0.25)
            return VGroup(MathTex(tex, font_size=44), *extra, result).arrange(DOWN, aligned_edge=LEFT, buff=0.2)

        hint = MathTex(r"x + 3 = x - (-3)", font_size=36, color=MUTED)
        rows = VGroup(
            row(r"f(x) = 2(x - 2)^2 - 2", r"a > 0", "bunnpunkt", r"(2,\ -2)"),
            row(r"g(x) = -(x - 1)^2 + 4", r"a < 0", "toppunkt", r"(1,\ 4)"),
            row(r"h(x) = (x + 3)^2 + 1", r"p = -3", "bunnpunkt", r"(-3,\ 1)", hint),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.65).move_to(LEFT * 3.6 + DOWN * 0.35)

        def fade_old(i):
            return [graphs[i].animate.set_stroke(LINE), dots[i].animate.set_color(MUTED), tags[i].animate.set_color(MUTED)]

        with self.voiceover(
            f"La oss øve på å lese av. {mark('f')}f av x er lik to ganger x minus to i andre, minus to. "
            f"{mark('fa')}a er to, altså positiv, så grafen har et bunnpunkt. {mark('fp')}p er to og q er minus to. "
            "Bunnpunktet er to, minus to."
        ):
            self.play(Create(axes), run_time=1)
            self.wait_until_bookmark("f")
            self.play(Write(rows[0][0]))
            self.wait_until_bookmark("fa")
            self.play(FadeIn(rows[0][1][:2]), Create(graphs[0]), run_time=1.2)
            self.wait_until_bookmark("fp")
            self.play(FadeIn(rows[0][1][2]), GrowFromCenter(dots[0]), FadeIn(tags[0]))

        with self.voiceover(
            f"{mark('g')}Neste: g av x er lik minus x minus én i andre, pluss fire. {mark('ga')}Minustegnet foran "
            "betyr at a er minus én. Parabelen vender den hule siden ned, og har et toppunkt. "
            f"{mark('gp')}Det er én, fire."
        ):
            self.wait_until_bookmark("g")
            self.play(Write(rows[1][0]), *fade_old(0))
            self.wait_until_bookmark("ga")
            self.play(FadeIn(rows[1][1][:2]), Create(graphs[1]), run_time=1.2)
            self.wait_until_bookmark("gp")
            self.play(FadeIn(rows[1][1][2]), GrowFromCenter(dots[1]), FadeIn(tags[1]))

        with self.voiceover(
            f"{mark('h')}Og h av x er lik x pluss tre i andre, pluss én. Her står det pluss i parentesen. "
            f"{mark('hw')}Skriv x pluss tre som x minus minus tre. Da ser du at p er minus tre. "
            f"{mark('hp')}Bunnpunktet er minus tre, én. Kort sagt: x-verdien er tallet i parentesen med motsatt "
            "fortegn, og y-verdien er tallet bak."
        ):
            self.wait_until_bookmark("h")
            self.play(Write(rows[2][0]), *fade_old(1))
            self.wait_until_bookmark("hw")
            self.play(Write(hint))
            self.wait_until_bookmark("hp")
            self.play(FadeIn(rows[2][2]), Create(graphs[2]), run_time=1.2)
            self.play(GrowFromCenter(dots[2]), FadeIn(tags[2]))
        self.clear()

    # --- 3 · fra standardform ------------------------------------------------------------------------

    def from_standard(self):
        self.section(3)
        task = MathTex(r"f(x) = 2x^2 - 8x + 6", font_size=48)
        coeffs = MathTex(r"a = 2", r"\qquad b = -8", r"\qquad c = 6", font_size=44, color=ACCENT)
        VGroup(task, coeffs).arrange(RIGHT, buff=1.0).to_edge(UP, buff=1.3)
        p_line = MathTex(r"p = -\frac{b}{2a} = -\frac{-8}{2 \cdot 2} = 2", font_size=48)
        q_line = MathTex(r"q = f(2) = 2 \cdot 2^2 - 8 \cdot 2 + 6 = -2", font_size=48)
        result = MathTex(r"f(x) = ", r"2", r"(x - ", r"2", r")^2 - ", r"2", font_size=56)
        result_box = SurroundingRectangle(result, color=ACCENT, buff=0.25, corner_radius=0.08)
        VGroup(p_line, q_line, VGroup(result, result_box)).arrange(DOWN, buff=0.55).next_to(coeffs, DOWN, 0.7).set_x(0)
        with self.voiceover(
            "Ofte får du funksjonen på standardform, som f av x er lik to x i andre minus åtte x pluss seks. "
            f"{mark('a')}Tallet a er det samme i begge formene, altså to. {mark('p')}p er x-verdien til "
            "bunnpunktet, og den gir formelen for symmetrilinjen: minus b delt på to a. Det er minus minus åtte, "
            "delt på fire, altså to."
        ):
            self.play(Write(task), FadeIn(coeffs, shift=DOWN * 0.15))
            self.wait_until_bookmark("a")
            self.play(Circumscribe(coeffs[0], color=ACCENT), run_time=1)
            self.wait_until_bookmark("p")
            self.play(Write(p_line), run_time=2)

        with self.voiceover(
            f"{mark('q')}q er funksjonsverdien i p. f av to er åtte minus seksten pluss seks, altså minus to. "
            f"{mark('res')}Da har vi alt: f av x er lik to ganger x minus to i andre, minus to."
        ):
            self.wait_until_bookmark("q")
            self.play(Write(q_line), run_time=2)
            self.wait_until_bookmark("res")
            self.play(Write(result), run_time=1.4)
            self.play(Create(result_box))
        self.clear()

        self.heading(3)
        how = Text("Med fullstendig kvadrat", font_size=30, color=MUTED)
        s0 = MathTex(r"2x^2 - 8x + 6 =", r"2(x^2 - 4x) + 6", font_size=48)
        s1 = MathTex(r"=", r"2\big((x - 2)^2 - 4\big) + 6", font_size=48)
        s2 = MathTex(r"=", r"2(x - 2)^2 - 8 + 6", font_size=48)
        s3 = MathTex(r"=", r"2(x - 2)^2 - 2", font_size=48)
        lines = self.stack(s0, s1, s2, s3)
        VGroup(how, lines).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(UP * 0.6)
        check_head = Text("Kontroll", font_size=28, color=MUTED)
        check = MathTex(r"2(x^2 - 4x + 4) - 2 = 2x^2 - 8x + 6", font_size=44)
        VGroup(check_head, check).arrange(RIGHT, buff=0.4).next_to(lines, DOWN, 0.8).set_x(0)
        with self.voiceover(
            f"Du kan også komme dit med fullstendig kvadrat. {mark('l1')}Sett totallet utenfor en parentes. "
            f"{mark('l2')}Inni står x i andre minus fire x, og det er x minus to i andre, minus fire. "
            f"{mark('l3')}To ganger minus fire er minus åtte, {mark('l4')}og minus åtte pluss seks er minus to. "
            "Samme svar. Den metoden har vi en egen video om."
        ):
            self.play(FadeIn(how), Write(s0[0]))
            for key, part in (("l1", s0[1]), ("l2", s1), ("l3", s2), ("l4", s3)):
                self.wait_until_bookmark(key)
                self.play(Write(part), run_time=1.3)
            self.play(Create(SurroundingRectangle(s3[1], color=ACCENT, buff=0.1, corner_radius=0.06)))

        with self.voiceover(
            f"{mark('check')}Uansett metode kan du kontrollere svaret. Gang ut parentesen: da skal du komme "
            "tilbake til to x i andre minus åtte x pluss seks."
        ):
            self.wait_until_bookmark("check")
            self.play(FadeIn(check_head), Write(check), run_time=2)
        self.clear()

    # --- 4 · vanlige feil ----------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong1 = MathTex(r"2(x - 2)^2 - 2", r"\quad \Rightarrow \quad", r"(-2,\ -2)", font_size=52, color=RED)
        check = MathTex(r"f(-2) = 2(-2 - 2)^2 - 2 = 30", r"\ \neq -2", font_size=42, color=MUTED)
        check[1].set_color(RED)
        right1 = MathTex(r"x - 2 = 0 \ \text{for}\ x = 2", r"\quad \Rightarrow \quad", r"(2,\ -2)",
                         font_size=52, color=GREEN)
        plus = MathTex(r"(x + 3)^2 + 1", r"\quad \Rightarrow \quad", r"(-3,\ 1)", font_size=44)
        rows = VGroup(wrong1, check, right1, plus).arrange(DOWN, buff=0.6).shift(DOWN * 0.3)
        for r in rows:
            fit(r, config.frame_width - 1.5)
        with self.voiceover(
            "Den vanligste feilen er fortegnet til p. "
            f"{mark('wrong')}Mange ser minus to i parentesen og sier at bunnpunktet er minus to, minus to. "
            f"{mark('check')}Men sett inn x lik minus to. Minus to minus to er minus fire, og i andre blir det "
            f"seksten. Ganger to og minus to gir tretti, ikke minus to. {mark('right')}Parentesen er null når x er "
            f"to, så bunnpunktet er to, minus to. {mark('plus')}Og står det pluss, som i x pluss tre, er p minus tre."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong1))
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=2)
            self.play(Create(Cross(wrong1, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right1))
            self.play(Create(SurroundingRectangle(right1, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("plus")
            self.play(FadeIn(plus, shift=UP * 0.15))
        self.clear()

        self.heading(4)
        f = MathTex(r"f(x) = 2(x - 2)^2 - 2", font_size=46)
        wrong2 = MathTex(r"f(0) = -2", font_size=48, color=RED)
        calc = MathTex(r"f(0) = 2(0 - 2)^2 - 2 = 8 - 2 = 6", font_size=42)
        right2 = VGroup(
            VGroup(Text("skjærer y-aksen i", font_size=28, color=GREEN),
                   MathTex(r"(0,\ 6)", font_size=42, color=GREEN)).arrange(RIGHT, buff=0.25),
            VGroup(MathTex(r"q = -2", font_size=42, color=GREEN),
                   Text("er y-verdien til bunnpunktet", font_size=28, color=GREEN)).arrange(RIGHT, buff=0.25),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        left = VGroup(f, wrong2, calc, right2).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(LEFT * 3.3 + DOWN * 0.2)
        fit(left, 6.6)
        axes = example_axes(5.0, 5.0, 20).move_to(RIGHT * 3.9 + DOWN * 0.4)
        graph = parabola(axes, 2, 2, -2)
        fake = Dot(axes.c2p(0, -2), radius=0.11, color=RED)
        fake_cross = Cross(fake, stroke_color=RED, stroke_width=5, scale_factor=2.2)
        hit = Dot(axes.c2p(0, 6), radius=0.11, color=GREEN)
        hit_tag = MathTex(r"(0,\ 6)", font_size=30, color=GREEN).next_to(hit, LEFT, 0.5)
        vertex = Dot(axes.c2p(2, -2), radius=0.11, color=ACCENT)
        vertex_tag = MathTex(r"(2,\ -2)", font_size=30, color=ACCENT).next_to(vertex, DR, 0.1)
        with self.voiceover(
            "Den andre feilen er å tro at q er der grafen skjærer y-aksen. "
            f"{mark('wrong')}Men minus to er ikke f av null. {mark('calc')}Sett inn null: null minus to i andre er "
            f"fire, ganger to er åtte, minus to er seks. {mark('graph')}Grafen skjærer altså y-aksen i null, seks. "
            f"{mark('right')}q er y-verdien til bunnpunktet. De to er bare like når p er null, altså når bunnpunktet "
            "ligger på y-aksen."
        ):
            self.play(Write(f), Create(axes), Create(graph), run_time=1.5)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2), GrowFromCenter(fake))
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)), Create(fake_cross))
            self.wait_until_bookmark("calc")
            self.play(Write(calc), run_time=2)
            self.wait_until_bookmark("graph")
            self.play(GrowFromCenter(hit), FadeIn(hit_tag), FadeIn(right2[0]))
            self.wait_until_bookmark("right")
            self.play(GrowFromCenter(vertex), FadeIn(vertex_tag), FadeIn(right2[1]))
        self.clear()

    # --- 5 · eksamensoppgave -------------------------------------------------------------------------

    def exam_task(self):
        self.section(5)

        def source():
            return VGroup(
                Text("Eksamen 1T vår 2023 · Del 2 · Oppgave 2c", font_size=30, color=ACCENT),
                Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
            ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)

        credit = source()
        sketch = camp(Text("Bredde", font_size=24), Text("Lengde", font_size=24), h=1.5).next_to(credit, DOWN, 0.4)
        intro = fit(Text(
            "En gruppe speidere har slått opp telt ved en elv. De har et tau som er 80 m langt, og\n"
            "fire pinner. Tauet og pinnene skal de bruke til å sette opp et gjerde rundt teltet.\n"
            "Området de gjerder inn, skal ha form som et rektangel, og de vil ikke sette opp\n"
            "gjerde langs elven. Se skissen ovenfor.",
            font_size=26, line_spacing=1.2,
        ), config.frame_width - 1.4).next_to(sketch, DOWN, 0.45)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2023, del to. "
            f"{mark('task')}En gruppe speidere har slått opp telt ved en elv. De har et tau som er åtti meter langt, "
            "og fire pinner. Tauet og pinnene skal de bruke til å sette opp et gjerde rundt teltet. Området de "
            "gjerder inn, skal ha form som et rektangel, og de vil ikke sette opp gjerde langs elven."
        ):
            self.play(FadeIn(credit))
            self.wait_until_bookmark("task")
            self.play(FadeIn(sketch), run_time=1)
            self.play(Write(intro), run_time=3)
        self.clear()

        self.heading(5)
        credit2 = source()
        claim = Text(
            "Herman påstår at arealet av området blir størst dersom lengden er dobbelt så\nlang som bredden.",
            font_size=28, line_spacing=1.2,
        )
        josefine = Text(
            "Josefine lurer på om de kan tegne en graf som viser at Herman har rett. Hun prøver\n"
            "å sette opp et funksjonsuttrykk som hun kan bruke.",
            font_size=28, line_spacing=1.2,
        )
        task_c = Text(
            "c) Sett opp et funksjonsuttrykk for Josefine. Tegn grafen og vis at Hermann sin\npåstand er riktig.",
            font_size=28, line_spacing=1.2,
        )
        frame = SurroundingRectangle(task_c, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        texts = VGroup(claim, josefine, VGroup(frame, task_c)).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        fit(texts, config.frame_width - 1.4).next_to(credit2, DOWN, 0.6)
        with self.voiceover(
            f"{mark('h')}Herman påstår at arealet av området blir størst dersom lengden er dobbelt så lang som "
            f"bredden. {mark('j')}Josefine lurer på om de kan tegne en graf som viser at Herman har rett. "
            f"{mark('c')}Oppgave c: Sett opp et funksjonsuttrykk for Josefine. Tegn grafen og vis at Herman sin "
            "påstand er riktig. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(credit2))
            self.wait_until_bookmark("h")
            self.play(Write(claim), run_time=2)
            self.wait_until_bookmark("j")
            self.play(Write(josefine), run_time=2)
            self.wait_until_bookmark("c")
            self.play(FadeIn(frame), Write(task_c), run_time=2)
        self.wait(1)
        self.clear()

        self.heading(5)
        sketch = camp(MathTex("x", font_size=40), MathTex("80 - 2x", font_size=40), MathTex("x", font_size=40),
                      w=3.0, h=2.6).move_to(LEFT * 4.3 + DOWN * 0.2)
        rows = [
            MathTex(r"x = \text{bredde}", r"\qquad \text{lengde} = 80 - 2x", font_size=42),
            MathTex(r"A(x) = x(80 - 2x) = -2x^2 + 80x", font_size=42),
            MathTex(r"p = -\frac{80}{2 \cdot (-2)} = 20", font_size=42),
            MathTex(r"q = A(20) = 20 \cdot 40 = 800", font_size=42),
            MathTex(r"A(x) = -2(x - 20)^2 + 800", font_size=48),
        ]
        steps = VGroup(*rows).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fit(steps, 7.6).move_to(RIGHT * 2.6 + DOWN * 0.2)
        with self.voiceover(
            f"La x være bredden i meter. {mark('w')}Gjerdet går langs to bredder og én lengde. To bredder bruker "
            f"to x meter av tauet, {mark('l')}så lengden blir åtti minus to x. {mark('A')}Arealet er bredde ganger "
            "lengde: x ganger åtti minus to x. Ganger vi ut, får vi minus to x i andre pluss åtti x."
        ):
            self.play(FadeIn(sketch[:5]))
            self.wait_until_bookmark("w")
            self.play(FadeIn(sketch[5]), FadeIn(sketch[7]), Write(rows[0][0]))
            self.wait_until_bookmark("l")
            self.play(FadeIn(sketch[6]), Write(rows[0][1]))
            self.wait_until_bookmark("A")
            self.play(Write(rows[1]), run_time=2)

        with self.voiceover(
            f"Nå gjør vi om til toppunktform. {mark('p')}p er minus b delt på to a: minus åtti delt på minus fire, "
            f"altså tjue. {mark('q')}q er A av tjue: tjue ganger førti, altså åtte hundre. "
            f"{mark('res')}Så A av x er lik minus to ganger x minus tjue i andre, pluss åtte hundre."
        ):
            self.wait_until_bookmark("p")
            self.play(Write(rows[2]), run_time=1.6)
            self.wait_until_bookmark("q")
            self.play(Write(rows[3]), run_time=1.6)
            self.wait_until_bookmark("res")
            self.play(Write(rows[4]), run_time=1.4)
            self.play(Create(SurroundingRectangle(rows[4], color=ACCENT, buff=0.15, corner_radius=0.08)))
        self.clear()

        axes = Axes(
            x_range=[0, 45, 5], y_range=[0, 900, 100], x_length=7.0, y_length=5.0,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 20},
            x_axis_config={"numbers_to_include": [10, 20, 30, 40]},
            y_axis_config={"numbers_to_include": [200, 400, 600, 800]},
        ).move_to(LEFT * 2.6 + DOWN * 0.6)
        x_name = Text("bredde (m)", font_size=22, color=MUTED).next_to(axes.x_axis, DOWN, 0.45).align_to(axes.x_axis, RIGHT)
        y_name = Text("areal (m²)", font_size=22, color=MUTED).next_to(axes.y_axis, UP, 0.15)
        top = MathTex(r"A(x) = -2(x - 20)^2 + 800", font_size=44).to_edge(UP, buff=0.5)
        graph = axes.plot(lambda x: -2 * (x - 20) ** 2 + 800, x_range=[0, 40], color=FG, stroke_width=4)
        vertex = Dot(axes.c2p(20, 800), radius=0.11, color=ACCENT)
        vertex_tag = MathTex(r"(20,\ 800)", font_size=32, color=ACCENT).next_to(vertex, UP, 0.15)
        guides = VGroup(DashedLine(axes.c2p(20, 0), axes.c2p(20, 800), color=AXIS),
                        DashedLine(axes.c2p(0, 800), axes.c2p(20, 800), color=AXIS))
        facts = VGroup(
            MathTex(r"\text{bredde} = 20\ \text{m}", font_size=40),
            MathTex(r"\text{lengde} = 80 - 40 = 40\ \text{m}", font_size=40),
            MathTex(r"40 = 2 \cdot 20", font_size=40, color=ACCENT),
            MathTex(r"\text{største areal: } 800\ \text{m}^2", font_size=40),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        fit(facts, 5.0).move_to(RIGHT * 4.3 + DOWN * 0.3)
        with self.voiceover(
            f"{mark('graph')}Her er grafen. x må ligge mellom null og førti, ellers blir en av sidene negativ. "
            f"{mark('top')}a er minus to, så toppunktet er tjue, åtte hundre. Arealet blir størst når bredden er "
            f"tjue meter. {mark('len')}Da er lengden åtti minus førti, altså førti meter. "
            f"{mark('herman')}Førti er dobbelt så mye som tjue, så Herman har rett. {mark('max')}Og det største "
            "arealet er åtte hundre kvadratmeter."
        ):
            self.play(Write(top), Create(axes), FadeIn(x_name), FadeIn(y_name), run_time=1.2)
            self.wait_until_bookmark("graph")
            self.play(Create(graph), run_time=1.8)
            self.wait_until_bookmark("top")
            self.play(GrowFromCenter(vertex), FadeIn(vertex_tag), Create(guides))
            self.play(FadeIn(facts[0], shift=LEFT * 0.2))
            self.wait_until_bookmark("len")
            self.play(FadeIn(facts[1], shift=LEFT * 0.2))
            self.wait_until_bookmark("herman")
            self.play(FadeIn(facts[2], shift=LEFT * 0.2))
            self.play(Circumscribe(facts[2], color=ACCENT), run_time=1)
            self.wait_until_bookmark("max")
            self.play(FadeIn(facts[3], shift=LEFT * 0.2))
        self.clear()

    # --- 6 · oppsummering ----------------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(*RULE, font_size=72).shift(UP * 1.4)
        for i in (A_, P_, Q_):
            f[i].set_color(ACCENT)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. (p, q) er topp- eller bunnpunktet", font_size=28),
            Text("2. Motsatt fortegn: (x + 3)² gir p = −3", font_size=28),
            Text("3. a > 0 gir bunnpunkt, a < 0 gir toppunkt", font_size=28),
            Text("4. Fra standardform: p = −b/2a og q = f(p)", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: i toppunktformen, a ganger x minus p i andre, pluss q, er p, q topp- eller "
            "bunnpunktet. Pass på fortegnet: x pluss tre gir p lik minus tre. Er a positiv, har grafen et "
            "bunnpunkt, og er a negativ, har den et toppunkt. Fra standardform finner du p med minus b delt på "
            f"to a, og q ved å sette p inn i funksjonen. {mark('more')}Vil du øve mer, finner du oppgaver med hint "
            "og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
