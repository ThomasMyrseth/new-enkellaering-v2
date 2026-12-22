"""Deriverbar i a · Matematikk R1 · Grenseverdier og kontinuitet · Kontinuitet og deriverbarhet.

Content: server/knowledge_base/r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet.md, rule
«Deriverbar i a», with the key point «En knekk, som |x| i x = 0, gir en funksjon som er kontinuerlig, men
ikke deriverbar» and the reason from «Deriverbar gir kontinuerlig». «Kontinuerlig i a» has its own video
(kontinuerlig_i.py); this one only says that continuity is checked first and points to it.
Exam task: Eksamen R1 vår 2025 (REA3056, LK20), del 1, oppgave 5b, Utdanningsdirektoratet, PDF page 12
(bokmål). The video shows the whole task, names a) (solved in the «Kontinuerlig i a» video) and solves b).
The solutions are our own. Every number on screen was checked with sympy, with one-sided limits taken piece
by piece (sympy's limit() of a Piecewise is not trusted at a break point): |x| is −x and x, both 0 at 0,
with slopes −1 and 1; (x²)' = 2x is 0 at 0. The example f(x) = x² for x < 1 and 2x − 1 for x ≥ 1 has
1² = 1 and f(1) = 2 · 1 − 1 = 1, derivatives 2x → 2 and 2, so f'(1) = 2, and 2x − 1 is the tangent of x²
at (1, 1). The intro line through (1, 1) with slope m is m(x − 1) + 1: 2 − x, 1, x and 2x − 1 for
m = −1, 0, 1, 2. g(x) = x² for x < 1 and 2x for x ≥ 1 has slopes 2 and 2 but 1² = 1 and g(1) = 2 (a jump).
h(x) = x² for x < 1 and 2 − x for x ≥ 1 has 1, 1, 1 (continuous) and slopes 2 · 1 = 2 and −1 (a kink).
The exam's f(x) = x² + 2 for x < 0 and 2eˣ for x ≥ 0 is continuous (2, 2, 2) and has f'(x) = 2x → 2 · 0 = 0
from the left and 2eˣ → 2e⁰ = 2 from the right, so it is not differentiable at 0; confirmed with one-sided
difference quotients (h = 10⁻⁷). Graph ends: x² = 4 at x = −2, 2x − 1 = 4 at x = 2,5, 2 − x = −0,5 at
x = 2,5 and crosses the x-axis at 2, 2x = 4,8 at x = 2,4, x² + 2 = 6 at x = −2 and 2eˣ = 6 at x = ln 3.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

S=scenes/r1/kontinuitet-og-deriverbarhet/deriverbar_i.py
Draft (silent, free):  DRAFT=1 ELEVEN_API_KEY=invalid-on-purpose ./render.sh $S DeriverbarI preview
With voice:            ./render.sh $S DeriverbarI
Final:                 ./render.sh $S DeriverbarI final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it: the condition in its label, then the formula.
RULE = [r"f \text{ er kontinuerlig i } a \text{, og}", r"\lim_{x \to a^-} f'(x) = \lim_{x \to a^+} f'(x)"]
TITLE = "Når er en funksjon deriverbar? | R1 matematikk"  # the rule label «Deriverbar i $a$» reads wrong
TOPIC_URL = "enkellaering.no/pensum/r1/grenseverdier-og-kontinuitet/kontinuitet-og-deriverbarhet"
AGENDA = [
    "Hva betyr deriverbar?",
    "Et eksempel",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
CASES = r"%s(x) = \begin{cases} x^2, & x < 1 \\ %s, & x \geq 1 \end{cases}"
# the intro's right piece, the line through (1, 1) with slope m: m(x − 1) + 1
PIECE = {-1: "2 - x", 0: "1", 1: "x", 2: "2x - 1"}
EXAM_CASES = r"f(x) = \begin{cases} x^2 + 2, & x < 0 \\ 2e^x, & x \geq 0 \end{cases}"


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def closed(point: np.ndarray) -> Dot:
    """The end of a piece that includes its end point."""
    return Dot(point, radius=0.1, color=FG).set_z_index(3)


def hole(point: np.ndarray) -> Circle:
    """The end of a piece that stops just before its end point: a white dot with a ring."""
    return Circle(radius=0.1, color=FG, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(point).set_z_index(2)


def tangent(axes: Axes, x0: float, y0: float, slope: float, half: float = 1.3) -> Line:
    """The tangent through (x0, y0), drawn with the same length on screen however steep it is."""
    p = axes.c2p(x0, y0)
    d = axes.c2p(x0 + 1, y0 + slope) - p
    d = d / np.linalg.norm(d) * half
    return Line(p - d, p + d, color=ACCENT, stroke_width=5).set_z_index(2)


def slider(axes: Axes, fn, dfn, t: ValueTracker) -> Mobject:
    """A dot on the graph of fn at x = t with its tangent, redrawn as t moves."""

    def draw():
        x = t.get_value()
        return VGroup(tangent(axes, x, fn(x), dfn(x)), Dot(axes.c2p(x, fn(x)), radius=0.1, color=ACCENT).set_z_index(4))

    return always_redraw(draw)


# --- the example and its variants: x² for x < 1, a line for x ≥ 1 ------------------------------------


def ex_axes() -> Axes:
    axes = Axes(
        x_range=[-2.5, 3, 1], y_range=[-1, 5, 1], x_length=5.6, y_length=4.8,
        axis_config={"color": AXIS, "font_size": 24},
    )
    axes.x_axis.add_numbers([-2, -1, 1], font_size=24)  # not 2: 2 − x crosses the x-axis there
    axes.y_axis.add_numbers([1, 2, 3, 4], font_size=24)
    return axes


def parabola(axes: Axes) -> VMobject:
    return axes.plot(lambda x: x * x, x_range=[-2, 1], color=FG, stroke_width=5)


def line(axes: Axes, fn, end: float = 2.5) -> VMobject:
    return axes.plot(fn, x_range=[1, end], color=FG, stroke_width=5)


class DeriverbarI(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.the_rule()
        self.example()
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

    def rule_card(self, font_size: float, width: float) -> VGroup:
        rule = VGroup(
            MathTex(RULE[0], font_size=font_size * 0.8), MathTex(RULE[1], font_size=font_size)
        ).arrange(DOWN, buff=0.3)
        fit(rule, width)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rule)

    def glide(self, t: ValueTracker, *stops: float, run_time: float = 2.0):
        for stop in stops:
            self.play(t.animate.set_value(stop), run_time=run_time, rate_func=smooth)

    # --- intro: a kink that turns smooth as the line turns; then the agenda ------------------------

    def intro(self):
        axes = ex_axes().move_to(LEFT * 3.5 + DOWN * 0.9)
        m = ValueTracker(-1)
        para = parabola(axes)
        right = always_redraw(lambda: line(axes, lambda x: m.get_value() * (x - 1) + 1))
        joint = closed(axes.c2p(1, 1))
        cases = always_redraw(
            lambda: MathTex(CASES % ("f", PIECE[round(m.get_value())]), font_size=38)
            .next_to(axes, UP, 0.3).align_to(axes, LEFT)
        )

        title = VGroup(Text("Deriverbar i", font_size=72, weight=BOLD), MathTex("a", font_size=96))
        title.arrange(RIGHT, buff=0.3)
        title[1].align_to(title[0][-1], DOWN)  # on the baseline of «i»
        fit(title, 6.2)
        sub = Text("Matematikk R1 · Grenseverdier og kontinuitet", font_size=24, color=MUTED)
        card = self.rule_card(40, 5.8)
        right_col = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.5 + UP * 0.3)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, para, right, joint, cases, right_col, brand)

        with self.voiceover(
            "Her er en funksjon med delt forskrift. Til venstre for én følger grafen x i andre, og til høyre "
            f"følger den linja to minus x. {mark('joint')}De to delene møtes i punktet én, én, så grafen henger "
            f"sammen. {mark('kink')}Men der har den en knekk, en spiss. {mark('turn')}Nå vrir vi linja rundt "
            f"punktet. {mark('smooth')}Når stigningstallet blir to, glir parabelen rett over i linja, uten knekk. "
            f"{mark('rule')}Da sier vi at f er deriverbar i én. I denne videoen lærer du å sjekke det med regning, "
            "ved å sammenligne stigningstallet fra venstre og fra høyre."
        ):
            self.wait_until_bookmark("joint")
            self.play(Flash(joint, color=ACCENT, flash_radius=0.35))
            self.wait_until_bookmark("kink")
            self.play(Indicate(joint, color=ACCENT, scale_factor=1.8), run_time=1.2)
            self.wait_until_bookmark("turn")
            self.play(m.animate.set_value(1), run_time=2)
            self.wait_until_bookmark("smooth")
            self.play(m.animate.set_value(2), run_time=1.5)
            self.play(Flash(joint, color=ACCENT, flash_radius=0.35))
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
        for mob in (right, cases):
            mob.clear_updaters()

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
            f"I denne videoen ser vi først {mark('r1')}hva deriverbar betyr, og hva en knekk er. "
            f"{mark('r2')}Så regner vi på funksjonen du nettopp så. {mark('r3')}Vi tar de to vanligste feilene, "
            f"{mark('r4')}løser en ekte eksamensoppgave {mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, para, right, joint, cases, brand)),
                right_col.animate.move_to(LEFT * 3.5),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva betyr deriverbar ----------------------------------------------------------------

    def the_rule(self):
        self.section(1)

        def small_axes() -> Axes:
            axes = Axes(
                x_range=[-2, 2, 1], y_range=[-1, 3, 1], x_length=5.2, y_length=4.0,
                axis_config={"color": AXIS, "font_size": 22},
            )
            axes.x_axis.add_numbers([-2, -1, 1, 2], font_size=22)
            axes.y_axis.add_numbers([1, 2], font_size=22)
            return axes

        abs_axes = small_axes().move_to(LEFT * 3.5 + DOWN * 0.5)
        sq_axes = small_axes().move_to(RIGHT * 3.5 + DOWN * 0.5)
        abs_graph = abs_axes.plot(abs, x_range=[-2, 2], color=FG, stroke_width=5)
        sq_graph = sq_axes.plot(lambda x: x * x, x_range=[-1.7, 1.7], color=FG, stroke_width=5)
        abs_label = MathTex(r"f(x) = |x|", font_size=40).next_to(abs_axes, UP, 0.25)
        sq_label = MathTex(r"f(x) = x^2", font_size=40).next_to(sq_axes, UP, 0.25)
        slopes = VGroup(
            MathTex(r"\text{stigning } {-1}", font_size=30, color=MUTED).next_to(abs_axes.c2p(-1.2, 1.2), DL, 0.15),
            MathTex(r"\text{stigning } 1", font_size=30, color=MUTED).next_to(abs_axes.c2p(1.2, 1.2), DR, 0.15),
        )
        cross = VGroup(tangent(abs_axes, 0, 0, -1, 1.5), tangent(abs_axes, 0, 0, 1, 1.5))
        abs_cap = Text("knekk: ikke deriverbar i 0", font_size=28, color=ACCENT).next_to(abs_axes, DOWN, 0.3)
        sq_cap = Text("glatt: deriverbar i 0", font_size=28, color=ACCENT).next_to(sq_axes, DOWN, 0.3)
        t_abs, t_sq = ValueTracker(-1.5), ValueTracker(-1.4)

        with self.voiceover(
            "At f er deriverbar i a, betyr at grafen har én bestemt tangent i punktet. f derivert av a er "
            f"stigningstallet til den tangenten. {mark('abs')}Se på absoluttverdien av x. Til venstre for null er "
            "grafen linja minus x, med stigningstall minus én. Til høyre er den linja x, med stigningstall én. "
            f"{mark('slide')}La en tangent gli langs grafen. Når den passerer null, hopper stigningstallet fra "
            f"minus én til én. {mark('two')}I spissen er det to stigningstall og ingen felles tangent. Grafen henger "
            "sammen, men den har en knekk. Absoluttverdien av x er ikke deriverbar i null."
        ):
            self.play(Create(abs_axes), Create(sq_axes), run_time=1.2)
            self.wait_until_bookmark("abs")
            self.play(Create(abs_graph), FadeIn(abs_label), run_time=1.2)
            self.play(FadeIn(slopes, shift=UP * 0.1))
            self.wait_until_bookmark("slide")
            abs_slide = slider(abs_axes, abs, lambda x: -1 if x < 0 else 1, t_abs)
            self.play(FadeIn(abs_slide), run_time=0.4)
            self.glide(t_abs, 1.5, run_time=3)
            abs_slide.clear_updaters()
            self.wait_until_bookmark("two")
            self.play(FadeOut(abs_slide), Create(cross), run_time=1)
            self.play(Write(abs_cap))
        with self.voiceover(
            f"{mark('sq')}Sammenlign med x i andre. {mark('slide')}Her dreier tangenten jevnt, uten hopp. "
            f"{mark('zero')}I null er den vannrett, så f derivert av null er null. Grafen er glatt."
        ):
            self.wait_until_bookmark("sq")
            self.play(Create(sq_graph), FadeIn(sq_label), run_time=1.2)
            self.wait_until_bookmark("slide")
            sq_slide = slider(sq_axes, lambda x: x * x, lambda x: 2 * x, t_sq)
            self.play(FadeIn(sq_slide), run_time=0.4)
            self.glide(t_sq, 1.3, run_time=2.5)
            self.wait_until_bookmark("zero")
            self.glide(t_sq, 0, run_time=1.5)
            self.play(Write(sq_cap))
            sq_slide.clear_updaters()
        self.wait(0.5)
        self.clear()

        self.heading(1)
        c1 = VGroup(
            MathTex(r"1.\ \ f \text{ er kontinuerlig i } a", font_size=44),
            Text("(egen video)", font_size=26, color=MUTED),
        ).arrange(RIGHT, buff=0.4)
        c2 = MathTex(r"2.\ \ ", r"\lim_{x \to a^-} f'(x)", "=", r"\lim_{x \to a^+} f'(x)", font_size=56)
        braces = VGroup()
        for part, side in ((c2[1], "fra venstre"), (c2[3], "fra høyre")):
            brace = Brace(part, DOWN, color=ACCENT, buff=0.12)
            text = VGroup(*(Text(t, font_size=26, color=ACCENT) for t in ("stigningstall", side))).arrange(DOWN, buff=0.08)
            braces.add(VGroup(brace, text.next_to(brace, DOWN, 0.1)))
        how = MathTex(r"\text{Deriver hver del for seg, og sett inn } x = a \text{ i begge.}", font_size=40)
        out = MathTex(
            r"\text{Like tall: glatt og deriverbar} \qquad \text{Ulike tall: knekk}", font_size=40, color=ACCENT
        )
        rows = VGroup(c1, VGroup(c2, braces), how, out).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        rows.move_to(DOWN * 0.3)
        with self.voiceover(
            "For en funksjon med delt forskrift sjekker du to ting i skjøtepunktet a. "
            "Først må f være kontinuerlig i a. En graf som hopper, kan ikke ha én tangent i hoppet. "
            f"Hvordan du sjekker kontinuitet, ser du i en egen video. {mark('c2')}Så må stigningstallet fra "
            f"venstre være lik stigningstallet fra høyre. {mark('l')}Fra venstre er det grenseverdien av f derivert "
            f"når x går mot a fra venstre, {mark('r')}og fra høyre er det grenseverdien når x går mot a fra høyre. "
            f"{mark('how')}I praksis deriverer du hver del for seg, og setter inn x lik a i begge. {mark('out')}Er "
            "tallene like, er grafen glatt, og f er deriverbar. Er de ulike, har grafen en knekk."
        ):
            self.play(FadeIn(c1, shift=RIGHT * 0.2))  # at the start of the block, so the screen is not empty
            self.wait_until_bookmark("c2")
            self.play(Write(c2), run_time=1.5)
            for key, i, brace in (("l", 1, braces[0]), ("r", 3, braces[1])):
                self.wait_until_bookmark(key)
                self.play(c2[i].animate.set_color(ACCENT), FadeIn(brace, shift=UP * 0.1), run_time=0.8)
            self.wait_until_bookmark("how")
            self.play(FadeIn(how, shift=RIGHT * 0.2))
            self.wait_until_bookmark("out")
            self.play(FadeIn(out, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 2 · eksempel ------------------------------------------------------------------------------

    def example(self):
        self.section(2)
        task = VGroup(
            MathTex(CASES % ("f", "2x - 1"), font_size=42),
            MathTex(r"\text{Er } f \text{ deriverbar i } x = 1\text{?}", font_size=40),
        ).arrange(RIGHT, buff=0.8).to_edge(UP, buff=1.15)
        fit(task, config.frame_width - 1.2)
        steps = VGroup(
            MathTex(r"1^2 = 1 \quad \text{og} \quad f(1) = 2 \cdot 1 - 1 = 1", font_size=42),
            MathTex(r"(x^2)' = 2x \qquad (2x - 1)' = 2", font_size=42),
            MathTex(r"\lim_{x \to 1^-} f'(x) = 2 \cdot 1 = 2", font_size=42),
            MathTex(r"\lim_{x \to 1^+} f'(x) = 2", font_size=42),
            MathTex(r"2 = 2 \;\Rightarrow\; f \text{ er deriverbar i } x = 1 \text{, og } f'(1) = 2", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).next_to(task, DOWN, 0.55).to_edge(LEFT, buff=1.0)
        notes = VGroup(*(
            Text(t, font_size=28, color=MUTED)
            for t in ("kontinuerlig: begge gir 1", "deriver hver del", "venstre del", "høyre del")
        ))
        for note, step in zip(notes, steps):
            note.move_to(step).set_x(1.6, LEFT)
        answer_box = SurroundingRectangle(steps[4], color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Nå regner vi på funksjonen fra starten, slik den ble til slutt. f av x er x i andre "
            "for x mindre enn én, og to x minus én for x større enn eller lik én. Er f deriverbar i x lik én? "
            f"{mark('s1')}Først kontinuitet. Fra venstre går f mot én i andre, altså én. f av én finner du i den "
            "høyre delen: to ganger én minus én er også én. Grafen henger sammen."
        ):
            self.play(Write(task), run_time=2)
            self.wait_until_bookmark("s1")
            self.play(Write(steps[0]), FadeIn(notes[0], shift=LEFT * 0.2), run_time=1.5)
        with self.voiceover(
            f"{mark('s2')}Så deriverer vi hver del for seg. x i andre blir to x, og to x minus én blir to. "
            f"{mark('s3')}Fra venstre setter vi inn én i to x og får to. {mark('s4')}Fra høyre er den deriverte "
            f"to, uansett hva x er. {mark('s5')}To er lik to. Altså er f deriverbar i x lik én, og f derivert av én "
            "er to."
        ):
            for i in range(1, 4):
                self.wait_until_bookmark(f"s{i + 1}")
                self.play(Write(steps[i]), FadeIn(notes[i], shift=LEFT * 0.2), run_time=1.4)
            self.wait_until_bookmark("s5")
            self.play(Write(steps[4]), Create(answer_box), run_time=1.5)
        self.wait(0.5)
        self.clear()

        self.heading(2)
        axes = ex_axes().move_to(LEFT * 3.6 + DOWN * 0.9)
        para, right = parabola(axes), line(axes, lambda x: 2 * x - 1)
        joint = closed(axes.c2p(1, 1))
        cases = MathTex(CASES % ("f", "2x - 1"), font_size=38).next_to(axes, UP, 0.3).align_to(axes, LEFT)
        point = MathTex(r"(1,\ 1)", font_size=32, color=ACCENT).next_to(axes.c2p(1, 1), DR, 0.2)
        col = VGroup(
            MathTex(r"\text{fra venstre: } 2x \to 2", font_size=42),
            MathTex(r"\text{fra høyre: } 2", font_size=42),
            MathTex(r"\Rightarrow\ \text{ingen knekk i } (1,\ 1)", font_size=42),
            MathTex(r"y = 2x - 1 \text{ er tangenten til } x^2 \text{ i } x = 1", font_size=34, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 3.3 + DOWN * 0.3)
        fit(col, 6.4)
        t = ValueTracker(-1.7)
        slide = slider(axes, lambda x: x * x if x < 1 else 2 * x - 1, lambda x: 2 * x if x < 1 else 2, t)
        with self.voiceover(
            f"{mark('graph')}På grafen ser du hva det betyr. {mark('slide')}La tangenten gli langs grafen. På "
            "parabelen dreier den jevnt, og når den kommer til én, har den stigningstall to. Der går den rett "
            f"over i linja, som også har stigningstall to. Tangenten hopper ikke. {mark('stop')}I punktet én, én "
            f"er det én tangent, med stigningstall to. {mark('tan')}Linja to x minus én er faktisk tangenten til "
            "parabelen der. Derfor er overgangen glatt."
        ):
            self.play(Create(axes), FadeIn(cases), Create(para), Create(right), FadeIn(joint), run_time=1.5)
            self.wait_until_bookmark("slide")
            self.play(FadeIn(slide), run_time=0.4)
            self.glide(t, 0.9, run_time=3)
            self.play(Write(col[0]), run_time=1)
            self.glide(t, 2.1, run_time=2)
            self.play(Write(col[1]), run_time=0.8)
            self.wait_until_bookmark("stop")
            self.glide(t, 1, run_time=1.2)
            self.play(Write(col[2]), FadeIn(point))
            self.wait_until_bookmark("tan")
            self.play(FadeIn(col[3], shift=UP * 0.1))
        slide.clear_updaters()
        self.wait(0.5)
        self.clear()

    # --- 3 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes = ex_axes().move_to(LEFT * 3.6 + DOWN * 0.9)
        para = axes.plot(lambda x: x * x, x_range=[-2, 1], color=FG, stroke_width=5)
        right = line(axes, lambda x: 2 * x, 2.4)
        g_hole, g_dot = hole(axes.c2p(1, 1)), closed(axes.c2p(1, 2))
        gap = Line(axes.c2p(1, 1.15), axes.c2p(1, 1.85), color=RED, stroke_width=5)
        labels = VGroup(
            MathTex(r"(1,\ 1)", font_size=30, color=MUTED).next_to(axes.c2p(1, 1), RIGHT, 0.25),
            MathTex(r"(1,\ 2)", font_size=30, color=MUTED).next_to(axes.c2p(1, 2), UL, 0.15),
        )
        cases = MathTex(CASES % ("g", "2x"), font_size=38).next_to(axes, UP, 0.3).align_to(axes, LEFT)
        wrong = VGroup(
            MathTex(r"(x^2)' = 2x \to 2 \qquad (2x)' = 2", font_size=40, color=RED),
            MathTex(r"2 = 2 \;\Rightarrow\; \text{deriverbar?}", font_size=40, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        right_ans = VGroup(
            MathTex(r"\lim_{x \to 1^-} g(x) = 1 \neq 2 = g(1)", font_size=40, color=GREEN),
            MathTex(r"\Rightarrow\ \text{ikke kontinuerlig, ikke deriverbar}", font_size=40, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        fix = Text("Sjekk kontinuitet først", font_size=28, color=MUTED)
        col = VGroup(wrong, right_ans, fix).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(RIGHT * 3.4 + DOWN * 0.3)
        fit(col, 6.6)
        right_box = SurroundingRectangle(right_ans, color=GREEN, buff=0.15)
        with self.voiceover(
            "Den første feilen er å sammenligne de deriverte uten å sjekke kontinuitet først. "
            f"{mark('g')}Se på g. Den er x i andre til venstre for én, og to x til høyre. {mark('wrong')}Deriverer "
            "du, får du to x, som går mot to, og to. Stigningstallene er like, så det er fristende å svare at g er "
            f"deriverbar. {mark('jump')}Men sett inn én. Fra venstre går g mot én, mens g av én er to ganger én, "
            f"altså to. Grafen hopper fra én til to. {mark('right')}En graf som hopper, er ikke kontinuerlig, og da "
            f"er den heller ikke deriverbar. {mark('fix')}Sjekk derfor alltid kontinuitet først."
        ):
            self.play(Create(axes), run_time=1.2)  # at the start of the block, so the screen is not empty
            self.wait_until_bookmark("g")
            self.play(FadeIn(cases), Create(para), Create(right), FadeIn(g_hole), FadeIn(g_dot), run_time=1.5)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.6)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("jump")
            self.play(FadeIn(labels), Create(gap))
            self.play(*(Flash(axes.c2p(1, y), color=RED, flash_radius=0.3) for y in (1, 2)))
            self.wait_until_bookmark("right")
            self.play(Write(right_ans), run_time=1.5)
            self.play(Create(right_box))
            self.wait_until_bookmark("fix")
            self.play(FadeIn(fix, shift=UP * 0.1))
        self.clear()

        self.heading(3)
        axes = ex_axes().move_to(LEFT * 3.6 + DOWN * 0.9)
        para = parabola(axes)
        right = line(axes, lambda x: 2 - x)
        joint = closed(axes.c2p(1, 1))
        cases = MathTex(CASES % ("h", "2 - x"), font_size=38).next_to(axes, UP, 0.3).align_to(axes, LEFT)
        t_left, t_right = tangent(axes, 1, 1, 2, 1.0), tangent(axes, 1, 1, -1, 1.0)
        s_left = MathTex("2", font_size=34, color=ACCENT).next_to(t_left.get_end(), UP, 0.1)
        s_right = MathTex("-1", font_size=34, color=ACCENT).next_to(t_right.get_end(), UR, 0.05)  # above the x-axis
        wrong = VGroup(
            MathTex(r"x = 1 \text{ hører til } x \geq 1", font_size=40, color=RED),
            MathTex(r"h'(1) = (2 - x)' = -1\,?", font_size=40, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        note = MathTex(r"\text{Likhetstegnet gir } h(1)\text{, ikke } h'(1)", font_size=34, color=MUTED)
        right_ans = VGroup(
            MathTex(r"\lim_{x \to 1^-} h'(x) = 2 \cdot 1 = 2", font_size=40, color=GREEN),
            MathTex(r"\lim_{x \to 1^+} h'(x) = -1", font_size=40, color=GREEN),
            MathTex(r"2 \neq -1 \;\Rightarrow\; \text{knekk, ikke deriverbar}", font_size=40, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col = VGroup(wrong, note, right_ans).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(RIGHT * 3.4 + DOWN * 0.3)
        fit(col, 6.6)
        right_box = SurroundingRectangle(right_ans, color=GREEN, buff=0.15)
        with self.voiceover(
            f"Den andre feilen er å derivere bare delen med likhetstegnet. {mark('h')}Ta funksjonen fra starten av "
            "videoen, med to minus x til høyre. Vi kaller den h. Den henger sammen i én, for begge delene gir én. "
            f"{mark('wrong')}Noen tenker slik: x lik én hører til den høyre delen, så h derivert av én er den "
            f"deriverte av to minus x, altså minus én. {mark('note')}Men likhetstegnet bestemmer bare hvilken del "
            "som gir h av én. Den deriverte handler om hvordan grafen går på begge sider av punktet."
        ):
            self.play(Create(axes), run_time=1.2)
            self.wait_until_bookmark("h")
            self.play(FadeIn(cases), Create(para), Create(right), FadeIn(joint), run_time=1.5)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.6)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("note")
            self.play(FadeIn(note, shift=UP * 0.1))
        with self.voiceover(
            f"{mark('left')}Fra venstre er stigningstallet to ganger én, altså to. {mark('right')}Fra høyre er det "
            f"minus én. {mark('kink')}To er ikke lik minus én. Grafen har en knekk, og h er ikke deriverbar i én."
        ):
            self.wait_until_bookmark("left")
            self.play(Write(right_ans[0]), Create(t_left), FadeIn(s_left), run_time=1.4)
            self.wait_until_bookmark("right")
            self.play(Write(right_ans[1]), Create(t_right), FadeIn(s_right), run_time=1.4)
            self.wait_until_bookmark("kink")
            self.play(Write(right_ans[2]), Flash(joint, color=ACCENT, flash_radius=0.35), run_time=1.4)
            self.play(Create(right_box))
        self.wait(0.5)
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        source = VGroup(
            Text("Eksamen R1 vår 2025 · Del 1 · Oppgave 5b", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            MarkupText("Funksjonen <i>f</i> er gitt ved", font_size=30),
            MathTex(EXAM_CASES, font_size=46),
            MarkupText("a)   Avgjør om <i>f</i> er kontinuerlig i <i>x</i> = 0.", font_size=30),
            MarkupText("b)   Avgjør om <i>f</i> er deriverbar i <i>x</i> = 0.", font_size=30),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        task[1].shift(RIGHT * 0.8)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.4)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2025. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}Funksjonen f er gitt ved x i andre pluss to når x er mindre enn null, og to e opphøyd i "
            f"x når x er større enn eller lik null. {mark('a')}I a skal du avgjøre om f er kontinuerlig i x lik null. "
            f"Den løser vi i videoen om kontinuitet, og svaret er ja. {mark('b')}Her tar vi b: Avgjør om f er "
            "deriverbar i x lik null. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[:2]), run_time=2)
            self.wait_until_bookmark("a")
            self.play(FadeIn(task[2], shift=UP * 0.1))
            self.wait_until_bookmark("b")
            self.play(FadeIn(task[3], shift=UP * 0.1), task[2].animate.set_opacity(0.45))
            self.play(Indicate(task[3], color=ACCENT, scale_factor=1.05))
        self.wait(1)
        self.clear()

        self.heading(4)
        axes = Axes(
            x_range=[-2, 1.5, 1], y_range=[0, 7, 1], x_length=4.6, y_length=4.8,
            axis_config={"color": AXIS, "font_size": 24},
        ).move_to(RIGHT * 3.9 + DOWN * 1.0)
        axes.x_axis.add_numbers([-2, -1, 1], font_size=24)
        axes.y_axis.add_numbers([4, 6], font_size=24)  # not 2: the graph meets the y-axis there

        def fn(x):
            return x * x + 2 if x < 0 else 2 * np.exp(x)

        def dfn(x):
            return 2 * x if x < 0 else 2 * np.exp(x)

        g_left = axes.plot(lambda x: x * x + 2, x_range=[-2, 0], color=FG, stroke_width=5)
        g_right = axes.plot(lambda x: 2 * np.exp(x), x_range=[0, np.log(3)], color=FG, stroke_width=5)  # to y = 6
        g_cases = MathTex(EXAM_CASES, font_size=36).next_to(axes, UP, 0.25)
        joint = closed(axes.c2p(0, 2)).set_color(ACCENT)
        t_left, t_right = tangent(axes, 0, 2, 0, 1.2), tangent(axes, 0, 2, 2, 1.2)
        s_left = Text("stigning 0", font_size=24, color=ACCENT).next_to(t_left.get_start(), LEFT, 0.12)
        s_right = Text("stigning 2", font_size=24, color=ACCENT).next_to(t_right.get_end(), RIGHT, 0.1)
        steps = VGroup(
            MathTex(r"\text{a): } f \text{ er kontinuerlig i } x = 0", font_size=36, color=MUTED),
            MathTex(r"(x^2 + 2)' = 2x \qquad (2e^x)' = 2e^x", font_size=42),
            MathTex(r"\lim_{x \to 0^-} f'(x) = 2 \cdot 0 = 0", font_size=42),
            MathTex(r"\lim_{x \to 0^+} f'(x) = 2e^0 = 2 \cdot 1 = 2", font_size=42),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        answer = MathTex(r"0 \neq 2 \;\Rightarrow\; f \text{ er ikke deriverbar i } x = 0", font_size=40)
        col = VGroup(steps, answer).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        col.move_to(LEFT * 2.9 + DOWN * 0.3)
        fit(col, 6.9)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        t = ValueTracker(-1.6)
        slide = slider(axes, fn, dfn, t)
        with self.voiceover(
            f"{mark('a')}Fra a vet vi at f er kontinuerlig i null. Da gjenstår stigningstallene. {mark('d')}Deriver "
            "hver del for seg. x i andre pluss to blir to x, og to e opphøyd i x blir to e opphøyd i x. "
            f"{mark('left')}Fra venstre setter vi inn null i to x og får null. {mark('right')}Fra høyre får vi to e "
            "opphøyd i null, altså to ganger én, som er to."
        ):
            self.play(Create(axes), FadeIn(g_cases), run_time=1)
            self.play(Create(g_left), Create(g_right), FadeIn(steps[0]), run_time=1.2)
            self.wait_until_bookmark("d")
            self.play(Write(steps[1]), run_time=1.5)
            self.wait_until_bookmark("left")
            self.play(Write(steps[2]), run_time=1.5)
            self.wait_until_bookmark("right")
            self.play(Write(steps[3]), run_time=1.5)
        with self.voiceover(
            f"{mark('ans')}Null er ikke lik to. Stigningstallene fra hver side er ulike, så f er ikke deriverbar i "
            f"x lik null. {mark('slide')}På grafen ser du knekken. Tangenten er nesten vannrett når den kommer inn "
            f"fra venstre, og hopper til stigningstall to når den passerer null. {mark('two')}I punktet null, to har "
            "grafen to ulike stigningstall og ingen felles tangent."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("slide")
            self.play(FadeIn(slide), run_time=0.4)
            self.glide(t, -0.02, run_time=2.2)
            self.glide(t, 0.8, run_time=1.6)
            slide.clear_updaters()
            self.wait_until_bookmark("two")
            self.play(FadeOut(slide), GrowFromCenter(joint), Create(t_left), Create(t_right),
                      FadeIn(s_left), FadeIn(s_right))
            self.play(Flash(joint, color=ACCENT, flash_radius=0.35))
        self.wait(0.5)
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        card = self.rule_card(52, 9).shift(UP * 1.6)
        recap = VGroup(
            MathTex(r"\text{1. Sjekk at } f \text{ er kontinuerlig i } a\text{. Hopper grafen: ikke deriverbar}", font_size=36),
            MathTex(r"\text{2. Deriver hver del for seg}", font_size=36),
            MathTex(r"\text{3. Sett inn } x = a \text{ i begge de deriverte}", font_size=36),
            MathTex(r"\text{4. Like tall: deriverbar, og } f'(a) \text{ er tallet. Ulike: knekk}", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(card, DOWN, 0.5)
        fit(recap, config.frame_width - 1.2)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.4)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: f er deriverbar i skjøtepunktet a når f er kontinuerlig der, og stigningstallet fra "
            f"venstre er lik stigningstallet fra høyre. {mark('s1')}Sjekk kontinuitet først. Hopper grafen, er f "
            f"ikke deriverbar. {mark('s2')}Deriver hver del for seg, {mark('s3')}og sett inn x lik a i begge de "
            f"deriverte. {mark('s4')}Får du samme tall, er f deriverbar, og tallet er f derivert av a. Får du ulike "
            f"tall, har grafen en knekk. {mark('more')}Vil du øve mer, finner du oppgaver med hint og "
            "løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            for i in range(1, 5):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(recap[i - 1], shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
