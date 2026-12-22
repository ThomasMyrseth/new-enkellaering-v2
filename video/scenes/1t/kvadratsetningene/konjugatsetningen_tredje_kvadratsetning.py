"""Konjugatsetningen (tredje kvadratsetning) · Matematikk 1T · Algebra, identiteter og bevis · Kvadratsetningene og faktorisering.

Content: server/knowledge_base/1t/algebra/kvadratsetningene.md, rule «Konjugatsetningen (tredje kvadratsetning)».
Exam task: Eksamen 1T vår 2024 (MAT1021, LK20), del 1, oppgave 3, Utdanningsdirektoratet, PDF page 14.
The KB's «eksamen-1» cites this task; the video copies the original text and redraws its figure. The solution is
our own. Every number was checked with sympy: (a + b)(a − b) = a² − ab + ab − b² = a² − b²;
a(a − b) + (a − b)b = a(a − b) + b(a − b) = (a + b)(a − b); 21 · 19 = (20 + 1)(20 − 1) = 20² − 1² = 400 − 1 = 399;
(x + 5)(x − 5) = x² − 25; x² − 9 = x² − 3² = (x + 3)(x − 3) = x² − 3x + 3x − 9;
4x² − 25 = (2x)² − 5² = (2x + 5)(2x − 5); 2x² − 18 = 2(x² − 9) = 2(x + 3)(x − 3);
(x² − 9)/(x² − 3x) = (x + 3)(x − 3)/(x(x − 3)) = (x + 3)/x, with x² − 3x = 0 at x = 0 and 3;
at x = 0, x² + 9 = 9 but (x + 3)(x − 3) = −9, and x² + 9 = 0 has no real roots;
at x = 0, (x − 3)² = 9 but x² − 9 = −9, and (x − 3)² = x² − 6x + 9.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/kvadratsetningene/konjugatsetningen_tredje_kvadratsetning.py Konjugatsetningen
With voice:            uv run manim -ql scenes/1t/kvadratsetningene/konjugatsetningen_tredje_kvadratsetning.py Konjugatsetningen
Final:                 uv run manim -qh scenes/1t/kvadratsetningene/konjugatsetningen_tredje_kvadratsetning.py Konjugatsetningen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = ["(a + b)(a - b)", "=", "a^2 - b^2"]
TOPIC_URL = "enkellaering.no/pensum/1t/algebra/kvadratsetningene"
EXAM_GREEN = "#b3dfcc"  # the exam figure's fill: its text says «det grønne området»
AGENDA = [
    "Hva er konjugatsetningen?",
    "Eksempel: faktoriser x² − 9",
    "Forkort en brøk",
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


def box(w: float, h: float, ul: np.ndarray, fill: str, opacity: float) -> Rectangle:
    """A rectangle with its upper-left corner at ul: one piece of the area picture."""
    r = Rectangle(width=w, height=h, stroke_color=FG, stroke_width=3, fill_color=fill, fill_opacity=opacity)
    return r.move_to(ul + np.array([w / 2, -h / 2, 0]))


def quarter_turn_pivot(start: np.ndarray, end: np.ndarray) -> np.ndarray:
    """The point a clockwise quarter turn must pivot on to carry the centre start to end."""
    ux, uy = (end - start)[:2]
    d = np.array([-(ux + uy) / 2, (ux - uy) / 2, 0])
    return start - d


def frac(num: list[str], den: list[str], font_size=50) -> VGroup:
    """A fraction built from parts, so single factors can be struck out (one \\frac can't be split)."""
    n = MathTex(*num, font_size=font_size)
    d = MathTex(*den, font_size=font_size)
    w = max(n.width, d.width) + 0.15
    bar = Line(LEFT * w / 2, RIGHT * w / 2, color=FG, stroke_width=3)
    n.next_to(bar, UP, 0.12)
    d.next_to(bar, DOWN, 0.12)
    return VGroup(n, bar, d)


def strike(m: Mobject) -> Line:
    return Line(m.get_corner(DL), m.get_corner(UR), color=ACCENT, stroke_width=5)


def exam_figure(side: float, ul: np.ndarray) -> VGroup:
    """The figure of the exam task: a square with side a, white corner square b, the rest green.
    Proportions as in the PDF (b = 0.4 a). Returns (left, top_right, hole, labels)."""
    s, b = side, 0.4 * side
    d = s - b
    left = box(d, s, ul, EXAM_GREEN, 1)
    top_right = box(b, d, ul + RIGHT * d, EXAM_GREEN, 1)
    hole = box(b, b, ul + RIGHT * d + DOWN * d, BG, 1)
    fs = 34
    labels = VGroup(
        MathTex("a - b", font_size=fs).next_to(left, UP, 0.15),
        MathTex("b", font_size=fs).next_to(top_right, UP, 0.15),
        MathTex("a - b", font_size=fs).next_to(top_right, RIGHT, 0.2),
        MathTex("b", font_size=fs).next_to(hole, RIGHT, 0.2),
        MathTex("a", font_size=fs).next_to(left, LEFT, 0.45),
        MathTex("a - b", font_size=fs).next_to(left, DOWN, 0.15),
        MathTex("b", font_size=fs).next_to(hole, DOWN, 0.15),
    )
    labels[1].align_to(labels[0], DOWN)
    labels[6].align_to(labels[5], UP)
    return VGroup(left, top_right, hole, labels)


class Konjugatsetningen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.fraction()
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

    # --- intro: 21 · 19 in your head, then the agenda ------------------------------------------

    def intro(self):
        h0 = MathTex(r"21 \cdot 19 =", r"\ ?", font_size=60)
        h1 = MathTex("=", "(20 + 1)(20 - 1)", font_size=48)
        h2 = MathTex("=", "20^2 - 1^2", font_size=48)
        h3 = MathTex("=", "400 - 1", font_size=48)
        hook = self.stack(h0, h1, h2, h3, buff=0.45).move_to(LEFT * 3.3 + UP * 0.2)
        answer = MathTex("399", font_size=60, color=ACCENT).move_to(h0[1], LEFT)

        title = fit(Text("Konjugatsetningen", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Kvadratsetningene", font_size=26, color=MUTED)
        formula = fit(MathTex(*RULE, font_size=48), 5.6)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(h0, right, brand)

        with self.voiceover(
            "Hva er tjueen ganger nitten? Det klarer du i hodet. "
            f"{mark('l1')}Skriv tjueen som tjue pluss én, og nitten som tjue minus én. "
            f"{mark('l2')}Da er produktet tjue i andre minus én i andre. "
            f"{mark('l3')}Det er fire hundre minus én, {mark('ans')}altså tre hundre og nittini. "
            f"{mark('f')}Trikset heter konjugatsetningen, og det er det denne videoen handler om."
        ):
            self.play(Indicate(h0[1], color=ACCENT), run_time=1)
            self.wait_until_bookmark("l1")
            self.play(Write(h1), run_time=1.2)
            self.wait_until_bookmark("l2")
            self.play(Write(h2), run_time=1.2)
            self.wait_until_bookmark("l3")
            self.play(Write(h3), run_time=1)
            self.wait_until_bookmark("ans")
            self.play(ReplacementTransform(h0[1], answer))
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
            f"I denne videoen ser vi først {mark('r1')}hva konjugatsetningen er, med en figur. "
            f"{mark('r2')}Så bruker vi den til å faktorisere, {mark('r3')}og til å forkorte en brøk. "
            f"{mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(hook, answer, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er det: cut a corner off a square, move a piece, get a rectangle ----------------

    def what_it_is(self):
        self.section(1)
        A, B = 3.6, 1.4
        D = A - B
        ul = np.array([-5.5, 2.1, 0])  # leaves room for the «a − b» label on the left
        sq = box(A, A, ul, FILL, 0.9)
        corner_ul = ul + RIGHT * D + DOWN * D
        rest = Polygon(
            ul, ul + RIGHT * A, ul + RIGHT * A + DOWN * D, corner_ul, ul + RIGHT * D + DOWN * A, ul + DOWN * A,
            stroke_color=FG, stroke_width=3, fill_color=FILL, fill_opacity=0.9,
        )
        cover = box(B, B, corner_ul, BG, 1).set_stroke(width=0)
        hole = DashedVMobject(box(B, B, corner_ul, BG, 0), num_dashes=16).set_stroke(MUTED, 3)
        top = box(A, D, ul, FILL, 0.9)
        piece = box(D, B, ul + DOWN * D, FILL, 0.9)

        fs = 40
        top_a = MathTex("a", font_size=fs).next_to(sq, UP, 0.15)
        left_a = MathTex("a", font_size=fs).next_to(sq, LEFT, 0.2)
        in_sq = MathTex("a^2", font_size=52).move_to(sq)
        hole_b1 = MathTex("b", font_size=fs).next_to(cover, DOWN, 0.15)
        hole_b2 = MathTex("b", font_size=fs).next_to(cover, RIGHT, 0.2)
        in_hole = MathTex("b^2", font_size=40, color=MUTED).move_to(cover)
        left_d = MathTex("a - b", font_size=fs).next_to(top, LEFT, 0.2)
        left_b = MathTex("b", font_size=fs).next_to(piece, LEFT, 0.2)
        bottom_d = MathTex("a - b", font_size=fs).next_to(piece, DOWN, 0.15).align_to(hole_b1, UP)

        eq = MathTex("a^2 - b^2", "=", "(a + b)(a - b)", font_size=50).move_to(RIGHT * 3.5 + UP * 0.9)

        with self.voiceover(
            "Konjugatsetningen handler om en differanse av to kvadrater, a i andre minus b i andre. "
            f"{mark('sq')}Start med et kvadrat med side a. Arealet er a i andre. "
            f"{mark('cut')}Klipp ut et lite kvadrat med side b i hjørnet. "
            f"{mark('rest')}Det som er igjen, har arealet a i andre minus b i andre. "
            f"{mark('split')}Del resten i to rektangler. Det øverste er a bredt og a minus b høyt. "
            f"{mark('piece')}Det nederste er a minus b bredt og b høyt. "
            f"{mark('move')}Nå snur vi det nederste rektangelet, og legger det inntil det øverste."
        ):
            self.wait_until_bookmark("sq")
            self.play(DrawBorderThenFill(sq), FadeIn(top_a), FadeIn(left_a), Write(in_sq))
            self.wait_until_bookmark("cut")
            self.play(FadeIn(cover), Create(hole), FadeIn(in_hole), FadeIn(hole_b1), FadeIn(hole_b2))
            self.remove(sq, cover)  # the L-shaped rest replaces the square; the hole stays on top
            self.add(rest, hole, in_hole, in_sq)
            self.wait_until_bookmark("rest")
            self.play(FadeOut(in_sq), Write(eq[0]))
            self.wait_until_bookmark("split")
            self.remove(rest)
            self.add(top, piece)
            self.add(hole, in_hole)
            self.play(Indicate(top, color=ACCENT, scale_factor=1.03), ReplacementTransform(left_a, left_d))
            self.wait_until_bookmark("piece")
            self.play(Indicate(piece, color=ACCENT, scale_factor=1.05), FadeIn(left_b), FadeIn(bottom_d))
            self.wait_until_bookmark("move")
            self.play(FadeOut(VGroup(hole, in_hole, hole_b1, hole_b2, left_b, bottom_d)), run_time=0.5)
            target = box(B, D, ul + RIGHT * A, FILL, 0.9)
            pivot = quarter_turn_pivot(piece.get_center(), target.get_center())
            piece.set_z_index(1)
            self.play(Rotate(piece, -PI / 2, about_point=pivot), run_time=1.6)
            piece.set_z_index(0)
            top_b = MathTex("b", font_size=fs).next_to(piece, UP, 0.15).align_to(top_a, DOWN)
            self.play(FadeIn(top_b), run_time=0.5)

        whole = Rectangle(width=A + B, height=D, stroke_color=ACCENT, stroke_width=6).move_to(
            ul + np.array([(A + B) / 2, -D / 2, 0])
        )
        brace = Brace(whole, DOWN, color=MUTED)
        brace_label = MathTex("a + b", font_size=fs).next_to(brace, DOWN, 0.1)
        eq_box = SurroundingRectangle(eq, color=ACCENT, buff=0.25, corner_radius=0.08)
        note = Text("samme areal, bare flyttet", font_size=26, color=MUTED).next_to(eq_box, DOWN, 0.4)
        with self.voiceover(
            "Nå har vi et rektangel. "
            f"{mark('w')}Bredden er a pluss b, {mark('h')}og høyden er a minus b. "
            f"{mark('eq')}Arealet har ikke endret seg, for vi har bare flyttet en bit. Så a i andre minus b i "
            "andre er lik a pluss b, ganger a minus b."
        ):
            self.play(Create(whole))
            self.wait_until_bookmark("w")
            self.play(GrowFromCenter(brace), FadeIn(brace_label))
            self.wait_until_bookmark("h")
            self.play(Indicate(left_d, color=ACCENT))
            self.wait_until_bookmark("eq")
            self.play(Write(eq[1:]), run_time=1.6)
            self.play(Create(eq_box), FadeIn(note, shift=UP * 0.15))
        self.clear()

        self.heading(1)
        m0 = MathTex("(a + b)(a - b) =", "a^2", "- ab", "+ ab", "- b^2", font_size=56)
        m1 = MathTex("=", "a^2 - b^2", font_size=56)
        lines = self.stack(m0, m1).move_to(UP * 1.7)
        strikes = VGroup(strike(m0[2]), strike(m0[3]))
        with self.voiceover(
            "Du kan også se det ved å gange ut parentesene. "
            f"{mark('l1')}a ganger a er a i andre. a ganger minus b er minus a ganger b. "
            "b ganger a er pluss a ganger b, og b ganger minus b er minus b i andre. "
            f"{mark('cancel')}Minus a b og pluss a b opphever hverandre, {mark('l2')}så igjen står a i andre "
            "minus b i andre."
        ):
            self.play(Write(m0[0]))
            self.wait_until_bookmark("l1")
            self.play(LaggedStart(*(Write(p) for p in m0[1:]), lag_ratio=0.8), run_time=4)
            self.wait_until_bookmark("cancel")
            self.play(Create(strikes), m0[2:4].animate.set_color(MUTED))
            self.wait_until_bookmark("l2")
            self.play(Write(m1))

        rule = MathTex(*RULE, font_size=72).next_to(lines, DOWN, 1.6)
        rule_box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        up, down = rule_box.get_top()[1] + 0.25, rule_box.get_bottom()[1] - 0.25
        xs = rule[0].get_x(), rule[2].get_x()
        fwd = Arrow([xs[0], up, 0], [xs[1], up, 0], color=MUTED, buff=0)
        back = Arrow([xs[1], down, 0], [xs[0], down, 0], color=ACCENT, buff=0)
        fwd_label = Text("gange ut", font_size=26, color=MUTED).next_to(fwd, UP, 0.1)
        back_label = Text("faktorisere", font_size=26, color=ACCENT).next_to(back, DOWN, 0.1)
        with self.voiceover(
            f"{mark('rule')}Det er konjugatsetningen: a pluss b, ganger a minus b, er lik a i andre minus b i andre. "
            f"{mark('conj')}Parentesene er like, bortsett fra fortegnet i midten. Slike par kalles konjugater, "
            "derav navnet. Den kalles også tredje kvadratsetning. "
            f"{mark('fwd')}Forlengs bruker du den til å gange ut. "
            f"{mark('back')}Baklengs faktoriserer du en differanse av to kvadrater, og det er der den er mest nyttig."
        ):
            self.wait_until_bookmark("rule")
            self.play(FadeIn(rule_box), Write(rule), run_time=2)
            self.wait_until_bookmark("conj")
            self.play(Indicate(rule[0], color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("fwd")
            self.play(GrowArrow(fwd), FadeIn(fwd_label))
            self.wait_until_bookmark("back")
            self.play(GrowArrow(back), FadeIn(back_label))
        self.clear()

    # --- 2 · eksempel: gange ut og faktorisere ----------------------------------------------------

    def example(self):
        self.section(2)
        fs = 50
        row1 = MathTex("(x + 5)(x - 5)", "=", "x^2 - 25", font_size=fs)
        row2 = MathTex("x^2 - 9", "=", "x^2 - 3^2", "=", "(x + 3)(x - 3)", font_size=fs)
        row3 = MathTex("(x + 3)(x - 3)", "=", "x^2 - 3x + 3x - 9", "=", "x^2 - 9", font_size=44, color=MUTED)
        rows = VGroup(row1, row2, row3).arrange(DOWN, buff=0.9, aligned_edge=LEFT).move_to(RIGHT * 1.0 + DOWN * 0.1)
        labels = VGroup(
            Text("Forlengs", font_size=28, color=MUTED).next_to(row1, LEFT, 0.6),
            Text("Baklengs", font_size=28, color=ACCENT).next_to(row2, LEFT, 0.6),
            Text("Sjekk", font_size=28, color=MUTED).next_to(row3, LEFT, 0.6),
        )
        for lab in labels:
            lab.align_to(labels[1], RIGHT)
        ab = MathTex(r"a = x,\quad b = 3", font_size=36, color=ACCENT).next_to(row2[2], DOWN, 0.2)
        with self.voiceover(
            f"{mark('fwd')}Først forlengs. x pluss fem, ganger x minus fem. Her er a lik x og b lik fem, "
            f"{mark('r1')}så svaret er x i andre minus tjuefem. Ikke noe midtledd. "
            f"{mark('back')}Så baklengs. Faktoriser x i andre minus ni. Se etter to kvadrater med minus mellom. "
            f"{mark('sq')}x i andre er et kvadrat, og ni er tre i andre. {mark('ab')}Da er a lik x og b lik tre, "
            f"{mark('fac')}og x i andre minus ni er x pluss tre, ganger x minus tre."
        ):
            self.wait_until_bookmark("fwd")
            self.play(FadeIn(labels[0]), Write(row1[0]))
            self.wait_until_bookmark("r1")
            self.play(Write(row1[1:]))
            self.wait_until_bookmark("back")
            self.play(FadeIn(labels[1]), Write(row2[0]))
            self.wait_until_bookmark("sq")
            self.play(Write(row2[1:3]))
            self.wait_until_bookmark("ab")
            self.play(FadeIn(ab, shift=UP * 0.1))
            self.wait_until_bookmark("fac")
            self.play(Write(row2[3:]), run_time=1.4)
            self.play(Create(SurroundingRectangle(row2[4], color=ACCENT, buff=0.12, corner_radius=0.06)))

        with self.voiceover(
            f"{mark('chk')}Sjekk alltid ved å gange ut igjen. x pluss tre ganger x minus tre er x i andre, "
            f"minus tre x, pluss tre x, minus ni. {mark('ok')}Midtleddene forsvinner, og du er tilbake der du startet."
        ):
            self.wait_until_bookmark("chk")
            self.play(FadeIn(labels[2]), Write(row3[:3]), run_time=2)
            self.wait_until_bookmark("ok")
            self.play(Write(row3[3:]))
        self.clear()

        self.heading(2)
        s0 = MathTex("4x^2 - 25", "=", "(2x)^2 - 5^2", "=", "(2x + 5)(2x - 5)", font_size=fs)
        s1 = MathTex("2x^2 - 18", "=", "2(", "x^2 - 9", ")", "=", "2(x + 3)(x - 3)", font_size=fs)
        pair = VGroup(s0, s1).arrange(DOWN, buff=1.3, aligned_edge=LEFT).move_to(DOWN * 0.1)
        notes = VGroup(
            Text("4x² = (2x)²,  25 = 5²", font_size=26, color=MUTED).next_to(s0[2], DOWN, 0.25),
            Text("felles faktor først", font_size=26, color=MUTED).next_to(s1[2:5], DOWN, 0.25),
        )
        with self.voiceover(
            f"{mark('a')}Leddene trenger ikke være x og et tall. Fire x i andre er to x, i andre, og tjuefem er "
            f"fem i andre. {mark('fac')}Så fire x i andre minus tjuefem er to x pluss fem, ganger to x minus fem."
        ):
            self.wait_until_bookmark("a")
            self.play(Write(s0[0]))
            self.play(Write(s0[1:3]), FadeIn(notes[0]), run_time=1.4)
            self.wait_until_bookmark("fac")
            self.play(Write(s0[3:]), run_time=1.4)

        with self.voiceover(
            f"{mark('b')}Noen ganger er mønsteret skjult. To x i andre minus atten ligner ikke på noe, for verken "
            f"to eller atten er et kvadrattall. {mark('out')}Men sett totallet utenfor en parentes først. "
            f"{mark('in')}Da står x i andre minus ni igjen, og det har vi nettopp faktorisert. "
            f"{mark('done')}Svaret er to ganger x pluss tre, ganger x minus tre. Ikke stopp etter første steg: "
            "to ganger parentesen x i andre minus ni er ikke ferdig faktorisert."
        ):
            self.wait_until_bookmark("b")
            self.play(Write(s1[0]))
            self.wait_until_bookmark("out")
            self.play(Write(s1[1:5]), FadeIn(notes[1]), run_time=1.4)
            self.wait_until_bookmark("in")
            self.play(Indicate(s1[3], color=ACCENT))
            self.wait_until_bookmark("done")
            self.play(Write(s1[5:]), run_time=1.4)
            self.play(Create(SurroundingRectangle(s1[6], color=ACCENT, buff=0.12, corner_radius=0.06)))
        self.clear()

    # --- 3 · forkort en brøk -------------------------------------------------------------------

    def fraction(self):
        self.section(3)
        f0 = frac(["x^2 - 9"], ["x^2 - 3x"])
        f1 = frac(["(x + 3)", "(x - 3)"], ["x", "(x - 3)"])
        f2 = frac(["x + 3"], ["x"])
        eqs = [MathTex("=", font_size=50) for _ in range(2)]
        row = VGroup(f0, eqs[0], f1, eqs[1], f2).arrange(RIGHT, buff=0.45).move_to(UP * 0.4)
        num_note = Text("konjugatsetningen", font_size=24, color=MUTED).next_to(f1, UP, 0.3)
        den_note = Text("x utenfor parentes", font_size=24, color=MUTED).next_to(f1, DOWN, 0.3)
        strikes = VGroup(strike(f1[0][1]), strike(f1[2][1]))
        cond = MathTex(r"x \neq 0", r",\quad", r"x \neq 3", font_size=44, color=ACCENT).next_to(row, DOWN, 1.4)
        with self.voiceover(
            "Konjugatsetningen er ofte nøkkelen når du skal forkorte en brøk. "
            f"{mark('t')}Ta x i andre minus ni, delt på x i andre minus tre x. "
            f"{mark('num')}Telleren faktoriserer du med konjugatsetningen: x pluss tre, ganger x minus tre. "
            f"{mark('den')}I nevneren setter du x utenfor: x ganger x minus tre."
        ):
            self.wait_until_bookmark("t")
            self.play(Write(f0))
            self.wait_until_bookmark("num")
            self.play(Write(eqs[0]), Write(f1[0]), Create(f1[1]), FadeIn(num_note), run_time=1.4)
            self.wait_until_bookmark("den")
            self.play(Write(f1[2]), FadeIn(den_note), run_time=1.2)

        with self.voiceover(
            f"{mark('both')}Nå er x minus tre en faktor både oppe og nede. {mark('cut')}Den kan du stryke. "
            f"{mark('res')}Igjen står x pluss tre, delt på x. "
            f"{mark('cond')}Husk at x ikke kan være null eller tre, for da er den opprinnelige nevneren null. "
            "Og legg merke til at det er faktorer du stryker, aldri ledd. Uten konjugatsetningen hadde du ikke "
            "hatt noen faktor å stryke."
        ):
            self.wait_until_bookmark("both")
            self.play(Indicate(f1[0][1], color=ACCENT), Indicate(f1[2][1], color=ACCENT))
            self.wait_until_bookmark("cut")
            self.play(Create(strikes))
            self.wait_until_bookmark("res")
            self.play(Write(eqs[1]), Write(f2), run_time=1.2)
            self.play(Create(SurroundingRectangle(f2, color=ACCENT, buff=0.15, corner_radius=0.06)))
            self.wait_until_bookmark("cond")
            self.play(Write(cond))
        self.clear()

    # --- 4 · vanlige feil -------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong1 = MathTex(r"x^2 + 9 = (x + 3)(x - 3)", font_size=52, color=RED)
        check = MathTex(r"x = 0:", r"\quad 0^2 + 9 = 9", r"\quad \text{men} \quad", r"(0 + 3)(0 - 3) = -9",
                        font_size=42, color=MUTED)
        check[3].set_color(RED)
        right1 = MathTex(r"x^2", r"-", r"9 = (x + 3)(x - 3)", font_size=52, color=GREEN)
        why = MathTex(r"x^2 + 9 \geq 9", r"\quad \Rightarrow \quad", r"\text{ingen nullpunkter}", font_size=40, color=MUTED)
        rows = VGroup(wrong1, check, right1, why).arrange(DOWN, buff=0.6).shift(DOWN * 0.3)
        for r in rows:
            fit(r, config.frame_width - 1.5)
        with self.voiceover(
            "Den vanligste feilen er å bruke konjugatsetningen på en sum av kvadrater. "
            f"{mark('wrong')}x i andre pluss ni er ikke x pluss tre, ganger x minus tre. "
            f"{mark('check')}Sjekk med x lik null. Venstre side blir ni, men høyre side blir tre ganger minus tre, "
            f"altså minus ni. {mark('right')}Konjugatsetningen gir x i andre minus ni. Det må være minus mellom "
            f"kvadratene. {mark('why')}x i andre pluss ni er aldri mindre enn ni, så det blir aldri null. "
            "Da kan det heller ikke faktoriseres slik."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong1))
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=2)
            self.play(Create(Cross(wrong1, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right1))
            self.play(Create(SurroundingRectangle(right1, color=GREEN, buff=0.15)), Indicate(right1[1], color=GREEN))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why, shift=UP * 0.15))
        self.clear()

        self.heading(4)
        wrong2 = MathTex(r"(x - 3)^2 = x^2 - 9", font_size=52, color=RED)
        check2 = MathTex(r"x = 0:", r"\quad (0 - 3)^2 = 9", r"\quad \text{men} \quad", r"0^2 - 9 = -9",
                         font_size=42, color=MUTED)
        check2[3].set_color(RED)
        right2 = MathTex(r"(x - 3)^2 = x^2", r"- 6x", r"+ 9", font_size=52, color=GREEN)
        right3 = MathTex(r"(x + 3)(x - 3) = x^2 - 9", font_size=52, color=GREEN)
        rows = VGroup(wrong2, check2, right2, right3).arrange(DOWN, buff=0.6).shift(DOWN * 0.3)
        with self.voiceover(
            "Den andre feilen er å blande konjugatsetningen med andre kvadratsetning. "
            f"{mark('wrong')}x minus tre i andre er ikke x i andre minus ni. "
            f"{mark('check')}Sett inn null. Venstre side blir minus tre i andre, altså ni. Høyre side blir minus ni. "
            f"{mark('right')}x minus tre i andre er x minus tre, ganger x minus tre. Da forsvinner ikke midtleddet, "
            f"og du får x i andre minus seks x pluss ni. {mark('conj')}Midtleddene forsvinner bare når fortegnene "
            "er ulike: x pluss tre, ganger x minus tre, er x i andre minus ni."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.wait_until_bookmark("check")
            self.play(Write(check2), run_time=2)
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Indicate(right2[1], color=GREEN))
            self.wait_until_bookmark("conj")
            self.play(Write(right3))
            self.play(Create(SurroundingRectangle(VGroup(right2, right3), color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave ----------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2024 · Del 1 · Oppgave 3", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        text = fit(
            Text("Sett opp en matematisk identitet med utgangspunkt i arealet av det grønne området.", font_size=28),
            11.4,
        )
        fig = exam_figure(3.0, np.array([-1.5, 0, 0]))
        task = VGroup(text, fig).arrange(DOWN, buff=0.45)
        frame = SurroundingRectangle(task, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.35)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2024, del én, uten hjelpemidler. "
            f"{mark('task')}Sett opp en matematisk identitet med utgangspunkt i arealet av det grønne området. "
            f"{mark('fig')}Figuren er et kvadrat med side a. Hjørnet nede til høyre er et hvitt kvadrat med side b. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(text), run_time=2)
            self.wait_until_bookmark("fig")
            self.play(FadeIn(fig), run_time=1.2)
        self.wait(1)
        self.clear()

        self.heading(5)
        fig = exam_figure(3.6, np.array([-5.6, 2.0, 0]))
        left, top_right, hole, labels = fig
        self.play(FadeIn(fig))
        fs = 44
        r1 = MathTex(r"\text{Areal} =", "a^2", "-", "b^2", font_size=fs)
        r2 = MathTex(r"\text{Areal} =", "a(a - b)", "+", "b(a - b)", font_size=fs)
        r3 = MathTex("=", "(a + b)(a - b)", font_size=fs)
        sol = self.stack(r2, r3, buff=0.3)
        sol_head = VGroup(
            Text("Måte 1: hele kvadratet minus det hvite", font_size=24, color=MUTED),
            Text("Måte 2: summen av de grønne rektanglene", font_size=24, color=MUTED),
        )
        VGroup(sol_head[0], r1, sol_head[1], sol).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        sol_head[1].shift(DOWN * 0.45)
        sol.shift(DOWN * 0.45)
        VGroup(sol_head, r1, sol).move_to(RIGHT * 3.2 + UP * 1.1)
        whole = Square(3.6, stroke_color=ACCENT, stroke_width=7).move_to(VGroup(left, top_right, hole))
        hole_mark = SurroundingRectangle(hole, color=ACCENT, buff=0, stroke_width=7)
        with self.voiceover(
            "Ideen er å regne ut det grønne arealet på to måter. "
            f"{mark('whole')}Først: hele kvadratet har side a, og arealet a i andre. "
            f"{mark('hole')}Det hvite hjørnet er et kvadrat med side b, og har arealet b i andre. "
            f"{mark('r1')}Det grønne er det som er igjen: a i andre minus b i andre."
        ):
            self.play(FadeIn(sol_head[0]))
            self.wait_until_bookmark("whole")
            self.play(Create(whole))
            self.play(Write(r1[0]), Write(r1[1]))
            self.wait_until_bookmark("hole")
            self.play(ReplacementTransform(whole, hole_mark))
            self.wait_until_bookmark("r1")
            self.play(Write(r1[2:]))
            self.play(FadeOut(hole_mark))

        left_mark = SurroundingRectangle(left, color=ACCENT, buff=0, stroke_width=7)
        tr_mark = SurroundingRectangle(top_right, color=ACCENT, buff=0, stroke_width=7)
        in_left = MathTex("a(a - b)", font_size=34).move_to(left)
        in_tr = fit(MathTex("b(a - b)", font_size=30), top_right.width - 0.2).move_to(top_right)
        with self.voiceover(
            f"{mark('m2')}Så som summen av de to grønne rektanglene. {mark('left')}Det venstre er a minus b bredt "
            "og a høyt, så arealet er a ganger a minus b. "
            f"{mark('tr')}Det høyre er b bredt og a minus b høyt, altså b ganger a minus b. "
            f"{mark('r3')}Begge leddene har faktoren a minus b. Setter du den utenfor, står a pluss b igjen i den "
            "andre parentesen."
        ):
            self.wait_until_bookmark("m2")
            self.play(FadeIn(sol_head[1]), Write(r2[0]))
            self.wait_until_bookmark("left")
            self.play(Create(left_mark), FadeIn(in_left))
            self.play(Write(r2[1]))
            self.wait_until_bookmark("tr")
            self.play(ReplacementTransform(left_mark, tr_mark), FadeIn(in_tr))
            self.play(Write(r2[2:]))
            self.play(FadeOut(tr_mark))
            self.wait_until_bookmark("r3")
            self.play(Indicate(r2[1][1:], color=ACCENT), Indicate(r2[3][1:], color=ACCENT), run_time=1.2)
            self.play(Write(r3), run_time=1.4)

        final = MathTex("a^2 - b^2", "=", "(a + b)(a - b)", font_size=56).next_to(sol, DOWN, 0.9)
        final.align_to(VGroup(r1, sol), LEFT).shift(RIGHT * 0.2)
        final_box = SurroundingRectangle(final, color=ACCENT, buff=0.2, corner_radius=0.08,
                                         fill_color=FILL, fill_opacity=0.25)
        name = Text("konjugatsetningen", font_size=26, color=ACCENT).next_to(final_box, DOWN, 0.2)
        with self.voiceover(
            f"{mark('final')}Det er det samme arealet, så de to uttrykkene er like: a i andre minus b i andre er lik "
            f"a pluss b, ganger a minus b. {mark('name')}Det er identiteten oppgaven spør etter, og det er "
            "konjugatsetningen. Skriv gjerne det til slutt i svaret ditt."
        ):
            self.wait_until_bookmark("final")
            self.play(FadeIn(final_box), Write(final), run_time=2)
            self.wait_until_bookmark("name")
            self.play(FadeIn(name, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -------------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(*RULE, font_size=64).shift(UP * 1.5)
        box_ = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Gange ut: midtleddene opphever hverandre", font_size=28),
            Text("2. Faktorisere: to kvadrater med minus mellom", font_size=28),
            Text("3. Felles faktor? Sett den utenfor først", font_size=28),
            Text("4. En sum som x² + 9 kan ikke faktoriseres slik", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box_, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: a pluss b, ganger a minus b, er a i andre minus b i andre. Ganger du ut, opphever "
            "midtleddene hverandre. Baklengs faktoriserer du en differanse av to kvadrater: se etter to kvadrater "
            "med minus mellom. Sett en felles faktor utenfor først, og husk at en sum av kvadrater, som x i andre "
            f"pluss ni, ikke kan faktoriseres slik. {mark('more')}Vil du øve mer, finner du oppgaver med hint og "
            "løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box_), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
