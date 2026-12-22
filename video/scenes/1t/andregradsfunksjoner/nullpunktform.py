"""Nullpunktform · Matematikk 1T · Funksjoner · Andregradsfunksjoner.

Content: server/knowledge_base/1t/funksjoner/andregradsfunksjoner.md, rule «Nullpunktform» and the key point
«Med nullpunktene og ett punkt til kan du bestemme a i nullpunktformen».
Exam task: Eksamen 1T vår 2024 (MAT1021, LK20), del 1, oppgave 5, Utdanningsdirektoratet, PDF page 15.
The task text only says «grafen til en funksjon f»; the figure is a parabola, so the video treats f as a
second-degree function and says so. The solutions are our own. Every number was checked with sympy:
2(x − 1)(x − 3) = 2(x² − 4x + 3) = 2x² − 8x + 6 with zeros 1 and 3 and f(0) = 6; a(x − 1)(x − 3) has zeros 1
and 3 for a = 2, 1, −1, with the vertex (2, −a); −(x + 1)(x − 3) has zeros −1, 3 and top (1, 4), x(x − 4) zeros
0, 4 and bottom (2, −4), x + 1 = x − (−1); a(0 − 1)(0 − 3) = 3a = 6 gives a = 2, and f(1) = a·0·(−2) = 0;
2(x + 1)(x + 3) gives f(3) = 2·4·6 = 48 and zeros −1, −3; (x − 1)(x − 3) gives f(0) = 3; exam: a(x + 3)(x − 4)
at 0 is −12a = 24, a = −2, −2(x + 3)(x − 4) = −2(x² − x − 12) = −2x² + 2x + 24, top (1/2, 49/2);
−2x² + 2x + 24 > 12 ⇔ −2x² + 2x + 12 > 0 = −2(x² − x − 6) > 0, x² − x − 6 = 0 has D = 1 + 24 = 25 and
x = (1 ± 5)/2 = 3 or −2, −2(x + 2)(x − 3) = −2x² + 2x + 12, f(−2) = f(3) = 12, and
solve_univariate_inequality(f > 12) = (−2, 3).

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1t/andregradsfunksjoner/nullpunktform.py Nullpunktform preview
With voice:            ./render.sh scenes/1t/andregradsfunksjoner/nullpunktform.py Nullpunktform
Final:                 ./render.sh scenes/1t/andregradsfunksjoner/nullpunktform.py Nullpunktform final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = ["f(x) = ", "a", "(x - ", "x_1", ")(x - ", "x_2", ")"]
A_, X1, X2 = 1, 3, 5  # indices of a, x₁ and x₂ in MathTex(*RULE)
TOPIC_URL = "enkellaering.no/pensum/1t/funksjoner/andregradsfunksjoner"
AGENDA = [
    "Hva er nullpunktform?",
    "Les av nullpunktene",
    "Finn funksjonsuttrykket",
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


def grid(x_range, y_range, x_length, y_length, x_numbers, y_numbers, font_size=22) -> Axes:
    axes = Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
                axis_config={"color": AXIS, "font_size": font_size})
    axes.x_axis.add_numbers(x_numbers, font_size=font_size)
    axes.y_axis.add_numbers(y_numbers, font_size=font_size)
    return axes


def example_axes(x_length=6.0, y_length=5.4, font_size=22, y_numbers=(-2, 2, 4)) -> Axes:
    """Axes for f(x) = 2(x − 1)(x − 3). 1 and 3 are left off: the curve crosses there, tags sit beside it."""
    return grid([-1, 5, 1], [-3, 7, 1], x_length, y_length, [-1, 2, 4, 5], list(y_numbers), font_size)


def cup(axes: Axes, a: float, x1: float, x2: float, color=FG, width=5) -> Mobject:
    """y = a(x − x₁)(x − x₂), cut where it leaves the axes."""
    (x0, xe), (y0, ye) = axes.x_range[:2], axes.y_range[:2]
    lo, hi = x0, xe
    if abs(a) > 1e-6:  # a ValueTracker passing from 1 to −1 hits 0, where the curve is the x-axis
        p = (x1 + x2) / 2
        half = (((ye if a > 0 else y0) - a * (p - x1) * (p - x2)) / a) ** 0.5
        lo, hi = max(x0, p - half), min(xe, p + half)
    return axes.plot(lambda x: a * (x - x1) * (x - x2), x_range=[lo, hi], color=color, stroke_width=width)


def zero_dots(axes: Axes, xs, color=ACCENT, radius=0.11) -> VGroup:
    return VGroup(*(Dot(axes.c2p(x, 0), radius=radius, color=color) for x in xs))


def exam_axes() -> Axes:
    """Axes like the exam figure. −3, 4 and 12 are left off: points and the line y = 12 are labelled there."""
    return grid([-4, 6, 1], [-8, 28, 4], 5.8, 5.6, [-2, -1, 1, 2, 3, 5], [-4, 4, 8, 16, 20], 20)


class Nullpunktform(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.read_off()
        self.find_expression()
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

    def zero_tags(self, dots: VGroup, texts, sides, color=ACCENT, font_size=30) -> VGroup:
        return VGroup(*(MathTex(t, font_size=font_size, color=color).next_to(d, s, 0.08)
                        for t, d, s in zip(texts, dots, sides)))

    # --- intro: zeros you can read off, then the agenda ---------------------------------------------

    def intro(self):
        axes = example_axes().shift(LEFT * 3.4 + DOWN * 0.4)
        graph = cup(axes, 2, 1, 3)
        label = MathTex("y", "=", "2x^2 - 8x + 6", font_size=40).next_to(axes, UP, 0.15)

        title = fit(Text("Nullpunktform", font_size=80, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Andregradsfunksjoner", font_size=26, color=MUTED)
        formula = MathTex(*RULE, font_size=54)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label, right, brand)

        dots = zero_dots(axes, (1, 3), radius=0.12)
        tags = self.zero_tags(dots, ("1", "3"), (DL, DR), font_size=34)
        rewritten = MathTex("y", "=", "2(x - 1)(x - 3)", font_size=40).move_to(label)
        with self.voiceover(
            f"Hvor skjærer denne grafen x-aksen? {mark('pt')}Her, i x lik én og x lik tre. "
            f"{mark('eq')}Fra uttrykket to x i andre minus åtte x pluss seks er det ikke lett å se. Men skriver du "
            "det som to ganger x minus én, ganger x minus tre, står nullpunktene der allerede. "
            f"{mark('f')}Den formen kalles nullpunktform."
        ):
            self.play(Indicate(graph, color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("pt")
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4), FadeIn(tags), run_time=0.9)
            self.remove(*dots)  # LaggedStart added the dots one by one, not their group
            self.add(dots)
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
            f"I denne videoen ser vi først {mark('r1')}hva nullpunktform er, og hvorfor den virker. "
            f"{mark('r2')}Så øver vi på å lese av nullpunktene, {mark('r3')}og finner funksjonsuttrykket når du "
            f"kjenner nullpunktene. {mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, rewritten, dots, tags, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er det: a product is zero when a factor is -------------------------------------------

    def what_it_is(self):
        self.section(1)
        axes = example_axes().move_to(RIGHT * 3.6 + DOWN * 0.4)
        graph = cup(axes, 2, 1, 3)
        dots = zero_dots(axes, (1, 3))
        tags = self.zero_tags(dots, ("1", "3"), (DL, DR))
        f = MathTex(r"y = 2(x - 1)(x - 3)", font_size=38).next_to(axes, UP, 0.1)

        eq0 = MathTex(r"2(x - 1)(x - 3) = 0", font_size=50)
        note = fit(Text("Et produkt er null når en av faktorene er null", font_size=26, color=MUTED), 6.2)
        eq1 = MathTex(r"x - 1 = 0", r"\quad \text{eller} \quad", r"x - 3 = 0", font_size=46)
        eq2 = MathTex(r"x = 1", r"\quad \text{eller} \quad", r"x = 3", font_size=46)
        for i in (0, 2):
            eq2[i].set_color(ACCENT)
        left = VGroup(eq0, note, eq1, eq2).arrange(DOWN, buff=0.6).move_to(LEFT * 3.4 + DOWN * 0.2)
        with self.voiceover(
            f"Hvorfor kan du lese nullpunktene rett av? {mark('eq')}Nullpunktene er der funksjonen er null. "
            f"{mark('prod')}Og et produkt er null når en av faktorene er null. {mark('fac')}Totallet foran blir "
            "aldri null, så enten er x minus én null, eller så er x minus tre null. "
            f"{mark('x')}Det gir x lik én eller x lik tre, {mark('graph')}og akkurat der skjærer grafen x-aksen."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f), run_time=1.5)
            self.wait_until_bookmark("eq")
            self.play(Write(eq0))
            self.wait_until_bookmark("prod")
            self.play(FadeIn(note, shift=UP * 0.1))
            self.wait_until_bookmark("fac")
            self.play(Write(eq1), run_time=1.5)
            self.wait_until_bookmark("x")
            self.play(Write(eq2))
            self.wait_until_bookmark("graph")
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4), FadeIn(tags))
            self.remove(*dots)
            self.add(dots)
        self.clear()

        self.heading(1)
        rule = MathTex(*RULE, font_size=84).shift(UP * 1.2)
        for i in (A_, X1, X2):
            rule[i].set_color(ACCENT)
        zeros_label = Text("nullpunktene", font_size=28, color=ACCENT).next_to(VGroup(rule[X1], rule[X2]), DOWN, 0.4)
        a_label = Text("samme a som i standardformen", font_size=28, color=ACCENT).next_to(rule[A_], UP, 0.45)
        check_head = Text("Kontroll", font_size=28, color=MUTED)
        check = MathTex(r"2(x - 1)(x - 3)", r"= 2(x^2 - 4x + 3)", r"= 2x^2 - 8x + 6", font_size=44)
        fit(VGroup(check_head, check).arrange(DOWN, buff=0.3), config.frame_width - 1.4).next_to(zeros_label, DOWN, 0.8).set_x(0)
        with self.voiceover(
            "Generelt skriver vi nullpunktformen slik: f av x er lik a ganger x minus x én, ganger x minus x to. "
            f"{mark('x')}x én og x to er nullpunktene. {mark('a')}Og a er det samme tallet som står foran x i andre "
            f"i standardformen. {mark('check')}Det ser du når du ganger ut. x minus én ganger x minus tre er x i "
            f"andre minus fire x pluss tre. {mark('two')}Ganger du med to, får du to x i andre minus åtte x pluss seks."
        ):
            self.play(Write(rule), run_time=2.2)
            self.wait_until_bookmark("x")
            self.play(FadeIn(zeros_label, shift=UP * 0.1))
            self.wait_until_bookmark("a")
            self.play(FadeIn(a_label, shift=DOWN * 0.1))
            self.wait_until_bookmark("check")
            self.play(FadeIn(check_head), Write(check[:2]), run_time=1.5)
            self.wait_until_bookmark("two")
            self.play(Write(check[2]))
        self.clear()

        self.heading(1)
        axes = example_axes().move_to(LEFT * 3.3 + DOWN * 0.4)
        a = ValueTracker(2)
        live = always_redraw(lambda: cup(axes, a.get_value(), 1, 3))
        fixed = zero_dots(axes, (1, 3))
        fixed_tags = self.zero_tags(fixed, ("1", "3"), (DL, DR))
        family = MathTex("y = ", "a", "(x - 1)(x - 3)", font_size=50)
        family[1].set_color(ACCENT)
        values = [MathTex(t, font_size=46, color=ACCENT) for t in ("a = 2", "a = 1", "a = -1")]
        notes = VGroup(
            Text("nullpunktene står fast", font_size=28),
            Text("a bestemmer formen", font_size=28),
        ).arrange(DOWN, buff=0.25)
        right = VGroup(family, values[0], notes).arrange(DOWN, buff=0.55).move_to(RIGHT * 3.6 + UP * 1.0)
        for v in values[1:]:
            v.move_to(values[0])
        ghost = DashedVMobject(
            axes.plot(lambda x: (x - 2) ** 2 + 1, x_range=[2 - 6**0.5, 2 + 6**0.5], color=MUTED, stroke_width=4),
            num_dashes=40,
        )
        none_note = Text("Treffer ikke grafen x-aksen,\nfinnes ingen nullpunktform", font_size=26, color=MUTED,
                         line_spacing=1.1).next_to(notes, DOWN, 0.7)
        with self.voiceover(
            f"Hva gjør a? {mark('one')}Med a lik én blir grafen slakere. {mark('neg')}Med a lik minus én snur den. "
            f"{mark('same')}Men nullpunktene ligger fast i én og tre. Nullpunktene alene bestemmer altså ikke "
            f"funksjonen, du trenger a også. {mark('none')}Og formen finnes bare når grafen skjærer eller berører "
            "x-aksen. Ligger parabelen over x-aksen, har den ingen nullpunkter og ingen nullpunktform."
        ):
            first = cup(axes, 2, 1, 3)
            self.play(Create(axes), Write(family), FadeIn(values[0]), run_time=1.2)
            self.play(Create(first), FadeIn(fixed), FadeIn(fixed_tags))
            self.remove(first)
            self.add(live)  # the same curve, now following a
            self.wait_until_bookmark("one")
            self.play(a.animate.set_value(1), Transform(values[0], values[1]), run_time=1.5)
            self.wait_until_bookmark("neg")
            self.play(a.animate.set_value(-1), Transform(values[0], values[2]), run_time=2)
            self.wait_until_bookmark("same")
            self.play(Flash(fixed[0], color=ACCENT), Flash(fixed[1], color=ACCENT), FadeIn(notes[0]))
            self.play(FadeIn(notes[1]))
            self.wait_until_bookmark("none")
            live.clear_updaters()
            self.play(FadeOut(live), FadeOut(fixed), FadeOut(fixed_tags), run_time=0.6)
            self.play(Create(ghost), FadeIn(none_note), run_time=1.5)
        self.clear()

    # --- 2 · les av ------------------------------------------------------------------------------------

    def read_off(self):
        self.section(2)
        axes = grid([-2, 5, 1], [-5, 5, 1], 6.0, 5.4, [-2, 2, 5], [-4, -2, 2, 4], 20).move_to(RIGHT * 3.6 + DOWN * 0.4)
        cases = [  # (a, x₁, x₂, tag texts, tag sides)
            (2, 1, 3, ("1", "3"), (DL, DR)),
            (-1, -1, 3, ("-1", "3"), (UL, UR)),
            (1, 0, 4, ("0", "4"), (DL, DR)),
        ]
        graphs = [cup(axes, a, x1, x2, width=4) for a, x1, x2, *_ in cases]
        dots = [zero_dots(axes, (x1, x2), radius=0.1) for _, x1, x2, *_ in cases]
        tags = [self.zero_tags(d, t, s, font_size=28) for d, (*_, t, s) in zip(dots, cases)]

        def row(tex, zeros, *extra):
            result = VGroup(Text("nullpunkter:", font_size=26, color=MUTED),
                            MathTex(zeros, font_size=38, color=ACCENT)).arrange(RIGHT, buff=0.25)
            return VGroup(MathTex(tex, font_size=44), *extra, result).arrange(DOWN, aligned_edge=LEFT, buff=0.2)

        hint_g = MathTex(r"x + 1 = x - (-1)", font_size=36, color=MUTED)
        hint_h = MathTex(r"x = x - 0", font_size=36, color=MUTED)
        rows = VGroup(
            row(r"f(x) = 2(x - 1)(x - 3)", r"1 \text{ og } 3"),
            row(r"g(x) = -(x + 1)(x - 3)", r"-1 \text{ og } 3", hint_g),
            row(r"h(x) = x(x - 4)", r"0 \text{ og } 4", hint_h),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(LEFT * 3.5 + DOWN * 0.35)

        def fade_old(i):
            return [graphs[i].animate.set_stroke(LINE), dots[i].animate.set_color(MUTED), FadeOut(tags[i])]

        with self.voiceover(
            f"La oss øve på å lese av. {mark('f')}f av x er lik to ganger x minus én, ganger x minus tre. "
            f"{mark('fz')}Nullpunktene er én og tre. Totallet foran endrer ikke dem."
        ):
            self.play(Create(axes), run_time=1)
            self.wait_until_bookmark("f")
            self.play(Write(rows[0][0]), Create(graphs[0]), run_time=1.4)
            self.wait_until_bookmark("fz")
            self.play(FadeIn(rows[0][1]), FadeIn(dots[0]), FadeIn(tags[0]))

        with self.voiceover(
            f"{mark('g')}g av x er lik minus x pluss én, ganger x minus tre. Her står det pluss i den første "
            f"parentesen. {mark('gw')}Skriv x pluss én som x minus minus én. Da ser du at nullpunktet er minus én. "
            f"{mark('gz')}Nullpunktene er minus én og tre. Minustegnet foran betyr at a er minus én, så grafen "
            "vender den hule siden ned."
        ):
            self.wait_until_bookmark("g")
            self.play(Write(rows[1][0]), *fade_old(0))
            self.wait_until_bookmark("gw")
            self.play(Write(hint_g))
            self.wait_until_bookmark("gz")
            self.play(FadeIn(rows[1][2]), Create(graphs[1]), FadeIn(dots[1]), FadeIn(tags[1]), run_time=1.2)

        with self.voiceover(
            f"{mark('h')}Og h av x er lik x ganger x minus fire. {mark('hw')}Den første faktoren er bare x, og den "
            f"er null når x er null. {mark('hz')}Nullpunktene er null og fire. Kort sagt: nullpunktet er tallet i "
            "parentesen med motsatt fortegn."
        ):
            self.wait_until_bookmark("h")
            self.play(Write(rows[2][0]), *fade_old(1))
            self.wait_until_bookmark("hw")
            self.play(Write(hint_h))
            self.wait_until_bookmark("hz")
            self.play(FadeIn(rows[2][2]), Create(graphs[2]), FadeIn(dots[2]), FadeIn(tags[2]), run_time=1.2)
        self.clear()

    # --- 3 · finn funksjonsuttrykket -----------------------------------------------------------------

    def find_expression(self):
        self.section(3)
        axes = example_axes().move_to(RIGHT * 3.7 + DOWN * 0.4)
        graph = cup(axes, 2, 1, 3)
        dots = zero_dots(axes, (1, 3))
        tags = self.zero_tags(dots, ("1", "3"), (DL, DR))
        y_dot = Dot(axes.c2p(0, 6), radius=0.11, color=ACCENT)
        y_tag = MathTex(r"(0,\ 6)", font_size=32, color=ACCENT).next_to(y_dot, RIGHT, 0.15)

        task = Text("Nullpunkter 1 og 3, og grafen går\ngjennom (0, 6). Finn f(x).", font_size=28,
                    line_spacing=1.1)
        steps = VGroup(
            MathTex(r"f(x) = a(x - 1)(x - 3)", font_size=46),
            MathTex(r"f(0) = a(0 - 1)(0 - 3) = 3a", font_size=46),
            MathTex(r"3a = 6 \;\Rightarrow\; a = 2", font_size=46),
            MathTex(r"f(x) = 2(x - 1)(x - 3)", font_size=50),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        left = VGroup(task, steps).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        fit(left, 6.4).move_to(LEFT * 3.4 + UP * 0.25)
        box = SurroundingRectangle(steps[3], color=ACCENT, buff=0.15, corner_radius=0.08)
        tip = VGroup(
            Text("Ikke bruk et nullpunkt:", font_size=24, color=MUTED),
            MathTex(r"f(1) = a \cdot 0 \cdot (-2) = 0", font_size=34, color=MUTED),
        ).arrange(RIGHT, buff=0.25).next_to(left, DOWN, 0.6).align_to(left, LEFT)
        with self.voiceover(
            "Nullpunktformen er nyttig når du kjenner nullpunktene og skal finne funksjonsuttrykket. "
            f"{mark('task')}Her skjærer grafen x-aksen i én og tre, og y-aksen i seks. {mark('s1')}Start med "
            f"nullpunktformen: f av x er lik a ganger x minus én, ganger x minus tre. Nå mangler bare a. "
            f"{mark('s2')}Bruk punktet null, seks. Sett inn x lik null: a ganger minus én ganger minus tre, som er "
            f"tre a. {mark('s3')}Det skal være seks, så tre a er seks, og a er to."
        ):
            self.play(Create(axes), Create(graph), run_time=1.5)
            self.wait_until_bookmark("task")
            self.play(FadeIn(task), FadeIn(dots), FadeIn(tags), GrowFromCenter(y_dot), FadeIn(y_tag))
            self.wait_until_bookmark("s1")
            self.play(Write(steps[0]), run_time=1.4)
            self.wait_until_bookmark("s2")
            self.play(Write(steps[1]), Indicate(y_dot, color=ACCENT), run_time=1.6)
            self.wait_until_bookmark("s3")
            self.play(Write(steps[2]), run_time=1.2)

        with self.voiceover(
            f"{mark('s4')}Altså er f av x lik to ganger x minus én, ganger x minus tre. Det er funksjonen fra "
            f"starten. {mark('tip')}Et tips: bruk et punkt som ikke er et nullpunkt. Setter du inn x lik én, blir "
            "alt null, og null er lik null sier ingenting om a."
        ):
            self.wait_until_bookmark("s4")
            self.play(Write(steps[3]), Create(box), run_time=1.4)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip, shift=UP * 0.1))
        self.clear()

    # --- 4 · vanlige feil ----------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        given = MathTex(r"\text{Nullpunkter: } x = 1 \text{ og } x = 3", font_size=44)
        wrong = MathTex(r"f(x) = 2(x + 1)(x + 3)", font_size=52, color=RED)
        check = MathTex(r"f(3) = 2 \cdot 4 \cdot 6 = 48", r"\ \neq 0", font_size=42, color=MUTED)
        check[1].set_color(RED)
        right = VGroup(
            MathTex(r"f(x) = 2(x - 1)(x - 3)", font_size=52, color=GREEN),
            MathTex(r"x - 3 = 0 \ \text{for}\ x = 3", font_size=38, color=GREEN),
        ).arrange(RIGHT, buff=0.7)
        neg = MathTex(r"x = -2", r"\quad \Rightarrow \quad", r"(x + 2)", font_size=44)
        rows = VGroup(given, wrong, check, right, neg).arrange(DOWN, buff=0.55).shift(DOWN * 0.35)
        for r in rows:
            fit(r, config.frame_width - 1.5)
        with self.voiceover(
            f"Den vanligste feilen er fortegnet. {mark('wrong')}Nullpunktene er én og tre, og mange skriver to "
            f"ganger x pluss én, ganger x pluss tre. {mark('check')}Men sett inn x lik tre: tre pluss én er fire, "
            f"tre pluss tre er seks, og to ganger fire ganger seks er førtiåtte, ikke null. {mark('right')}Faktoren "
            f"må bli null når x er tre, og det gjør x minus tre. {mark('neg')}Er nullpunktet negativt, for eksempel "
            "minus to, blir faktoren x pluss to."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=2)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right[0]), FadeIn(right[1]))
            self.play(Create(SurroundingRectangle(right[0], color=GREEN, buff=0.15)))
            self.wait_until_bookmark("neg")
            self.play(FadeIn(neg, shift=UP * 0.15))
        self.clear()

        self.heading(4)
        axes = example_axes(5.4, 5.2, 20, (-2, 2)).move_to(RIGHT * 3.8 + DOWN * 0.4)  # (x − 1)(x − 3) crosses 4
        good = cup(axes, 2, 1, 3, width=4)
        bad = cup(axes, 1, 1, 3, color=RED, width=4)
        dots = zero_dots(axes, (1, 3), color=FG, radius=0.1)
        tags = self.zero_tags(dots, ("1", "3"), (DL, DR), color=FG, font_size=28)
        hit_bad = Dot(axes.c2p(0, 3), radius=0.1, color=RED)
        tag_bad = MathTex(r"(0,\ 3)", font_size=28, color=RED).next_to(hit_bad, LEFT, 0.2)
        hit_good = Dot(axes.c2p(0, 6), radius=0.1, color=GREEN)
        tag_good = MathTex(r"(0,\ 6)", font_size=28, color=GREEN).next_to(hit_good, RIGHT, 0.15)
        wrong2 = MathTex(r"f(x) = (x - 1)(x - 3)", font_size=46, color=RED)
        check2 = MathTex(r"f(0) = (-1)(-3) = 3", r"\ \neq 6", font_size=42, color=MUTED)
        check2[1].set_color(RED)
        same = Text("samme nullpunkter, annen funksjon", font_size=26, color=MUTED)
        right2 = MathTex(r"f(x) = 2(x - 1)(x - 3)", font_size=46, color=GREEN)
        left = VGroup(wrong2, same, check2, right2).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        fit(left, 6.2).move_to(LEFT * 3.5 + DOWN * 0.2)
        with self.voiceover(
            f"Den andre feilen er å glemme a. {mark('wrong')}Kjenner du nullpunktene én og tre, er det fristende å "
            f"skrive bare x minus én, ganger x minus tre. {mark('graph')}Den grafen har de samme nullpunktene, men "
            f"den er en annen funksjon. {mark('check')}Den skjærer y-aksen i tre, ikke i seks. "
            f"{mark('right')}Bruk derfor alltid et punkt til for å finne a. Her er a to."
        ):
            self.play(Create(axes), Create(good), FadeIn(dots), FadeIn(tags), run_time=1.4)
            self.play(GrowFromCenter(hit_good), FadeIn(tag_good))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.wait_until_bookmark("graph")
            self.play(Create(bad), FadeIn(same), run_time=1.5)
            self.wait_until_bookmark("check")
            self.play(Write(check2), GrowFromCenter(hit_bad), FadeIn(tag_bad), run_time=1.5)
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2), Indicate(good, color=GREEN, scale_factor=1.0))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave -------------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        axes = exam_axes().move_to(RIGHT * 3.7 + DOWN * 0.45)
        curve = cup(axes, -2, -3, 4, width=4)
        dots = VGroup(*(Dot(axes.c2p(x, y), radius=0.09, color=FG) for x, y in ((-3, 0), (4, 0), (0, 24))))
        tags = VGroup(
            MathTex(r"(-3,0)", font_size=28).next_to(dots[0], UL, 0.08),
            MathTex(r"(4,0)", font_size=28).next_to(dots[1], UR, 0.08),
            MathTex(r"(0,24)", font_size=28).next_to(dots[2], UL, 0.08),
        )

        credit = VGroup(
            Text("Eksamen 1T vår 2024 · Del 1 · Oppgave 5", font_size=28, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        task = VGroup(
            MarkupText("Figuren viser grafen til en funksjon <i>f</i>.", font_size=30),
            MarkupText("a)  Bestem <i>f</i>(<i>x</i>)", font_size=30),
            MarkupText("b)  Løs ulikheten <i>f</i>(<i>x</i>) &gt; 12", font_size=30),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        task[1:].shift(DOWN * 0.3)
        frame = SurroundingRectangle(task, color=LINE, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        left = VGroup(credit, VGroup(frame, task)).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        fit(left, 6.3).move_to(LEFT * 3.5 + UP * 0.1)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2024, del én, uten hjelpemidler. "
            f"{mark('task')}Figuren viser grafen til en funksjon f. {mark('pts')}Grafen går gjennom punktene minus "
            f"tre, null, fire, null og null, tjuefire. {mark('a')}Oppgave a: Bestem f av x. {mark('b')}Oppgave b: "
            "Løs ulikheten f av x større enn tolv. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(credit))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[0]), Create(axes), Create(curve), run_time=1.6)
            self.wait_until_bookmark("pts")
            self.play(LaggedStart(*(AnimationGroup(GrowFromCenter(d), FadeIn(t)) for d, t in zip(dots, tags)),
                                  lag_ratio=0.5), run_time=1.5)
            self.wait_until_bookmark("a")
            self.play(Write(task[1]))
            self.wait_until_bookmark("b")
            self.play(Write(task[2]))
        self.wait(1)
        self.play(FadeOut(left), run_time=0.6)

        head_a = MarkupText("a)  Bestem <i>f</i>(<i>x</i>)", font_size=28, color=MUTED)
        rows_a = VGroup(
            MathTex(r"f(x) = a(x + 3)(x - 4)", font_size=44),
            MathTex(r"f(0) = a \cdot 3 \cdot (-4) = -12a", font_size=44),
            MathTex(r"-12a = 24 \;\Rightarrow\; a = -2", font_size=44),
            MathTex(r"f(x) = -2(x + 3)(x - 4)", font_size=48),
            MathTex(r"= -2x^2 + 2x + 24", font_size=42, color=MUTED),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        rows_a[4].shift(RIGHT * (rows_a[3][0][4].get_x() - rows_a[4][0][0].get_x()))  # "=" under "="
        left_a = VGroup(head_a, rows_a).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        fit(left_a, 6.3).move_to(LEFT * 3.5 + DOWN * 0.15)
        box_a = SurroundingRectangle(rows_a[3], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('z')}Grafen er en parabel, så f er en andregradsfunksjon, og den skjærer x-aksen i minus tre "
            f"og fire. {mark('s1')}Nullpunktformen gir f av x lik a ganger x pluss tre, ganger x minus fire. Legg "
            f"merke til fortegnene: minus tre gir x pluss tre. {mark('s2')}Så bruker vi punktet null, tjuefire. f av "
            "null er a ganger tre ganger minus fire, altså minus tolv a."
        ):
            self.play(FadeIn(head_a))
            self.wait_until_bookmark("z")
            self.play(Indicate(dots[0], color=ACCENT, scale_factor=1.8), Indicate(dots[1], color=ACCENT, scale_factor=1.8))
            self.wait_until_bookmark("s1")
            self.play(Write(rows_a[0]), run_time=1.4)
            self.wait_until_bookmark("s2")
            self.play(Write(rows_a[1]), Indicate(dots[2], color=ACCENT, scale_factor=1.8), run_time=1.6)

        with self.voiceover(
            f"{mark('s3')}Minus tolv a skal være tjuefire, så a er minus to. Det stemmer med at parabelen vender den "
            f"hule siden ned. {mark('s4')}Svaret er f av x lik minus to ganger x pluss tre, ganger x minus fire. "
            f"{mark('std')}Ganger du ut, får du minus to x i andre pluss to x pluss tjuefire."
        ):
            self.wait_until_bookmark("s3")
            self.play(Write(rows_a[2]), run_time=1.4)
            self.wait_until_bookmark("s4")
            self.play(Write(rows_a[3]), Create(box_a), run_time=1.4)
            self.wait_until_bookmark("std")
            self.play(Write(rows_a[4]), run_time=1.4)
        self.wait(0.5)
        self.play(FadeOut(left_a), FadeOut(box_a), run_time=0.6)

        head_b = MarkupText("b)  Løs ulikheten <i>f</i>(<i>x</i>) &gt; 12", font_size=28, color=MUTED)
        rows_b = VGroup(
            MathTex(r"-2x^2 + 2x + 24 > 12", font_size=42),
            MathTex(r"-2x^2 + 2x + 12 > 0", font_size=42),
            MathTex(r"-2(x^2 - x - 6) > 0", font_size=42),
            MathTex(r"x^2 - x - 6 = 0:\quad x = \frac{1 \pm 5}{2}", font_size=36, color=MUTED),
            MathTex(r"-2(x + 2)(x - 3) > 0", font_size=42),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        answer = MathTex(r"-2 < x < 3", font_size=50, color=ACCENT)
        left_b = VGroup(head_b, rows_b, answer).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        fit(left_b, 6.3).move_to(LEFT * 3.5 + DOWN * 0.3)
        box_b = SurroundingRectangle(answer, color=ACCENT, buff=0.15, corner_radius=0.08)

        level = DashedLine(axes.c2p(-4, 12), axes.c2p(6, 12), color=ACCENT, dash_length=0.12)
        level_tag = MathTex(r"y = 12", font_size=28, color=ACCENT).next_to(axes.c2p(6, 12), UL, 0.1)
        above = axes.plot(lambda x: -2 * (x + 3) * (x - 4), x_range=[-2, 3], color=ACCENT, stroke_width=8)
        hits = VGroup(*(Dot(axes.c2p(x, 12), radius=0.09, color=ACCENT) for x in (-2, 3)))
        drops = VGroup(*(DashedLine(axes.c2p(x, 12), axes.c2p(x, 0), color=AXIS, dash_length=0.08) for x in (-2, 3)))
        span = Line(axes.c2p(-2, 0), axes.c2p(3, 0), color=ACCENT, stroke_width=8)
        ends = VGroup(*(Circle(radius=0.08, color=ACCENT, stroke_width=4, fill_color=BG, fill_opacity=1)
                        .move_to(axes.c2p(x, 0)) for x in (-2, 3)))
        with self.voiceover(
            f"{mark('l1')}Nå b. Sett inn uttrykket for f av x, {mark('l2')}og trekk fra tolv på begge sider. "
            f"{mark('l3')}Så skriver vi venstresiden på nullpunktform. Sett minus to utenfor: inni står x i andre "
            f"minus x minus seks. {mark('abc')}a-b-c-formelen gir nullpunktene: én pluss minus fem, delt på to, "
            f"altså tre og minus to. {mark('l5')}Da kan ulikheten skrives slik: minus to ganger x pluss to, ganger "
            "x minus tre, større enn null."
        ):
            self.play(FadeIn(head_b))
            self.wait_until_bookmark("l1")
            self.play(Write(rows_b[0]), run_time=1.2)
            self.wait_until_bookmark("l2")
            self.play(Write(rows_b[1]), run_time=1.2)
            self.wait_until_bookmark("l3")
            self.play(Write(rows_b[2]), run_time=1.2)
            self.wait_until_bookmark("abc")
            self.play(Write(rows_b[3]), run_time=1.4)
            self.wait_until_bookmark("l5")
            self.play(Write(rows_b[4]), run_time=1.4)

        with self.voiceover(
            f"{mark('sign')}Venstresiden er en parabel med nullpunkter i minus to og tre. a er negativ, så den "
            f"vender den hule siden ned og er positiv mellom nullpunktene. {mark('graph')}Det ser du på grafen "
            f"også: f ligger over linjen y lik tolv mellom x lik minus to og x lik tre. {mark('ans')}Svaret er at "
            "x ligger mellom minus to og tre."
        ):
            self.wait_until_bookmark("sign")
            self.play(Indicate(rows_b[4], color=ACCENT, scale_factor=1.05), run_time=1.2)
            self.wait_until_bookmark("graph")
            self.play(Create(level), FadeIn(level_tag), run_time=1)
            self.play(GrowFromCenter(hits[0]), GrowFromCenter(hits[1]), Create(above), run_time=1.2)
            self.play(Create(drops), Create(span), FadeIn(ends))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(box_b))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering ----------------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(*RULE, font_size=72).shift(UP * 1.4)
        for i in (A_, X1, X2):
            f[i].set_color(ACCENT)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Nullpunktene står i parentesene, med motsatt fortegn", font_size=28),
            Text("2. Nullpunktet x = −2 gir faktoren (x + 2)", font_size=28),
            Text("3. Glem ikke a: finn den med ett punkt til", font_size=28),
            Text("4. Ulikheter: finn nullpunktene, og se hvor grafen er over eller under", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.4)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: i nullpunktformen, a ganger x minus x én, ganger x minus x to, leser du nullpunktene "
            "rett av. Pass på fortegnet: nullpunktet minus to gir faktoren x pluss to. Glem ikke a. Den finner du "
            "ved å sette inn ett punkt til som ikke er et nullpunkt. Og ulikheter løser du ved å finne nullpunktene "
            f"og se hvor grafen ligger over eller under. {mark('more')}Vil du øve mer, finner du oppgaver med hint "
            "og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
