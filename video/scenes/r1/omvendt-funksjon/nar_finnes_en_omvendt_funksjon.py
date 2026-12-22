"""Når finnes en omvendt funksjon · Matematikk R1 · Omvendte funksjoner · Omvendt funksjon.

Content: server/knowledge_base/r1/omvendte-funksjoner/omvendt-funksjon.md, rule «Når finnes en omvendt funksjon»,
and the key point on restricting the domain (x² on [0, →⟩).
Exam task: Eksamen R1 vår 2025 (REA3056, LK20), del 2, oppgave 2a, Utdanningsdirektoratet, PDF page 15
(bokmål). The task text is copied word for word.
The solutions are our own. Every number on screen was checked with sympy:
x² has f(−2) = f(2) = 4, f(1) = 1 and f(−1) = f(1) = 1; it is strictly increasing on [0, →⟩ (inverse √x)
and strictly decreasing on ⟨←, 0] (inverse −√x); √(x²) = |x|, so √((−2)²) = 2 ≠ −2; f'(x) = 2x is 0 only at
x = 0, and f(3) = 9. x³ + x has f'(x) = 3x² + 1 ≥ 1 > 0, so it is strictly increasing; x³ + x − c has
discriminant −27c² − 4 < 0, so every horizontal line meets the graph once (y = −3 at x ≈ −1,213, y = 5 at
x ≈ 1,516). The exam's f(x) = x³/3 − 2x² − 1: f'(x) = x² − 4x = x(x − 4), zero at 0 and 4, f'(−1) = 5,
f'(2) = −4, f'(5) = 5; f is strictly decreasing on [0, 4] (f' < 0 inside, 0 only at the ends) and not on
[0, 9/2] or [−1/2, 4]; f(0) = −1, f(4) = −35/3, f(6) = −1, and f(x) = −1 only at x = 0 and x = 6.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/r1/omvendt-funksjon/nar_finnes_en_omvendt_funksjon.py NarFinnesOmvendtFunksjon preview
With voice:            ./render.sh scenes/r1/omvendt-funksjon/nar_finnes_en_omvendt_funksjon.py NarFinnesOmvendtFunksjon
Final:                 ./render.sh scenes/r1/omvendt-funksjon/nar_finnes_en_omvendt_funksjon.py NarFinnesOmvendtFunksjon final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Når har en funksjon en omvendt funksjon? | R1 matematikk"
# The rule as the KB writes it.
RULE = r"x_1 \neq x_2 \;\Rightarrow\; f(x_1) \neq f(x_2)"
TOPIC_URL = "enkellaering.no/pensum/r1/omvendte-funksjoner/omvendt-funksjon"
AGENDA = [
    "Hva sier regelen?",
    "Testen med vannrette linjer",
    "Begrens definisjonsmengden",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Exam layout: the graph on the left with its fortegnslinje under it, on the same x-scale;
# the algebra in a column on the right.
GRAPH_CENTER = LEFT * 2.6 + UP * 1.0
LABEL_X = -5.55  # right edge of the fortegnslinje name, just left of the graph
NUM_Y = -1.3  # the x-values of the zeros, above the fortegnslinje
ROW_Y = -1.85
RIGHT_X = 3.9  # centre of the right-hand column
# x³ + x stays inside −3 ≤ y ≤ 5 for −1,213 ≤ x ≤ 1,516.
CUBIC_LO, CUBIC_HI = -1.213, 1.516


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def square(x: float) -> float:
    return x**2


def cubic(x: float) -> float:
    return x**3 + x


def exam_f(x: float) -> float:
    return x**3 / 3 - 2 * x**2 - 1


def square_hits(c: float) -> list[float]:
    """Where y = c meets y = x²."""
    if c < 0:
        return []
    return [0.0] if c == 0 else [-np.sqrt(c), np.sqrt(c)]


def cubic_hit(c: float) -> float:
    """The one x with x³ + x = c: x³ + x is strictly increasing."""
    roots = np.roots([1, 0, 1, -c])
    return float(roots[np.argmin(abs(roots.imag))].real)


def mirror_axes(lo: float, hi: float, length: float, x_numbers: list[int], y_numbers: list[int]) -> Axes:
    """Equal scales on both axes, so y = x is at 45° and turning the picture over it is a true reflection."""
    axes = Axes(x_range=[lo, hi, 1], y_range=[lo, hi, 1], x_length=length, y_length=length,
                axis_config={"color": AXIS})
    axes.x_axis.add_numbers(x_numbers, font_size=22)
    axes.y_axis.add_numbers(y_numbers, font_size=22)
    return axes


def mirror_line(axes: Axes, lo: float, hi: float) -> DashedLine:
    return DashedLine(axes.c2p(lo, lo), axes.c2p(hi, hi), color=MUTED, stroke_width=3, dash_length=0.12)


def flip(mob: Mobject, axes: Axes, **kwargs) -> Animation:
    """Reflect in y = x by turning the picture over around that line."""
    return Rotate(mob, PI, axis=np.array([1.0, 1.0, 0.0]) / np.sqrt(2), about_point=axes.c2p(0, 0), **kwargs)


def level_line(axes: Axes, y: float, color=ACCENT) -> Line:
    """A horizontal line across the whole of the axes."""
    lo, hi = axes.x_range[:2]
    return Line(axes.c2p(lo, y), axes.c2p(hi, y), color=color, stroke_width=4)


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
        Text(w, font_size=24, color=ACCENT if w == "avtar" else MUTED).move_to([(a + b) / 2, y, 0])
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


class NarFinnesOmvendtFunksjon(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.the_rule()
        self.line_test()
        self.restrict()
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

    def rule_card(self, font_size: float) -> VGroup:
        rule = MathTex(RULE, font_size=font_size)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rule)

    # --- intro: y = 4 meets x² twice; keep x ≥ 0 and it meets once; then the agenda ---------------

    def intro(self):
        axes = Axes(x_range=[-3, 3, 1], y_range=[-1, 5, 1], x_length=5.6, y_length=5.0,
                    axis_config={"color": AXIS}).move_to(LEFT * 3.6 + DOWN * 0.35)
        axes.x_axis.add_numbers([-2, -1, 1, 2], font_size=22)
        axes.y_axis.add_numbers([1, 2, 3], font_size=22)  # not 4: the level line crosses the axis there
        left = axes.plot(square, x_range=[-2.2, 0, 0.01], color=FG, stroke_width=5)
        right_branch = axes.plot(square, x_range=[0, 2.2, 0.01], color=FG, stroke_width=5)
        label = MathTex(r"f(x) = x^2", font_size=34).move_to(axes.c2p(-2.1, 1.0))
        label_cut = MathTex(r"f(x) = x^2,\ x \geq 0", font_size=34).move_to(label, aligned_edge=LEFT)
        line = level_line(axes, 4)
        line_lab = MathTex("y = 4", font_size=30, color=ACCENT).next_to(axes.c2p(3, 4), DOWN, 0.12).shift(LEFT * 0.4)
        dots = VGroup(*(Dot(axes.c2p(x, 4), radius=0.09, color=ACCENT) for x in (-2, 2)))
        pts = VGroup(
            MathTex(r"(-2,\ 4)", font_size=28, color=ACCENT).next_to(dots[0], UP, 0.15).shift(RIGHT * 0.6),
            MathTex(r"(2,\ 4)", font_size=28, color=ACCENT).next_to(dots[1], UP, 0.15).shift(LEFT * 0.6),
        )
        question = MathTex(r"4 \;\rightarrow\; -2 \text{ eller } 2\,?", font_size=36, color=RED)
        question.next_to(axes, DOWN, 0.2)  # under the axes: inside the cup it would cross the y-axis

        title = fit(Text("Når finnes en\nomvendt funksjon?", font_size=52, weight=BOLD, line_spacing=0.9), 6.3)
        sub = Text("Matematikk R1 · Omvendte funksjoner", font_size=26, color=MUTED)
        card = self.rule_card(44)
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, left, right_branch, label, right, brand)

        with self.voiceover(
            "Funksjonen f av x lik x i andre sender både minus to og to til fire. "
            f"{mark('line')}Den vannrette linja y lik fire treffer grafen to ganger. "
            f"{mark('back')}Går du baklengs fra fire, vet du ikke om du skal til minus to eller til to. "
            "Derfor har x i andre ingen omvendt funksjon på hele tallinja. "
            f"{mark('cut')}Men tar du bare med x-verdier som er null eller større, treffer linja grafen bare én gang. "
            f"{mark('rule')}Da finnes det en omvendt funksjon. Regelen er: to ulike x-verdier skal aldri gi samme "
            "funksjonsverdi."
        ):
            self.play(Indicate(VGroup(left, right_branch), color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(line_lab))
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4), FadeIn(pts))
            self.wait_until_bookmark("back")
            self.play(FadeIn(question, shift=UP * 0.1))
            self.wait_until_bookmark("cut")
            self.play(FadeOut(question), FadeOut(dots[0]), FadeOut(pts[0]), left.animate.set_stroke(opacity=0.2),
                      Transform(label, label_cut))
            self.play(Indicate(dots[1], color=ACCENT, scale_factor=1.6))
            self.wait_until_bookmark("rule")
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
            f"I denne videoen ser vi først {mark('r1')}hva regelen sier. {mark('r2')}Så lærer du en rask test med "
            f"vannrette linjer, {mark('r3')}og hvordan du begrenser definisjonsmengden når funksjonen både stiger og "
            f"synker. {mark('r4')}Vi går gjennom vanlige feil, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, left, right_branch, label, line, line_lab, dots[1], pts[1], brand)),
                right.animate.move_to(LEFT * 3.5),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier regelen -------------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        # Arrow diagram for x²: -2 and 2 both go to 4.
        xs = VGroup(*(MathTex(t, font_size=52) for t in ("-2", "2", "1"))).arrange(DOWN, buff=0.75)
        xs.move_to(LEFT * 5.0 + DOWN * 0.5)
        ys = VGroup(MathTex("4", font_size=52), MathTex("1", font_size=52))
        ys[0].move_to([-1.6, (xs[0].get_y() + xs[1].get_y()) / 2, 0])
        ys[1].move_to([-1.6, xs[2].get_y(), 0])
        ovals = VGroup(*(Ellipse(width=1.7, height=xs.height + 1.3, color=AXIS, stroke_width=3).move_to([x, xs.get_y(), 0])
                         for x in (xs.get_x(), -1.6)))
        heads = VGroup(MathTex("x", font_size=40, color=MUTED).next_to(ovals[0], UP, 0.15),
                       MathTex("y", font_size=40, color=MUTED).next_to(ovals[1], UP, 0.15))
        fx = MathTex(r"f(x) = x^2", font_size=42).move_to([-3.3, heads.get_y() + 0.75, 0])

        def arrow(a: Mobject, b: Mobject, color=FG) -> Arrow:
            return Arrow(a.get_right(), b.get_left(), buff=0.25, color=color, stroke_width=4,
                         max_tip_length_to_length_ratio=0.12)

        f_arrows = VGroup(arrow(xs[0], ys[0]), arrow(xs[1], ys[0]), arrow(xs[2], ys[1]))
        f_name = MathTex("f", font_size=36).move_to([-3.3, ovals.get_top()[1] - 0.15, 0])
        g_arrows = VGroup(*(Arrow(ys[0].get_left(), x.get_right(), buff=0.25, color=RED, stroke_width=4,
                                  max_tip_length_to_length_ratio=0.12) for x in xs[:2]))
        what = VGroup(
            Text("g går baklengs:", font_size=28, color=MUTED),
            MathTex(r"f(x) = y \;\Leftrightarrow\; g(y) = x", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        same = MathTex(r"f(-2) = f(2) = 4", font_size=44)
        bad = MathTex(r"g(4) = -2 \text{ eller } 2\ ?", font_size=44, color=RED)
        one = Text("En funksjon gir bare én verdi", font_size=28, color=RED)
        col = VGroup(what, same, VGroup(bad, one).arrange(DOWN, aligned_edge=LEFT, buff=0.2)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.55).move_to(RIGHT * 3.6 + DOWN * 0.2)
        with self.voiceover(
            "En omvendt funksjon g går baklengs. Sender f tallet x til y, sender g tallet y tilbake til x. "
            f"{mark('map')}Ta x i andre igjen. f sender én til én, {mark('two')}og både minus to og to til fire. "
            f"{mark('back')}Skal g gå baklengs fra fire, må den velge mellom minus to og to. "
            f"{mark('no')}Men en funksjon kan bare gi én verdi. Derfor finnes det ingen omvendt funksjon her."
        ):
            self.play(FadeIn(what), FadeIn(fx), Create(ovals), FadeIn(heads), FadeIn(xs), FadeIn(ys), run_time=1.2)
            self.wait_until_bookmark("map")
            self.play(GrowArrow(f_arrows[2]), FadeIn(f_name))
            self.wait_until_bookmark("two")
            self.play(GrowArrow(f_arrows[0]), GrowArrow(f_arrows[1]), Write(same))
            self.wait_until_bookmark("back")
            self.play(f_arrows[:2].animate.set_opacity(0.2))
            self.play(GrowArrow(g_arrows[0]), GrowArrow(g_arrows[1]), Write(bad))
            self.wait_until_bookmark("no")
            self.play(FadeIn(one, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

        self.heading(1)
        rule = MathTex(RULE, font_size=68).move_to(UP * 1.4)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1)
        words = Text("To ulike x-verdier gir aldri samme funksjonsverdi", font_size=30).next_to(box, DOWN, 0.4)
        name = VGroup(Text("Da er f", font_size=30), Text("én-entydig", font_size=30, color=ACCENT, weight=BOLD),
                      Text(", og g finnes", font_size=30)).arrange(RIGHT, buff=0.15)
        name[2].shift(LEFT * 0.1)  # the comma hugs the word
        name.next_to(words, DOWN, 0.35)
        mono = VGroup(
            Text("Strengt voksende eller strengt avtakende", font_size=30),
            MathTex(r"\Rightarrow", font_size=44),
            Text("én-entydig", font_size=30, color=ACCENT, weight=BOLD),
        ).arrange(RIGHT, buff=0.3)
        mono_box = SurroundingRectangle(mono, color=LINE, buff=0.25, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(mono_box, mono).next_to(name, DOWN, 0.7)
        with self.voiceover(
            f"{mark('rule')}Regelen er derfor slik: er x én forskjellig fra x to, så er f av x én forskjellig fra "
            f"f av x to. {mark('words')}To ulike x-verdier gir aldri samme funksjonsverdi. {mark('name')}Vi sier at "
            "f er én-entydig. Da kommer hver y-verdi fra nøyaktig én x, og g vet alltid hvor den skal. "
            f"{mark('mono')}Det enkleste er å vise at f er strengt voksende eller strengt avtakende. Da kommer "
            "grafen aldri tilbake til samme høyde."
        ):
            self.wait_until_bookmark("rule")
            self.play(Write(rule), run_time=2)
            self.play(Create(box))
            self.wait_until_bookmark("words")
            self.play(FadeIn(words, shift=UP * 0.1))
            self.wait_until_bookmark("name")
            self.play(FadeIn(name, shift=UP * 0.1))
            self.wait_until_bookmark("mono")
            self.play(FadeIn(mono_box), FadeIn(mono, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 2 · testen med vannrette linjer ---------------------------------------------------------

    def line_test(self):
        self.section(2)
        axes = []
        for center in (LEFT * 3.5 + DOWN * 0.2, RIGHT * 3.5 + DOWN * 0.2):
            ax = Axes(x_range=[-2.5, 2.5, 1], y_range=[-3, 5, 1], x_length=4.8, y_length=3.9,
                      axis_config={"color": AXIS}).move_to(center)
            ax.x_axis.add_numbers([-2, -1, 1, 2], font_size=20)
            axes.append(ax)
        ax_l, ax_r = axes
        sq = ax_l.plot(square, x_range=[-2.2, 2.2, 0.01], color=FG, stroke_width=5)
        cu = ax_r.plot(cubic, x_range=[CUBIC_LO, CUBIC_HI, 0.01], color=FG, stroke_width=5)
        lab_l = MathTex(r"f(x) = x^2", font_size=38).next_to(ax_l, UP, 0.25)
        lab_r = MathTex(r"f(x) = x^3 + x", font_size=38).next_to(ax_r, UP, 0.25)

        c = ValueTracker(-2.5)
        hit_words = {0: ("0 treff", MUTED), 1: ("1 treff", GREEN), 2: ("2 treff", RED)}
        hit_text = {n: Text(w, font_size=30, color=col, weight=BOLD) for n, (w, col) in hit_words.items()}
        count_y = ax_l.get_bottom()[1] - 0.45
        line_l = always_redraw(lambda: level_line(ax_l, c.get_value()))
        line_r = always_redraw(lambda: level_line(ax_r, c.get_value()))
        dots_l = always_redraw(lambda: VGroup(*(Dot(ax_l.c2p(x, c.get_value()), radius=0.09, color=ACCENT)
                                                 for x in square_hits(c.get_value()))))
        dot_r = always_redraw(lambda: Dot(ax_r.c2p(cubic_hit(c.get_value()), c.get_value()), radius=0.09, color=ACCENT))
        count_l = always_redraw(lambda: hit_text[len(square_hits(c.get_value()))].copy().move_to([ax_l.get_x(), count_y, 0]))
        count_r = always_redraw(lambda: hit_text[1].copy().move_to([ax_r.get_x(), count_y, 0]))
        test = Text("Hver vannrett linje treffer grafen høyst én gang  ⇒  f har en omvendt funksjon",
                    font_size=26, color=ACCENT)
        fit(test, config.frame_width - 1.2).move_to(DOWN * 3.45)
        with self.voiceover(
            "På grafen er dette lett å se. "
            f"{mark('sweep')}Tegn vannrette linjer, og tell hvor mange ganger hver av dem treffer grafen. "
            f"{mark('left')}Til venstre er x i andre. Så snart linja er over null, treffer den grafen to ganger. "
            f"{mark('right')}Til høyre er x i tredje pluss x. Uansett hvor linja ligger, treffer den grafen nøyaktig "
            f"én gang. {mark('test')}Det er testen: treffer hver vannrett linje grafen høyst én gang, har f en "
            "omvendt funksjon."
        ):
            self.play(Create(ax_l), Create(ax_r), Create(sq), Create(cu), FadeIn(lab_l), FadeIn(lab_r), run_time=1.5)
            self.wait_until_bookmark("sweep")
            self.add(line_l, line_r, dots_l, dot_r, count_l, count_r)
            self.play(c.animate.set_value(4.5), run_time=5, rate_func=linear)
            self.wait_until_bookmark("left")
            self.play(c.animate.set_value(2), run_time=1.5)
            self.play(Indicate(count_l, color=RED, scale_factor=1.15))
            self.wait_until_bookmark("right")
            self.play(c.animate.set_value(-2.5), run_time=3)
            self.play(c.animate.set_value(1), run_time=1.5)
            self.wait_until_bookmark("test")
            self.play(FadeIn(test, shift=UP * 0.1))
        for m in (line_l, line_r, dots_l, dot_r, count_l, count_r):
            m.clear_updaters()
        self.wait(0.5)

        # Second screen: the cubic moves left, and the derivative proves it for every x.
        f_lab = MathTex(r"f(x) = x^3 + x", font_size=44)
        d1 = MathTex(r"f'(x) = 3x^2 + 1", font_size=44)
        d2 = MathTex(r"x^2 \geq 0 \;\Rightarrow\; f'(x) \geq 1 > 0", font_size=44)
        d3 = Text("f er strengt voksende", font_size=30)
        d4 = Text("f har en omvendt funksjon g", font_size=30, color=ACCENT)
        d4_box = SurroundingRectangle(d4, color=ACCENT, buff=0.18, corner_radius=0.08)
        note = Text("Du trenger ikke noe uttrykk for g", font_size=26, color=MUTED)
        col = VGroup(f_lab, d1, d2, d3, VGroup(d4_box, d4), note).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        fit(col, 6.2).move_to(RIGHT * 3.5 + DOWN * 0.2)
        with self.voiceover(
            f"{mark('f')}Men en graf viser bare en bit av funksjonen. Med derivasjon viser du det for alle x. "
            f"{mark('d')}f derivert av x er tre x i andre pluss én. {mark('pos')}x i andre er aldri negativ, "
            f"så f derivert er alltid minst én. {mark('mono')}Altså er f strengt voksende, {mark('inv')}og da har f "
            f"en omvendt funksjon g. {mark('note')}Du trenger ikke noe uttrykk for g. Likningen x i tredje pluss x "
            "lik y er vanskelig å løse, men det holder å vise at f er strengt voksende."
        ):
            self.play(
                FadeOut(VGroup(ax_l, sq, lab_l, line_l, line_r, dots_l, dot_r, count_l, count_r, test)),
                VGroup(ax_r, cu).animate.move_to(LEFT * 3.5 + DOWN * 0.2),
                FadeOut(lab_r),
            )
            self.play(Write(f_lab))
            self.wait_until_bookmark("d")
            self.play(Write(d1))
            self.wait_until_bookmark("pos")
            self.play(Write(d2))
            self.wait_until_bookmark("mono")
            self.play(FadeIn(d3, shift=UP * 0.1), Indicate(cu, color=ACCENT, scale_factor=1.03))
            self.wait_until_bookmark("inv")
            self.play(FadeIn(d4), Create(d4_box))
            self.wait_until_bookmark("note")
            self.play(FadeIn(note, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 3 · begrens definisjonsmengden ----------------------------------------------------------

    def restrict(self):
        self.section(3)
        lo, hi = -2.5, 4.5
        axes = mirror_axes(lo, hi, 5.6, [-2, -1, 1, 2, 3, 4], [2, 3, 4]).move_to(LEFT * 3.4 + DOWN * 0.45)
        # x² stays inside y ≤ 4,5 for |x| ≤ 2,121.
        left = axes.plot(square, x_range=[-2.121, 0, 0.01], color=FG, stroke_width=5)
        right_branch = axes.plot(square, x_range=[0, 2.121, 0.01], color=FG, stroke_width=5)
        f_lab = MathTex("f", font_size=40).next_to(axes.c2p(2.121, 4.5), RIGHT, 0.15)
        line = level_line(axes, 1)
        line_lab = MathTex("y = 1", font_size=28, color=ACCENT).next_to(axes.c2p(hi, 1), UP, 0.1).shift(LEFT * 0.4)
        dots = VGroup(*(Dot(axes.c2p(x, 1), radius=0.09, color=ACCENT) for x in (-1, 1)))
        diag = mirror_line(axes, lo, hi)
        diag_lab = MathTex("y = x", font_size=30, color=MUTED).move_to(axes.c2p(3.6, 4.2))
        g = right_branch.copy()
        g_lab = MathTex(r"\sqrt{x}", font_size=36, color=ACCENT).next_to(axes.c2p(4.5, 2.121), UP, 0.15)
        g2 = left.copy()
        g2_lab = MathTex(r"-\sqrt{x}", font_size=36, color=ACCENT).next_to(axes.c2p(4.5, -2.121), UP, 0.15)

        t1 = MathTex(r"f(x) = x^2", font_size=46)
        t2 = MathTex(r"f(-1) = f(1) = 1", font_size=42)
        t3 = MathTex(r"D_f = [0, \to\rangle \;\Rightarrow\; g(x) = \sqrt{x}", font_size=42)
        t4 = MathTex(r"D_f = \langle \leftarrow, 0] \;\Rightarrow\; g(x) = -\sqrt{x}", font_size=42)
        t5 = Text("Del opp i topp- og bunnpunktene", font_size=28, color=ACCENT)
        t5_box = SurroundingRectangle(t5, color=ACCENT, buff=0.2, corner_radius=0.08)
        col = VGroup(t1, t2, t3, t4, VGroup(t5_box, t5)).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        fit(col, 6.0).move_to(RIGHT * 3.6 + DOWN * 0.3)
        with self.voiceover(
            "Hva gjør du med en funksjon som både synker og stiger, som x i andre? "
            f"{mark('line')}Linja y lik én treffer grafen i minus én og i én, så på hele tallinja finnes ingen "
            f"omvendt funksjon. {mark('cut')}Men du kan begrense definisjonsmengden. Ta bare med x-verdier som er null "
            f"eller større. Der er x i andre strengt voksende, {mark('once')}og linja treffer grafen bare én gang. "
            f"{mark('flip')}Speiler du denne delen om linja y lik x, får du grafen til den omvendte funksjonen: "
            "kvadratroten av x."
        ):
            self.play(Create(axes), Create(left), Create(right_branch), FadeIn(f_lab), Write(t1), run_time=1.5)
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(line_lab))
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4), Write(t2))
            self.wait_until_bookmark("cut")
            self.play(left.animate.set_stroke(opacity=0.2), FadeOut(dots[0]))
            self.wait_until_bookmark("once")
            self.play(Indicate(dots[1], color=ACCENT, scale_factor=1.6))
            self.wait_until_bookmark("flip")
            self.play(FadeOut(line), FadeOut(line_lab), FadeOut(dots[1]), Create(diag), FadeIn(diag_lab))
            self.play(flip(g, axes), run_time=1.8)
            self.play(g.animate.set_color(ACCENT), FadeIn(g_lab), Write(t3))
        with self.voiceover(
            f"{mark('left')}Du kunne også valgt den venstre delen, der x er null eller mindre. Der er x i andre "
            f"strengt avtakende, {mark('flip')}og den omvendte funksjonen er minus kvadratroten av x. "
            f"{mark('cut')}Det viktige er å dele opp der grafen snur, altså i topp- og bunnpunktene. Mellom dem er "
            "funksjonen strengt voksende eller strengt avtakende."
        ):
            self.wait_until_bookmark("left")
            self.play(left.animate.set_stroke(opacity=1), right_branch.animate.set_stroke(opacity=0.2),
                      g.animate.set_stroke(opacity=0.3), g_lab.animate.set_opacity(0.3))
            self.wait_until_bookmark("flip")
            self.play(flip(g2, axes), run_time=1.8)
            self.play(g2.animate.set_color(ACCENT), FadeIn(g2_lab), Write(t4))
            self.wait_until_bookmark("cut")
            self.play(FadeIn(t5), Create(t5_box))
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        claim = VGroup(Text("«", font_size=34, color=RED), MathTex(r"\sqrt{x}", font_size=48, color=RED),
                       Text("er den omvendte funksjonen til", font_size=34, color=RED),
                       MathTex(r"x^2", font_size=48, color=RED), Text("»", font_size=34, color=RED)
                       ).arrange(RIGHT, buff=0.15)
        chain = MathTex(r"-2", r"\xrightarrow{\;f\;}", r"4", r"\xrightarrow{\;g\;}", r"2", font_size=80)
        comp = MathTex(r"g\big(f(-2)\big) = \sqrt{(-2)^2} = \sqrt{4} = 2 \neq -2", font_size=44, color=RED)
        back = Text("Du kom ikke tilbake dit du startet", font_size=28, color=RED)
        right = MathTex(r"\sqrt{x} \text{ er omvendt til } x^2 \text{ bare for } x \geq 0", font_size=46, color=GREEN)
        VGroup(claim, chain, VGroup(comp, back).arrange(DOWN, buff=0.2), right).arrange(DOWN, buff=0.6).move_to(DOWN * 0.3)
        with self.voiceover(
            "Den første feilen er å tro at alle funksjoner har en omvendt funksjon. "
            "Mange sier for eksempel at kvadratroten av x er den omvendte funksjonen til x i andre. "
            f"{mark('test')}Test det: start i minus to. f sender minus to til fire, {mark('g')}og kvadratroten av "
            f"fire er to, ikke minus to. {mark('x')}Du kom ikke tilbake dit du startet. {mark('right')}Kvadratroten "
            "er bare den omvendte funksjonen til x i andre når x er null eller større."
        ):
            self.play(FadeIn(claim))
            self.wait_until_bookmark("test")
            self.play(Write(chain[:3]))
            self.wait_until_bookmark("g")
            self.play(Write(chain[3:]))
            self.play(Write(comp))
            self.wait_until_bookmark("x")
            self.play(Create(Cross(claim, stroke_color=RED, stroke_width=5)), FadeIn(back))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.wait(0.5)
        self.clear()

        self.heading(4)
        axes = Axes(x_range=[-1.5, 3.5, 1], y_range=[0, 9.5, 2], x_length=5.4, y_length=4.4,
                    axis_config={"color": AXIS}).move_to(LEFT * 3.5 + DOWN * 0.5)
        axes.x_axis.add_numbers([-1, 1, 2, 3], font_size=22)
        axes.y_axis.add_numbers([2, 4, 6, 8], font_size=22)
        graph = axes.plot(square, x_range=[-1, 3, 0.01], color=FG, stroke_width=5)
        ends = VGroup(*(Dot(axes.c2p(x, x**2), radius=0.08, color=FG) for x in (-1, 3)))
        f_lab = MathTex("f", font_size=38).next_to(axes.c2p(3, 9), RIGHT, 0.15)
        bottom = Dot(axes.c2p(0, 0), radius=0.1, color=ACCENT)
        bottom_lab = Text("bunnpunkt", font_size=24, color=ACCENT).next_to(bottom, DOWN, 0.45)  # between the numbers ±1
        line = level_line(axes, 1, RED)
        dots = VGroup(*(Dot(axes.c2p(x, 1), radius=0.09, color=RED) for x in (-1, 1)))
        task = MathTex(r"f(x) = x^2, \quad D_f = [-1,\ 3]", font_size=44)
        wrong = Text("«f har en omvendt funksjon»", font_size=30, color=RED)
        fact = MathTex(r"f(-1) = f(1) = 1", font_size=44, color=RED)
        fix = VGroup(Text("Del ved bunnpunktet:", font_size=28, color=GREEN),
                     MathTex(r"[-1,\ 0] \;\text{ eller }\; [0,\ 3]", font_size=44, color=GREEN)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        col = VGroup(task, wrong, fact, fix).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        fit(col, 6.0).move_to(RIGHT * 3.5 + DOWN * 0.3)
        with self.voiceover(
            "Den andre feilen er å velge et intervall som går forbi et topp- eller bunnpunkt. "
            f"Ta x i andre med definisjonsmengden fra minus én til tre. {mark('w')}Grafen stiger nesten hele "
            "veien, så det er fristende å si at f har en omvendt funksjon. "
            f"{mark('x')}Men intervallet går forbi bunnpunktet i null. {mark('line')}f av minus én og f av én er begge "
            f"én, og linja y lik én treffer grafen to ganger. {mark('r')}Du må dele ved bunnpunktet: enten fra "
            "minus én til null, eller fra null til tre."
        ):
            self.play(Create(axes), Write(task), run_time=1.2)
            self.play(Create(graph), FadeIn(ends), FadeIn(f_lab), run_time=1.5)
            self.wait_until_bookmark("w")
            self.play(FadeIn(wrong))
            self.wait_until_bookmark("x")
            self.play(GrowFromCenter(bottom), FadeIn(bottom_lab))
            self.wait_until_bookmark("line")
            self.play(Create(line), LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4), Write(fact))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("r")
            self.play(FadeIn(fix, shift=UP * 0.1))
            self.play(Create(SurroundingRectangle(fix, color=GREEN, buff=0.15)))
        self.wait(0.5)
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2025 · Del 2 · Oppgave 2a", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # Word for word from the task (bokmål, PDF page 15); b) and c) are left out.
        given = VGroup(
            MarkupText("Funksjonen <i>f</i> er gitt ved", font_size=30),
            MathTex(r"f(x) = \frac{1}{3}x^3 - 2x^2 - 1", font_size=46),
            VGroup(MarkupText("og har definisjonsmengden", font_size=30), MathTex(r"I = [a,\ b]", font_size=40),
                   MarkupText("der", font_size=30), MathTex(r"a, b \in \mathbb{R}.", font_size=40)
                   ).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        given[1].shift(RIGHT * 0.8)
        part_a = VGroup(
            MarkupText("a)  Bestem det største intervallet <i>I</i>, slik at <i>f</i> har en omvendt funksjon <i>g</i>",
                       font_size=30),
            VGroup(MarkupText("når", font_size=30), MathTex(r"2 \in I.", font_size=40)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        part_a[1].shift(RIGHT * 0.45)  # under the text, not under «a)»
        task = VGroup(given, part_a).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        fit(task, config.frame_width - 2.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2025, del 2. "
            "Funksjonen f er gitt ved f av x lik en tredjedel x i tredje, minus to x i andre, minus én. "
            "Den har definisjonsmengden I, det lukkede intervallet fra a til b, der a og b er reelle tall. "
            f"{mark('a')}Oppgave a: Bestem det største intervallet I, slik at f har en omvendt funksjon g når tallet to "
            "ligger i I. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.play(FadeIn(frame), Write(given), run_time=2.5)
            self.wait_until_bookmark("a")
            self.play(Write(part_a), run_time=2)
        self.wait(1)
        self.clear()

        self.heading(5)
        axes = Axes(x_range=[-1.5, 6.5, 1], y_range=[-12, 4, 4], x_length=5.4, y_length=3.6,
                    axis_config={"color": AXIS}, x_axis_config={"label_direction": UP}).move_to(GRAPH_CENTER)
        # Numbers above the x-axis, where the graph never is for x < 6; not 0 and 4, where the guides run,
        # and 2 gets its own accent label.
        axes.x_axis.add_numbers([-1, 1, 3, 5], font_size=20)
        axes.y_axis.add_numbers([-12, -8, -4], font_size=20)
        graph = axes.plot(exam_f, x_range=[-1.4, 6.2, 0.01], color=FG, stroke_width=5)  # stops short of the arrow tip
        piece = axes.plot(exam_f, x_range=[0, 4, 0.01], color=ACCENT, stroke_width=8)
        ends = VGroup(*(Dot(axes.c2p(x, exam_f(x)), radius=0.09, color=ACCENT) for x in (0, 4)))
        nums = zero_numbers(axes, [0, 4])
        row = sign_row(axes, ROW_Y, "f'(x)", [0, 4], [True, False, True])
        words = interval_words(axes, ROW_Y - 0.55, [0, 4], ["vokser", "avtar", "vokser"])
        lines = guides(axes, [(0, -1), (4, exam_f(4))])
        two = Dot(axes.c2p(2, 0), radius=0.08, color=ACCENT)
        two_lab = MathTex("2", font_size=26, color=ACCENT).next_to(two, UP, 0.12)

        d = step("1  Deriver og faktoriser", MathTex(r"f'(x) = x^2 - 4x = x(x - 4)", font_size=40))
        s = step("2  Fortegnslinje", MathTex(r"f'(-1) = 5,\quad f'(2) = -4,\quad f'(5) = 5", font_size=36))
        pick = step("3  Velg delen der 2 ligger", MathTex(r"f \text{ avtar for } 0 \leq x \leq 4", font_size=40))
        answer = MathTex(r"I = [0,\ 4]", font_size=52)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.22, corner_radius=0.08)
        col = VGroup(d, s, pick, VGroup(answer_box, answer)).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        fit(col, 5.8).move_to([RIGHT_X, 0.1, 0])
        with self.voiceover(
            "Dette er del 2, så du kan gjerne tegne grafen digitalt. Men la oss se hvorfor svaret blir som det blir. "
            f"{mark('d')}Deriver: f derivert av x er x i andre minus fire x, altså x ganger parentes x minus fire. "
            f"{mark('zero')}Den er null når x er null, og når x er fire. {mark('s')}Sett inn et tall i hvert intervall: "
            f"f derivert av minus én er fem, f derivert av to er minus fire, og f derivert av fem er fem. "
            f"{mark('row')}Fortegnslinja blir pluss, minus, pluss. {mark('w')}Så f vokser fram til x lik null, avtar "
            f"mellom null og fire, og vokser igjen etter fire. {mark('graph')}Grafen har et toppunkt i null og et "
            "bunnpunkt i fire."
        ):
            self.play(Create(axes))
            self.play(Create(graph), run_time=1.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(d[0]), Write(d[1]))
            self.wait_until_bookmark("zero")
            self.play(FadeIn(row[0]), FadeIn(nums), FadeIn(row[2]))
            self.wait_until_bookmark("s")
            self.play(FadeIn(s[0]), Write(s[1]))
            self.wait_until_bookmark("row")
            self.play(Create(row[1]), run_time=1.5)
            self.wait_until_bookmark("w")
            self.play(FadeIn(words))
            self.wait_until_bookmark("graph")
            self.play(Create(lines))
        with self.voiceover(
            f"{mark('two')}Tallet to ligger mellom null og fire, der f er strengt avtakende. {mark('piece')}På hele "
            f"denne delen treffer hver vannrett linje grafen bare én gang. {mark('ans')}Det største intervallet er "
            f"derfor det lukkede intervallet fra null til fire. {mark('ends')}Endepunktene er med. f derivert er null bare i selve endepunktene, "
            "så f avtar på hele intervallet."
        ):
            self.wait_until_bookmark("two")
            self.play(GrowFromCenter(two), FadeIn(two_lab), FadeIn(pick[0]), Write(pick[1]))
            self.wait_until_bookmark("piece")
            self.play(Create(piece), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("ends")
            self.play(LaggedStart(*(GrowFromCenter(e) for e in ends), lag_ratio=0.4))

        more = level_line(axes, -1, RED)
        more_dots = VGroup(*(Dot(axes.c2p(x, -1), radius=0.09, color=RED) for x in (0, 6)))
        more_lab = MathTex(r"f(0) = f(6) = -1", font_size=36, color=RED)
        more_lab.next_to(col, DOWN, 0.35).align_to(col, LEFT)
        with self.voiceover(
            f"{mark('more')}Tar du med mer, passerer du et toppunkt eller et bunnpunkt, og grafen kommer tilbake "
            f"til samme høyde. {mark('six')}For eksempel er f av seks lik minus én, akkurat som f av null. "
            f"{mark('b')}Oppgave b handler om stigningstallet til g. Det lærer du i videoen om den deriverte til "
            "den omvendte funksjonen."
        ):
            self.wait_until_bookmark("more")
            self.play(Create(more))
            self.wait_until_bookmark("six")
            self.play(LaggedStart(*(GrowFromCenter(dd) for dd in more_dots), lag_ratio=0.4), Write(more_lab))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card = self.rule_card(56).shift(UP * 1.6)
        recap = VGroup(
            Text("1. To ulike x-verdier gir aldri samme funksjonsverdi", font_size=28),
            Text("2. Hver vannrett linje treffer grafen høyst én gang", font_size=28),
            Text("3. Strengt voksende eller avtakende: g finnes", font_size=28),
            Text("4. Ikke monoton? Del opp i topp- og bunnpunktene", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(card, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.4)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            f"Kort oppsummert: {mark('s1')}f har en omvendt funksjon når to ulike x-verdier aldri gir samme "
            f"funksjonsverdi. {mark('s2')}På grafen betyr det at hver vannrett linje treffer grafen høyst én gang. "
            f"{mark('s3')}Er f strengt voksende eller strengt avtakende, har den en omvendt funksjon, og du trenger "
            f"ikke noe uttrykk for g. {mark('s4')}Og er f ikke monoton, deler du opp i topp- og bunnpunktene. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            for i in range(1, 5):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(recap[i - 1], shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
