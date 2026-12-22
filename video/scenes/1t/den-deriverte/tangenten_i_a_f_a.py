"""Tangenten i (a, f(a)) · Matematikk 1T · Vekstfart og derivasjon · Den deriverte og tangenter.

Content: server/knowledge_base/1t/vekstfart-og-derivasjon/den-deriverte.md, rule «Tangenten i $(a, f(a))$»,
and the key points on f(a) vs f'(a) and on reading f' off its graph.
Exam task: Eksamen 1T vår 2024 (MAT1021, LK20), del 2, oppgave 6, Utdanningsdirektoratet, PDF page 20.
(The topic file rewrites it with other numbers; the video uses the original graph and P(1, 2).) The
solutions are our own. Every number was checked with sympy: f(x) = x² − 3x gives f(4) = 16 − 12 = 4,
f'(x) = 2x − 3, f'(4) = 5, y − 4 = 5(x − 4) ⇔ y = 5x − 20 + 4 = 5x − 16, 5 · 4 − 16 = 4, f − tangent =
(x − 4)², slope triangle to (5, 9); mistake 1: (2x − 3)(x − 4) + 4 = 2x² − 11x + 16 (a parabola);
mistake 2: 5(x − 4) + 5 = 5x − 15, which gives 5 ≠ 4 at x = 4 and lies 1 above the tangent; exam: the
printed line goes through (1, −2), (2, 0), (3, 2), (4, 4), (5, 6), so f'(x) = 2x − 4 and f'(1) = −2,
y − 2 = −2(x − 1) ⇔ y = −2x + 4, −2 · 1 + 4 = 2; f(x) = x² − 4x + 5 has f' = 2x − 4 and f(1) = 2.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/den-deriverte/tangenten_i_a_f_a.py Tangenten
Both passes:           ./render.sh scenes/1t/den-deriverte/tangenten_i_a_f_a.py Tangenten [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hvordan finner du likningen for tangenten? | 1T matematikk"
# Parts of MathTex(*RULE): 1 is f(a), 3 is f'(a), 5 is a.
RULE = ("y -", "f(a)", "=", "f'(a)", "(x -", "a", ")")
TOPIC_URL = "enkellaering.no/pensum/1t/vekstfart-og-derivasjon/den-deriverte"
AGENDA = [
    "Hva sier formelen?",
    "Et eksempel steg for steg",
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


def f(x: float) -> float:
    return x * x - 3 * x


def example_axes() -> tuple[Axes, Mobject, Mobject]:
    """f(x) = x² − 3x with its tangent y = 5x − 16 in x = 4, on the left half of the screen."""
    axes = Axes(
        x_range=[-1, 6, 1], y_range=[-4, 12, 4], x_length=6, y_length=5.2,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
    ).shift(LEFT * 3.4 + DOWN * 0.5)
    graph = axes.plot(f, x_range=[-1, (3 + 57**0.5) / 2], color=FG, stroke_width=5)
    line = axes.plot(lambda x: 5 * x - 16, x_range=[2.4, 5.6], color=ACCENT, stroke_width=5)
    return axes, graph, line


def exam_axes() -> tuple[Axes, VGroup, Mobject]:
    """The coordinate system of the exam task (PDF page 20): a dashed unit grid and the line f'(x) = 2x − 4."""
    axes = Axes(
        x_range=[-4, 6.5, 1], y_range=[-3, 7, 1], x_length=5.88, y_length=5.6,
        axis_config={"color": AXIS, "include_ticks": False, "tip_width": 0.18, "tip_height": 0.18},
    )
    axes.x_axis.add_numbers([-2, 2, 4, 6], font_size=24)
    axes.y_axis.add_numbers([-2, 2, 4, 6], font_size=24)
    grid = VGroup(
        *(DashedLine(axes.c2p(x, -3), axes.c2p(x, 7), dash_length=0.08) for x in range(-3, 7) if x),
        *(DashedLine(axes.c2p(-4, y), axes.c2p(6.5, y), dash_length=0.08) for y in range(-2, 7) if y),
    ).set_stroke(AXIS, width=1.5, opacity=0.45)
    labels = VGroup(
        MathTex("0", font_size=24).next_to(axes.c2p(0, 0), DL, 0.1),
        MathTex("x", font_size=30).next_to(axes.x_axis.get_end(), UL, 0.1),
        MathTex("y", font_size=30).next_to(axes.y_axis.get_end(), RIGHT, 0.12),
    )
    line = axes.plot(lambda x: 2 * x - 4, x_range=[0.5, 5.5], color=FG, stroke_width=5)
    return axes, VGroup(grid, axes, labels), line


class Tangenten(VoiceoverScene):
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

    # --- intro: a tangent, what you need for its equation, then the agenda ---------------------

    def intro(self):
        axes, graph, line = example_axes()
        dot = Dot(axes.c2p(4, 4), radius=0.11, color=ACCENT)
        label = MathTex(r"f(x) = x^2 - 3x", font_size=40).next_to(axes, UP, 0.15)
        # below the x-axis, right of the tangent: the only corner the curve and the slope triangle leave free
        question = MathTex(r"y = \,?", font_size=44, color=ACCENT).next_to(axes.c2p(3.1, -2.6), RIGHT, 0)
        point = MathTex(r"(4,\ 4)", font_size=34, color=ACCENT).next_to(dot, LEFT, 0.2)
        run = DashedLine(axes.c2p(4, 4), axes.c2p(5, 4), color=MUTED, dash_length=0.08)
        rise = Line(axes.c2p(5, 4), axes.c2p(5, 9), color=ACCENT, stroke_width=4)
        one = MathTex("1", font_size=30, color=MUTED).next_to(run, DOWN, 0.12)
        five = MathTex("5", font_size=30, color=ACCENT).next_to(rise, RIGHT, 0.12)

        title = fit(Text("Likningen for tangenten", font_size=60, weight=BOLD), 6.2)
        sub = fit(Text("Matematikk 1T · Vekstfart og derivasjon", font_size=26, color=MUTED), 6.2)
        formula = MathTex(*RULE, font_size=50)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, line, dot, label, right, brand)

        with self.voiceover(
            f"Linja her berører grafen akkurat i ett punkt, der x er fire. {mark('t')}Den kalles tangenten. "
            "Men hva er likningen for den? Det spør eksamen ofte om. "
            f"{mark('p')}Heldigvis trenger du bare to ting: punktet der tangenten berører grafen, "
            f"{mark('s')}og stigningstallet, altså hvor bratt linja er. {mark('f')}Punktet henter du fra "
            "funksjonen, og stigningstallet fra den deriverte. Så setter du begge inn i én formel."
        ):
            self.play(Flash(dot, color=ACCENT, line_length=0.25), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(Indicate(line, color=ACCENT, scale_factor=1.05), FadeIn(question))
            self.wait_until_bookmark("p")
            self.play(FadeIn(point, shift=LEFT * 0.15))
            self.wait_until_bookmark("s")
            self.play(Create(run), FadeIn(one))
            self.play(Create(rise), FadeIn(five))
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
            f"I denne videoen ser vi først {mark('r1')}hva formelen sier. {mark('r2')}Så regner vi et eksempel "
            f"steg for steg, og kontrollerer svaret. {mark('r3')}Etterpå ser vi på de to vanligste feilene, "
            f"{mark('r4')}løser en ekte eksamensoppgave, {mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, line, dot, label, question, point, run, rise, one, five, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier formelen ------------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        rule = MathTex(*RULE, font_size=84).shift(UP * 0.6).set_z_index(1)  # in front of its highlights
        marks = VGroup(*(
            BackgroundRectangle(rule[i], color=FILL, fill_opacity=1, buff=0.08) for i in (1, 5)
        ))
        pt = VGroup(
            Text("punktet", font_size=30),
            MathTex(r"(a,\ f(a))", font_size=42),
        ).arrange(DOWN, buff=0.15).next_to(rule[1], DOWN, 0.6)
        sl = VGroup(
            Text("stigningstallet", font_size=30, color=ACCENT),
            MathTex(r"f'(a)", font_size=42, color=ACCENT),
        ).arrange(DOWN, buff=0.15).next_to(rule[3], DOWN, 0.6)
        alt = MathTex(r"y = f'(a)(x - a) + f(a)", font_size=48, color=MUTED).to_edge(DOWN, buff=0.8)
        alt_note = Text("samme linje, løst for y", font_size=24, color=MUTED).next_to(alt, UP, 0.2)
        with self.voiceover(
            "En rett linje er bestemt av ett punkt og stigningstallet. "
            f"{mark('pt')}Tangenten i x lik a går gjennom punktet a, f av a, på grafen. "
            f"{mark('sl')}Og stigningstallet er f derivert av a, den deriverte i akkurat det punktet. "
            f"{mark('f')}Setter du det inn i ettpunktsformelen for en rett linje, får du tangentlikningen: "
            "y minus f av a er lik f derivert av a, ganger x minus a. "
            f"{mark('alt')}Flytter du f av a over til høyre side, får du y er lik f derivert av a ganger x minus a, "
            "pluss f av a. Det er den samme linja, bare løst for y."
        ):
            self.play(Write(rule), run_time=2)
            self.wait_until_bookmark("pt")
            self.play(FadeIn(marks), FadeIn(pt, shift=UP * 0.15))
            self.wait_until_bookmark("sl")
            self.play(rule[3].animate.set_color(ACCENT), FadeIn(sl, shift=UP * 0.15))
            self.wait_until_bookmark("f")
            self.play(Circumscribe(rule, color=ACCENT, fade_out=True), run_time=1.5)
            self.wait_until_bookmark("alt")
            self.play(FadeIn(alt_note), Write(alt))

        steps = VGroup(
            Text("1.  Regn ut f(a). Da har du punktet.", font_size=34),
            Text("2.  Deriver, og regn ut f′(a). Da har du stigningstallet.", font_size=34, t2c={"f′(a)": ACCENT}),
            Text("3.  Sett inn i formelen, og løs for y.", font_size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        fit(steps, config.frame_width - 1.6).next_to(UP * 0.6, DOWN, 0.3)
        with self.voiceover(
            f"Fremgangsmåten har tre steg. {mark('s1')}Først regner du ut f av a, så du har punktet. "
            f"{mark('s2')}Så deriverer du, og setter inn a i den deriverte. Da har du stigningstallet. "
            f"{mark('s3')}Til slutt setter du begge tallene inn i formelen, og løser for y."
        ):
            self.play(FadeOut(VGroup(pt, sl, alt, alt_note)), VGroup(marks, rule).animate.scale(0.6).to_edge(UP, buff=1.3))
            for i, step in enumerate(steps, 1):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(step, shift=RIGHT * 0.2))
        self.clear()

    # --- 2 · eksempel steg for steg ----------------------------------------------------------

    def example(self):
        self.section(2)
        axes, graph, line = example_axes()
        label = MathTex(r"f(x) = x^2 - 3x", font_size=40).next_to(axes, UP, 0.15)
        dot = Dot(axes.c2p(4, 4), radius=0.11, color=ACCENT)
        point = MathTex(r"(4,\ 4)", font_size=34, color=ACCENT).next_to(dot, LEFT, 0.2)
        eq_label = MathTex(r"y = 5x - 16", font_size=34, color=ACCENT).next_to(axes.c2p(3.1, -2.6), RIGHT, 0)

        caps = [Text(t, font_size=24, color=MUTED) for t in ("1  Punktet", "2  Stigningstallet", "3  Sett inn")]
        lines = [
            MathTex(r"f(4) = 4^2 - 3 \cdot 4 = 16 - 12 = 4", font_size=40),
            MathTex(r"f'(x) = 2x - 3", font_size=40),
            MathTex(r"f'(4) = 2 \cdot 4 - 3 = 5", font_size=40, color=ACCENT),
            MathTex(r"y - 4 = 5(x - 4)", font_size=40),
            MathTex(r"y = 5x - 20 + 4 = 5x - 16", font_size=40),
        ]
        panel = VGroup(caps[0], lines[0], caps[1], lines[1], lines[2], caps[2], lines[3], lines[4])
        panel.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        for cap in caps[1:]:
            cap.shift(UP * -0.15)
        fit(panel, 6.2).move_to(RIGHT * 3.6 + DOWN * 0.35)
        answer_box = SurroundingRectangle(lines[4][0][10:], color=ACCENT, buff=0.12, corner_radius=0.06)
        with self.voiceover(
            "La oss bruke det. Vi skal finne tangenten til f av x lik x i andre minus tre x, der x er fire. "
            f"{mark('s1')}Steg én er punktet. f av fire er fire i andre minus tre ganger fire, altså seksten minus "
            f"tolv, som er fire. {mark('p')}Punktet er fire, fire. "
            f"{mark('s2')}Steg to er stigningstallet. f derivert av x er to x minus tre, {mark('s2b')}så f derivert "
            f"av fire er to ganger fire minus tre, altså fem. {mark('s3')}Steg tre: sett inn i formelen. "
            f"y minus fire er lik fem ganger x minus fire. {mark('y')}Ganger du ut parentesen og flytter fire over, "
            "får du y lik fem x minus seksten. Det er tangenten."
        ):
            self.play(Create(axes), Create(graph), FadeIn(label), run_time=1.5)
            self.wait_until_bookmark("s1")
            self.play(FadeIn(caps[0]), Write(lines[0]), run_time=1.5)
            self.wait_until_bookmark("p")
            self.play(GrowFromCenter(dot), FadeIn(point))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(caps[1]), Write(lines[1]))
            self.wait_until_bookmark("s2b")
            self.play(Write(lines[2]))
            self.wait_until_bookmark("s3")
            self.play(FadeIn(caps[2]), Write(lines[3]))
            self.wait_until_bookmark("y")
            self.play(Write(lines[4]))
            self.play(Create(answer_box), Create(line), FadeIn(eq_label))

        check = VGroup(
            Text("Kontroll:", font_size=28, color=GREEN),
            MathTex(r"5 \cdot 4 - 16 = 4 = f(4)", font_size=40, color=GREEN),
        ).arrange(RIGHT, buff=0.25)
        check.next_to(panel, DOWN, 0.45).align_to(panel, LEFT)
        with self.voiceover(
            f"Sjekk alltid svaret. {mark('c')}Sett inn x lik fire i tangentlikningen: fem ganger fire minus seksten "
            f"er fire. Det er akkurat f av fire, så tangenten går gjennom punktet. {mark('g')}Og på grafen ser du "
            "at linja bare så vidt berører kurven der."
        ):
            self.wait_until_bookmark("c")
            self.play(Write(check))
            self.wait_until_bookmark("g")
            self.play(Flash(dot, color=ACCENT, line_length=0.25), Indicate(line, color=ACCENT, scale_factor=1.03))
        self.clear()

    # --- 3 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes, graph, line = example_axes()
        dot = Dot(axes.c2p(4, 4), radius=0.11, color=ACCENT)
        parabola = axes.plot(lambda x: 2 * x * x - 11 * x + 16, x_range=[0.392, 5.108], color=RED, stroke_width=5)
        w1 = MathTex(r"y - 4 = (2x - 3)(x - 4)", font_size=44, color=RED)
        w1b = MathTex(r"y = 2x^2 - 11x + 16", font_size=44, color=RED)
        note = Text("x² gir en parabel, ikke en linje", font_size=26, color=RED)
        ok = MathTex(r"y - 4 = 5(x - 4)", font_size=44, color=GREEN)
        ok_note = Text("stigningstallet er tallet f′(4) = 5", font_size=26, color=GREEN)
        cap1 = Text("Feil: f′(x) i stedet for tallet f′(4)", font_size=28, color=RED)
        right = VGroup(cap1, w1, w1b, note, ok, ok_note).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        cap1.shift(UP * 0.2)
        ok.shift(DOWN * 0.4)
        ok_note.shift(DOWN * 0.4)
        fit(right, 6.2).move_to(RIGHT * 3.6 + DOWN * 0.3)
        with self.voiceover(
            "Den vanligste feilen er å sette inn hele uttrykket for den deriverte, to x minus tre, i stedet for "
            f"tallet f derivert av fire. {mark('w')}Da får du y minus fire er lik to x minus tre, ganger x minus fire. "
            f"{mark('x')}Ganger du ut, får du et ledd med x i andre. {mark('curve')}Det er ikke en rett linje, "
            f"men en parabel. {mark('ok')}Tangenten er en rett linje, så stigningstallet skal være et tall. "
            "Her er det fem."
        ):
            self.play(Create(axes), Create(graph), GrowFromCenter(dot), FadeIn(cap1), run_time=1.2)
            self.wait_until_bookmark("w")
            self.play(Write(w1))
            self.wait_until_bookmark("x")
            self.play(Write(w1b))
            self.wait_until_bookmark("curve")
            self.play(Create(parabola), FadeIn(note), run_time=1.5)
            self.wait_until_bookmark("ok")
            self.play(Write(ok), FadeIn(ok_note), FadeOut(parabola), Create(line.copy().set_color(GREEN)))
        self.clear()

        self.heading(3)
        axes, graph, line = example_axes()
        line.set_color(GREEN)
        dot = Dot(axes.c2p(4, 4), radius=0.11, color=GREEN)
        bad_dot = Dot(axes.c2p(4, 5), radius=0.11, color=RED)
        bad_line = axes.plot(lambda x: 5 * x - 15, x_range=[2.2, 5.4], color=RED, stroke_width=5)
        w2 = MathTex(r"\text{punkt } (4,\ 5)", font_size=44, color=RED)
        w2b = MathTex(r"y - 5 = 5(x - 4)", font_size=44, color=RED)
        w2c = MathTex(r"y = 5x - 15", font_size=44, color=RED)
        c2 = MathTex(r"5 \cdot 4 - 15 = 5 \neq 4", font_size=44, color=RED)
        tip = VGroup(
            MathTex(r"f(a) = \text{høyden}", font_size=40),
            MathTex(r"f'(a) = \text{stigningen}", font_size=40, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        cap2 = Text("Feil: f′(4) brukt som y-verdi", font_size=28, color=RED)
        right = VGroup(cap2, w2, w2b, w2c, c2, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        cap2.shift(UP * 0.2)
        tip.shift(DOWN * 0.3)
        fit(right, 6.2).move_to(RIGHT * 3.6 + DOWN * 0.3)
        with self.voiceover(
            "Den andre feilen er å bruke f derivert av a som y-koordinat til punktet. "
            f"{mark('w')}Da blir punktet fire, fem, og linja blir y lik fem x minus femten. "
            f"{mark('c')}Kontrollen avslører det: fem ganger fire minus femten er fem, ikke fire. "
            f"{mark('g')}Linja har riktig stigning, men ligger én enhet for høyt, og berører ikke grafen. "
            f"{mark('tip')}Skriv derfor opp a, f av a og f derivert av a hver for seg før du setter inn. "
            "f av a er høyden, og f derivert av a er stigningen."
        ):
            self.play(Create(axes), Create(graph), FadeIn(cap2), run_time=1.2)
            self.wait_until_bookmark("w")
            self.play(Write(w2), GrowFromCenter(bad_dot))
            self.play(Write(w2b))
            self.play(Write(w2c))
            self.wait_until_bookmark("c")
            self.play(Write(c2))
            self.wait_until_bookmark("g")
            self.play(Create(bad_line), GrowFromCenter(dot), Create(line), run_time=1.5)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip, shift=UP * 0.15))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        axes, figure, fline = exam_axes()
        VGroup(figure, fline).move_to(LEFT * 3.4 + DOWN * 0.4)
        source = VGroup(
            Text("Eksamen 1T vår 2024 · Del 2 · Oppgave 6", font_size=28, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15)
        # Word for word from the task (bokmål, PDF page 20).
        task = VGroup(
            MarkupText("Den rette linjen som er tegnet i\nkoordinatsystemet ovenfor, er den\n"
                       "deriverte av en funksjon <i>f</i>.", font_size=28),
            MarkupText("Punktet <i>P</i>(1, 2) ligger på grafen til <i>f</i>.", font_size=28),
            MarkupText("Bestem likningen for tangenten til\ngrafen til <i>f</i> i punktet <i>P</i>.\n"
                       "Husk å argumentere for at svaret ditt\ner riktig.", font_size=28),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        frame = SurroundingRectangle(task, color=LINE, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        column = VGroup(source, VGroup(frame, task)).arrange(DOWN, buff=0.4)
        fit(column, 6.4).move_to(RIGHT * 3.4 + DOWN * 0.3)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2024, del 2. "
            f"{mark('g')}Linja i koordinatsystemet er grafen til den deriverte, f derivert. Ikke grafen til f. "
            f"{mark('p')}Punktet P, én, to, ligger på grafen til f. {mark('q')}Du skal bestemme likningen for "
            "tangenten til grafen til f i P, og argumentere for at svaret er riktig. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("g")
            self.play(FadeIn(figure), Create(fline), FadeIn(frame), Write(task[0]), run_time=2)
            self.wait_until_bookmark("p")
            self.play(Write(task[1]))
            self.wait_until_bookmark("q")
            self.play(Write(task[2]), run_time=1.5)
        self.wait(1)

        f_label = MathTex(r"f'", font_size=36).next_to(axes.c2p(5.5, 7), RIGHT, 0.12)
        down = DashedLine(axes.c2p(1, 0), axes.c2p(1, -2), color=ACCENT, dash_length=0.08, stroke_width=4)
        hit = Dot(axes.c2p(1, -2), radius=0.1, color=ACCENT)
        read = MathTex(r"f'(1) = -2", font_size=32, color=ACCENT).next_to(hit, RIGHT, 0.2)
        read.add_background_rectangle(color=BG, opacity=0.85, buff=0.05)
        caps = [Text(t, font_size=24, color=MUTED) for t in ("1  Punktet", "2  Stigningstallet", "3  Sett inn")]
        lines = [
            MathTex(r"P(1,\ 2):\quad a = 1,\ \ f(1) = 2", font_size=40),
            MathTex(r"f'(1) = -2", font_size=40, color=ACCENT),
            MathTex(r"y - 2 = -2(x - 1)", font_size=40),
            MathTex(r"y = -2x + 2 + 2 = -2x + 4", font_size=40),
        ]
        warn = Text("Ikke punktet (1, −2): −2 er stigningstallet", font_size=24, color=RED)
        panel = VGroup(caps[0], lines[0], caps[1], lines[1], warn, caps[2], lines[2], lines[3])
        panel.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        for m in (caps[1], caps[2]):
            m.shift(UP * -0.15)
        for m in (warn, caps[2], lines[2], lines[3]):
            m.shift(UP * -0.15)
        fit(panel, 6.2).move_to(RIGHT * 3.6 + DOWN * 0.35)
        answer_box = SurroundingRectangle(lines[3][0][10:], color=ACCENT, buff=0.12, corner_radius=0.06)
        with self.voiceover(
            f"Vi følger de samme tre stegene. {mark('s1')}Punktet har vi allerede: P er én, to, så a er én, og "
            f"f av én er to. {mark('s2')}Stigningstallet er f derivert av én. Det leser du av på grafen til "
            f"f derivert: {mark('read')}gå til x lik én, og ned til linja. Den går gjennom rutepunktet én, minus to. "
            f"{mark('val')}Så f derivert av én er minus to. {mark('warn')}Pass på: minus to er stigningstallet, "
            f"ikke y-verdien til P. {mark('s3')}Sett inn: y minus to er lik minus to ganger x minus én. "
            f"{mark('y')}Det gir y lik minus to x pluss to pluss to, altså y lik minus to x pluss fire."
        ):
            self.play(FadeOut(VGroup(source, frame, task)), FadeIn(f_label))
            self.wait_until_bookmark("s1")
            self.play(FadeIn(caps[0]), Write(lines[0]))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(caps[1]))
            self.wait_until_bookmark("read")
            self.play(Create(down), run_time=1.2)
            self.play(GrowFromCenter(hit))
            self.wait_until_bookmark("val")
            self.play(FadeIn(read), Write(lines[1]))
            self.wait_until_bookmark("warn")
            self.play(FadeIn(warn, shift=UP * 0.1))
            self.wait_until_bookmark("s3")
            self.play(FadeIn(caps[2]), Write(lines[2]))
            self.wait_until_bookmark("y")
            self.play(Write(lines[3]))
            self.play(Create(answer_box))
        self.clear()

        self.heading(4)
        ax = Axes(
            x_range=[-1, 5, 1], y_range=[-2, 8, 2], x_length=5.6, y_length=5.2,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
        ).shift(LEFT * 3.5 + DOWN * 0.5)
        for n in ax.y_axis.numbers:  # f crosses the y-axis between 4 and 6: keep those numbers readable
            n.add_background_rectangle(color=BG, opacity=1, buff=0.04)
        ax.y_axis.numbers.set_z_index(2)
        fx = ax.plot(lambda x: x * x - 4 * x + 5, x_range=[2 - 7**0.5, 2 + 7**0.5], color=FG, stroke_width=5)
        fx_label = MathTex(r"f(x) = x^2 - 4x + 5", font_size=36).next_to(ax, UP, 0.15)
        tan = ax.plot(lambda x: -2 * x + 4, x_range=[-0.5, 3], color=ACCENT, stroke_width=5)
        p = Dot(ax.c2p(1, 2), radius=0.11, color=ACCENT).set_z_index(1)
        p_label = MathTex(r"P(1,\ 2)", font_size=32, color=ACCENT).next_to(p, UR, 0.1)
        args = VGroup(
            Text("Svar:", font_size=28, color=MUTED),
            MathTex(r"y = -2x + 4", font_size=48, color=ACCENT),
            Text("Gjennom P:", font_size=28, color=MUTED),
            MathTex(r"-2 \cdot 1 + 4 = 2", font_size=40),
            Text("Samme stigning som f i P:", font_size=28, color=MUTED),
            MathTex(r"-2 = f'(1)", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        for i in (2, 4):
            args[i].shift(UP * -0.2)
            args[i + 1].shift(UP * -0.2)
        fit(args, 6.0).move_to(RIGHT * 3.4 + DOWN * 0.2)
        with self.voiceover(
            f"Så må du argumentere. {mark('c1')}Linja går gjennom P, fordi minus to ganger én pluss fire er to. "
            f"{mark('c2')}Og stigningstallet er minus to, akkurat f derivert av én. Linja er altså like bratt som "
            "grafen til f i P. En linje gjennom punktet med den stigningen er tangenten. "
            f"{mark('g')}Vil du se det? Funksjonen f av x lik x i andre minus fire x pluss fem passer: den deriverte "
            f"er to x minus fire, som er linja i oppgaven, og f av én er to. {mark('t')}Og tangenten berører grafen "
            "akkurat i P."
        ):
            self.play(Create(ax), FadeIn(args[:2]), GrowFromCenter(p), FadeIn(p_label), Create(tan))
            self.wait_until_bookmark("c1")
            self.play(FadeIn(args[2]), Write(args[3]), Flash(p, color=ACCENT, line_length=0.25))
            self.wait_until_bookmark("c2")
            self.play(FadeIn(args[4]), Write(args[5]), Indicate(tan, color=ACCENT, scale_factor=1.03))
            self.wait_until_bookmark("g")
            self.play(Create(fx), FadeIn(fx_label), run_time=1.5)
            self.wait_until_bookmark("t")
            self.play(Flash(p, color=ACCENT, line_length=0.25))
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        rule = MathTex(*RULE, font_size=64).shift(UP * 1.5)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Punktet: regn ut f(a)", font_size=28),
            Text("2. Stigningstallet: deriver og regn ut tallet f′(a)", font_size=28),
            Text("3. Sett inn i formelen, og løs for y", font_size=28),
            Text("4. Kontroll: x = a i svaret skal gi f(a)", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            f"Kort oppsummert: tangenten i x lik a trenger et punkt og et stigningstall. {mark('r1')}Punktet er a, "
            f"f av a, {mark('r2')}og stigningstallet er tallet f derivert av a. {mark('r3')}Sett inn i formelen, "
            f"og løs for y. {mark('r4')}Og kontroller svaret: setter du inn x lik a, skal du få f av a. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            for i, r in enumerate(recap, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
