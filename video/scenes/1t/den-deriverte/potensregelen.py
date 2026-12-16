"""Potensregelen · Matematikk 1T · Vekstfart og derivasjon · Den deriverte og tangenter.

Content: server/knowledge_base/1t/vekstfart-og-derivasjon/den-deriverte.md, rule «Potensregelen».
Exam task: Eksamen 1T vår 2024 (MAT1021, LK20), del 2, oppgave 1 d), Utdanningsdirektoratet, PDF page 16.
(The topic file cites del 2, oppgave 6, but that task reads f' off a straight line and never uses the
power rule; 1 d) derives a polynomial by hand.) The solutions are our own. Every number was checked:
(x²)' = 2x gives slopes 2 and 4 at x = 1 and 2; (x³)' = 3x²; (x⁵)' = 5x⁴; (x)' = 1; (x⁻¹)' = −x⁻²;
(2x³ − 4x + 7)' = 6x² − 4; f(x) = x³ gives f(2) = 8, f'(2) = 12; the wrong x² and 3x³ give 4 and 24 at
x = 2; O'(x) = −0,18x + 51,04 and O'(235) = −42,3 + 51,04 = 8,74.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/den-deriverte/potensregelen.py Potensregelen
With voice:            uv run manim -ql scenes/1t/den-deriverte/potensregelen.py Potensregelen
Final:                 uv run manim -qh scenes/1t/den-deriverte/potensregelen.py Potensregelen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"\left(x^{n}\right)' = n x^{n-1}"
# Glyph indices in MathTex(RULE)[0]: 2 is the exponent n, 6 the n in front, 8..10 is n − 1.
EXP, FRONT, LESS = slice(2, 3), slice(6, 7), slice(8, 11)
TOPIC_URL = "enkellaering.no/pensum/1t/vekstfart-og-derivasjon/den-deriverte"
AGENDA = [
    "Hva sier potensregelen?",
    "Flere eksempler",
    "Stigningstall og vekstfart",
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


def tangent(axes: Axes, x0: float, y0: float, slope: float, half: float = 1.6) -> Line:
    """The tangent through (x0, y0), drawn with the same length on screen however steep it is."""
    p = axes.c2p(x0, y0)
    d = axes.c2p(x0 + 1, y0 + slope) - p
    d = d / np.linalg.norm(d) * half
    return Line(p - d, p + d, color=ACCENT, stroke_width=5)


class Potensregelen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.the_rule()
        self.examples()
        self.slope()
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

    # --- intro: a tangent whose slope is the derivative, then the agenda ---------------------

    def intro(self):
        axes = Axes(
            x_range=[-1, 3, 1], y_range=[-2, 8, 2], x_length=6, y_length=5.2,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
        ).shift(LEFT * 3.4 + DOWN * 0.5)
        graph = axes.plot(lambda x: x * x, x_range=[-1, 8**0.5], color=FG, stroke_width=5)
        a = ValueTracker(1)
        line = always_redraw(lambda: tangent(axes, a.get_value(), a.get_value() ** 2, 2 * a.get_value()))
        dot = always_redraw(lambda: Dot(axes.c2p(a.get_value(), a.get_value() ** 2), radius=0.11, color=ACCENT))
        label = MathTex(r"f(x) = x^2", font_size=40)
        readout = always_redraw(
            lambda: MathTex(rf"\text{{stigningstall}} = {2 * a.get_value():.0f}", font_size=36, color=ACCENT)
            .next_to(label, RIGHT, 0.8)
        )
        VGroup(label, readout.copy()).arrange(RIGHT, buff=0.8).next_to(axes, UP, 0.15)

        title = fit(Text("Potensregelen", font_size=80, weight=BOLD), 6.2)
        sub = fit(Text("Matematikk 1T · Vekstfart og derivasjon", font_size=26, color=MUTED), 6.2)
        formula = MathTex(RULE, font_size=56)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, line, dot, label, right, brand)

        derived = MathTex(r"f'(x) = 2x", font_size=40, color=ACCENT)
        with self.voiceover(
            f"Hvor bratt er grafen til x i andre akkurat her, der x er én? {mark('t')}Svaret er stigningstallet "
            "til tangenten, den rette linja som bare så vidt berører grafen i punktet. Her er det to. "
            f"{mark('move')}Flytter du punktet til x lik to, blir tangenten brattere, og stigningstallet blir fire. "
            f"{mark('rule')}Stigningstallet er hele tiden to ganger x. Det er den deriverte: f derivert av x er lik "
            f"to x. {mark('f')}Og den finner du på et par sekunder med potensregelen."
        ):
            self.play(Flash(dot, color=ACCENT, line_length=0.25), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(Indicate(line, color=ACCENT, scale_factor=1.05), FadeIn(readout))
            self.wait_until_bookmark("move")
            self.play(a.animate.set_value(2), run_time=2.5)
            self.wait_until_bookmark("rule")
            derived.move_to(readout)
            readout.clear_updaters()
            self.play(FadeOut(readout), FadeIn(derived, shift=UP * 0.15))
            self.wait_until_bookmark("f")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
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
            f"I denne videoen ser vi først {mark('r1')}hva regelen sier, med et eksempel med en gang. "
            f"{mark('r2')}Så tar vi flere eksempler, også med tall foran og flere ledd, {mark('r3')}og ser hvordan "
            f"den deriverte gir deg stigningstall og vekstfart. {mark('r4')}Vi går gjennom de vanligste feilene, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, line, dot, label, derived, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier regelen ----------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        rule = MathTex(RULE, font_size=96).shift(DOWN * 0.2)
        arrow = CurvedArrow(
            rule[0][EXP].get_top() + UP * 0.15, rule[0][FRONT].get_top() + UP * 0.15, angle=-TAU / 5, color=ACCENT
        )
        down = Text("ned foran", font_size=28, color=ACCENT).next_to(arrow, UP, 0.15)
        less = Text("én mindre", font_size=28, color=ACCENT).next_to(rule, DOWN, 0.3).set_x(rule[0][LESS].get_x())
        with self.voiceover(
            "Potensregelen sier hvordan du deriverer x opphøyd i et tall n. "
            f"{mark('f')}x opphøyd i n, derivert, er lik n ganger x opphøyd i n minus én. "
            f"{mark('down')}Med ord: du flytter eksponenten ned foran, {mark('minus')}og trekker én fra eksponenten. "
            "Det er hele regelen."
        ):
            self.play(Write(rule), run_time=2)
            self.wait_until_bookmark("f")
            self.play(Circumscribe(rule, color=ACCENT, fade_out=True), run_time=1.2)
            self.wait_until_bookmark("down")
            self.play(rule[0][EXP].animate.set_color(ACCENT), rule[0][FRONT].animate.set_color(ACCENT),
                      Create(arrow), FadeIn(down))
            self.wait_until_bookmark("minus")
            self.play(rule[0][LESS].animate.set_color(ACCENT), FadeIn(less, shift=UP * 0.15))

        lhs = MathTex(r"\left(x^{3}\right)' =", font_size=100)
        start = MathTex(r"x^{3}", font_size=100)
        moved = MathTex(r"3 \cdot x^{3-1}", font_size=100)
        done = MathTex(r"3x^{2}", font_size=100)
        VGroup(lhs, moved).arrange(RIGHT, buff=0.3).shift(DOWN * 0.6)
        start.next_to(lhs, RIGHT, 0.3)
        done.next_to(lhs, RIGHT, 0.3)
        moved[0][0].set_color(ACCENT)
        moved[0][4:6].set_color(ACCENT)
        with self.voiceover(
            f"Se hvordan det virker på x i tredje. {mark('down')}Treeren flyttes ned foran. "
            f"{mark('sub')}Så trekker du én fra eksponenten: tre minus én er to. "
            f"{mark('res')}Den deriverte av x i tredje er altså tre x i andre."
        ):
            self.play(FadeOut(VGroup(arrow, down, less)), rule.animate.scale(0.5).to_edge(UP, buff=1.2))
            self.play(Write(lhs), FadeIn(start))
            self.wait_until_bookmark("down")
            self.play(
                TransformFromCopy(start[0][1], moved[0][0], path_arc=-PI / 2),
                ReplacementTransform(start[0][0], moved[0][2]),
                ReplacementTransform(start[0][1], moved[0][3]),
                FadeIn(moved[0][1]),
                run_time=1.5,
            )
            self.wait_until_bookmark("sub")
            self.play(FadeIn(moved[0][4:6], shift=LEFT * 0.1))
            self.wait_until_bookmark("res")
            self.play(
                ReplacementTransform(moved[0][0], done[0][0]),
                FadeOut(moved[0][1]),
                ReplacementTransform(moved[0][2], done[0][1]),
                ReplacementTransform(moved[0][3:6], done[0][2]),
            )
            self.play(Create(SurroundingRectangle(VGroup(lhs, done), color=ACCENT, buff=0.3, corner_radius=0.1)))
        self.clear()

    # --- 2 · flere eksempler -------------------------------------------------------------------

    def examples(self):
        self.section(2)
        rows = VGroup(
            MathTex(r"\left(x^5\right)' = 5x^4", font_size=52),
            MathTex(r"\left(x^2\right)' = 2x^1 = 2x", font_size=52),
            MathTex(r"(x)' = \left(x^1\right)' = 1 \cdot x^0 = 1", font_size=52),
            MathTex(r"\left(\frac{1}{x}\right)' = \left(x^{-1}\right)' = -1 \cdot x^{-2} = -\frac{1}{x^2}", font_size=52),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).shift(DOWN * 0.3)
        with self.voiceover(
            f"Noen flere. {mark('r1')}x i femte: femmeren ned foran, og fem minus én er fire. Fem x i fjerde. "
            f"{mark('r2')}x i andre gir to x i første, som vi bare skriver to x. Det er stigningstallet du så på "
            f"grafen i starten. {mark('r3')}Og x alene? Det er x i første. Eneren ned foran, og én minus én er null. "
            "x opphøyd i null er én, så den deriverte av x er én. Det gir mening: linja y lik x har stigningstall én overalt. "
            f"{mark('r4')}Regelen virker også når eksponenten er negativ. Én delt på x er x opphøyd i minus én. "
            "Minus én ned foran, og minus én minus én er minus to. Svaret er minus én delt på x i andre."
        ):
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(Write(row), run_time=1.5)
        self.clear()

        self.heading(2)
        f = MathTex(r"f(x) = 2x^3 - 4x + 7", font_size=60)
        step = MathTex(r"f'(x) = 2 \cdot 3x^2 - 4 \cdot 1 + 0", font_size=60)
        res = MathTex(r"f'(x) = 6x^2 - 4", font_size=60)
        VGroup(f, step, res).arrange(DOWN, aligned_edge=LEFT, buff=1.4).shift(UP * 0.1)
        res_box = SurroundingRectangle(res, color=ACCENT, buff=0.2, corner_radius=0.08)
        # Glyphs in step[0]: 0..5 is f'(x) =, 6..10 is 2·3x², 11..14 is −4·1, 15..16 is +0.
        parts = (step[0][6:11], step[0][11:15], step[0][15:17])
        notes = VGroup(
            Text("tallet foran\nblir stående", font_size=24, color=MUTED),
            MathTex(r"(x)' = 1", font_size=34, color=MUTED),
            Text("konstant\nblir 0", font_size=24, color=MUTED),
        )
        for note, part in zip(notes, parts):
            note.next_to(part, DOWN, 0.25)
        with self.voiceover(
            "Som oftest skal du derivere et helt uttrykk, ikke bare én potens. "
            "Ta f av x lik to x i tredje minus fire x pluss sju. "
            f"{mark('k')}Tallet foran blir bare stående: to ganger tre x i andre. "
            f"{mark('x')}Fire x gir fire ganger én, "
            f"{mark('c')}og sjutallet forsvinner. Et tall alene endrer seg ikke, så den deriverte er null. "
            f"{mark('res')}Til sammen: f derivert av x er seks x i andre minus fire."
        ):
            self.play(Write(f))
            self.wait_until_bookmark("k")
            self.play(Write(step[0][0:11]), FadeIn(notes[0]))
            self.wait_until_bookmark("x")
            self.play(Write(step[0][11:15]), FadeIn(notes[1]))
            self.wait_until_bookmark("c")
            self.play(Write(step[0][15:17]), FadeIn(notes[2]))
            self.wait_until_bookmark("res")
            self.play(Write(res), Create(res_box))
        self.clear()

    # --- 3 · stigningstall og vekstfart -------------------------------------------------------

    def slope(self):
        self.section(3)
        axes = Axes(
            x_range=[-1, 3, 1], y_range=[-4, 16, 4], x_length=5.6, y_length=5.2,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 22},
        ).shift(LEFT * 3.5 + DOWN * 0.6)
        graph = axes.plot(lambda x: x**3, x_range=[-1, 16 ** (1 / 3)], color=FG, stroke_width=5)
        label = MathTex(r"f(x) = x^3", font_size=40).next_to(axes, UP, 0.15)
        dot = Dot(axes.c2p(2, 8), radius=0.11, color=ACCENT)
        point = MathTex(r"(2,\ 8)", font_size=32, color=ACCENT).next_to(dot, LEFT, 0.25)
        line = tangent(axes, 2, 8, 12, half=1.9)

        d = MathTex(r"f'(x) = 3x^2", font_size=48)
        two = MathTex(r"f'(2) = 3 \cdot 2^2 = 12", font_size=48)
        right = VGroup(d, two).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 3.3 + UP * 1.4)
        two_box = SurroundingRectangle(two, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Hva bruker du den deriverte til? {mark('g')}Her er grafen til f av x lik x i tredje. "
            f"{mark('d')}Med potensregelen er f derivert av x lik tre x i andre. "
            f"{mark('two')}Setter du inn x lik to, får du tre ganger to i andre, altså tolv. "
            f"{mark('t')}Og tolv er akkurat stigningstallet til tangenten i punktet to, åtte."
        ):
            self.wait_until_bookmark("g")
            self.play(Create(axes), Create(graph), FadeIn(label), run_time=1.5)
            self.wait_until_bookmark("d")
            self.play(Write(d))
            self.wait_until_bookmark("two")
            self.play(Write(two), Create(two_box))
            self.wait_until_bookmark("t")
            self.play(GrowFromCenter(dot), FadeIn(point), Create(line))

        means = VGroup(
            Text("= stigningstallet til tangenten", font_size=28, color=MUTED),
            Text("= den momentane vekstfarten", font_size=28, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(two_box, DOWN, 0.5).align_to(two, LEFT)
        unit = VGroup(
            Text("x i sekunder, f i meter:", font_size=26, color=MUTED),
            Text("12 meter per sekund", font_size=26, color=FG),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(means, DOWN, 0.6).align_to(two, LEFT)
        with self.voiceover(
            "Det er dette den deriverte forteller: f derivert av a er stigningstallet til tangenten der x er a. "
            f"{mark('v')}Det kalles også den momentane vekstfarten, altså hvor fort f vokser akkurat i det punktet. "
            f"{mark('unit')}Er x tid i sekunder og f en strekning i meter, betyr tolv en fart på tolv meter per "
            "sekund, akkurat da."
        ):
            self.play(FadeIn(means[0], shift=UP * 0.15))
            self.wait_until_bookmark("v")
            self.play(FadeIn(means[1], shift=UP * 0.15))
            self.wait_until_bookmark("unit")
            self.play(FadeIn(unit, shift=UP * 0.15))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        w1 = MathTex(r"\left(x^3\right)' = x^2", font_size=56, color=RED)
        w2 = MathTex(r"\left(x^3\right)' = 3x^3", font_size=56, color=RED)
        ok = MathTex(r"\left(x^3\right)' = 3x^2", font_size=56, color=GREEN)
        left = VGroup(w1, w2, ok).arrange(DOWN, aligned_edge=LEFT, buff=0.9).move_to(LEFT * 2.6 + DOWN * 0.2)
        checks = VGroup(
            MathTex(r"x = 2:\quad 2^2 = 4", font_size=44, color=MUTED),
            MathTex(r"x = 2:\quad 3 \cdot 2^3 = 24", font_size=44, color=MUTED),
            MathTex(r"x = 2:\quad 3 \cdot 2^2 = 12", font_size=44, color=GREEN),
        )
        for c, row in zip(checks, left):
            c.next_to(row, RIGHT, 0).set_x(1.2, direction=LEFT)
        with self.voiceover(
            "Den vanligste feilen er å trekke én fra eksponenten, men glemme å flytte den ned foran. "
            f"Da blir x i tredje derivert til x i andre. {mark('c1')}Sjekk med x lik to: det gir fire, "
            f"men tangenten vi tegnet hadde stigningstall tolv. {mark('w2')}Den motsatte feilen er å flytte treeren "
            "ned, men glemme å trekke fra én. Tre x i tredje gir tjuefire i x lik to. Også feil. "
            f"{mark('ok')}Du må gjøre begge deler: tre x i andre. Det gir tolv, akkurat som tangenten."
        ):
            self.play(Write(w1))
            self.wait_until_bookmark("c1")
            self.play(Write(checks[0]))
            self.play(Create(Cross(w1, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("w2")
            self.play(Write(w2))
            self.play(Write(checks[1]))
            self.play(Create(Cross(w2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("ok")
            self.play(Write(ok), Write(checks[2]))
            self.play(Create(SurroundingRectangle(VGroup(ok, checks[2]), color=GREEN, buff=0.2)))
        self.clear()

        self.heading(4)
        wrong = MathTex(r"\left(x^{-1}\right)' = -1 \cdot x^{0} = -1", font_size=56, color=RED)
        right = MathTex(r"\left(x^{-1}\right)' = -1 \cdot x^{-2} = -\frac{1}{x^2}", font_size=56, color=GREEN)
        tip = MathTex(r"-1 - 1 = -2", font_size=44, color=MUTED)
        VGroup(wrong, right, tip).arrange(DOWN, buff=0.8).shift(DOWN * 0.1)
        with self.voiceover(
            f"Pass også på når eksponenten er negativ. {mark('wrong')}Mange regner minus én minus én til null, "
            f"og får x opphøyd i null. {mark('right')}Men én mindre enn minus én er minus to. "
            f"{mark('tip')}Tenk på tallinja: du går ett steg til venstre. "
            "Den deriverte av én delt på x er minus én delt på x i andre."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2024 · Del 2 · Oppgave 1", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # Word for word from the task (bokmål, PDF page 16): the model from a), then d).
        task = VGroup(
            Text("… funksjonen O gitt ved", font_size=30),
            MathTex(r"O(x) = -0{,}09x^2 + 51{,}04x - 2776{,}98", font_size=46),
            Text(
                "er en god modell for hvor stort overskuddet en uke blir\n"
                "når kantinen produserer og selger x bagetter i løpet av uken.",
                font_size=30,
            ),
            Text(
                "d) Bestem den momentane vekstfarten når x = 235.\n"
                "Gi en praktisk tolkning av svaret du får.",
                font_size=30,
            ),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        task[1].set_x(task.get_x())
        fit(task, config.frame_width - 2.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2024, del 2. "
            f"{mark('task')}En kantine selger bagetter, og overskuddet i kroner for en uke er gitt ved "
            "andregradsfunksjonen O av x, der x er antall bagetter. "
            f"{mark('d')}Oppgave d: Bestem den momentane vekstfarten når x er lik to hundre og trettifem. "
            "Gi en praktisk tolkning av svaret du får. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[:3]), run_time=2.5)
            self.wait_until_bookmark("d")
            self.play(Write(task[3]), run_time=1.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        rows = [
            (MathTex(r"O'(x) = -0{,}09 \cdot 2x + 51{,}04 \cdot 1 - 0", font_size=48),
             "Momentan vekstfart er den deriverte, så vi deriverer O ledd for ledd. x i andre blir to x, og tallet "
             "foran blir stående. x blir én, og konstantleddet forsvinner."),
            (MathTex(r"O'(x) = -0{,}18x + 51{,}04", font_size=48),
             "Minus null komma null ni ganger to er minus null komma atten. Så O derivert av x er minus null komma "
             "atten x, pluss femtien komma null fire."),
            (MathTex(r"O'(235) = -0{,}18 \cdot 235 + 51{,}04 = -42{,}3 + 51{,}04 = 8{,}74", font_size=48),
             "Nå setter vi inn to hundre og trettifem. Minus null komma atten ganger to hundre og trettifem er "
             "minus førtito komma tre. Pluss femtien komma null fire gir åtte komma sju fire."),
        ]
        stack = VGroup(*(r[0] for r in rows)).arrange(DOWN, buff=0.6, aligned_edge=LEFT).next_to(UP * 2.4, DOWN, 0)
        fit(stack, config.frame_width - 1.5).set_x(0)
        for eq, speech in rows:
            with self.voiceover(speech):
                self.play(Write(eq), run_time=1.6)
        cas = Text("Del 2: du kan gjerne kontrollere svaret med CAS.", font_size=26, color=MUTED)
        cas.next_to(stack, DOWN, 0.8)
        with self.voiceover("Dette er del 2, så du kan gjerne kontrollere svaret med CAS. "
                            "Men med potensregelen klarer du det fint for hånd."):
            self.play(FadeIn(cas))
        self.clear()

        axes = Axes(
            x_range=[0, 300, 50], y_range=[0, 5000, 1000], x_length=6.2, y_length=4.4,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 20,
                         "decimal_number_config": {"num_decimal_places": 0, "group_with_commas": False}},
        ).shift(LEFT * 3.1 + DOWN * 0.2)
        o = lambda x: -0.09 * x * x + 51.04 * x - 2776.98  # noqa: E731
        graph = axes.plot(o, x_range=[80, 300], color=FG, stroke_width=4)
        x_cap = Text("bagetter", font_size=20, color=MUTED).next_to(axes.x_axis, DOWN, 0.5).align_to(axes.x_axis, RIGHT)
        y_cap = Text("kroner", font_size=20, color=MUTED).next_to(axes.y_axis, UP, 0.15)
        dot = Dot(axes.c2p(235, o(235)), radius=0.1, color=ACCENT)
        line = tangent(axes, 235, o(235), 8.74, half=1.4)
        answer = MathTex(r"O'(235) = 8{,}74", font_size=52)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        unit = Text("kroner per bagett", font_size=28, color=ACCENT)
        meaning = Text(
            "Når kantinen selger 235 bagetter\ni uka, øker overskuddet med\nomtrent 8,74 kr per ekstra bagett.",
            font_size=26, line_spacing=1.2,
        )
        right = VGroup(VGroup(answer_box, answer), unit, meaning).arrange(DOWN, buff=0.45)
        right.move_to(RIGHT * 3.5 + UP * 0.2)
        with self.voiceover(
            f"Så til tolkningen. {mark('unit')}O måles i kroner og x i bagetter, så enheten er kroner per bagett. "
            f"{mark('tolk')}Når kantinen selger to hundre og trettifem bagetter i uka, øker overskuddet med omtrent "
            f"åtte kroner og syttifire øre for hver ekstra bagett de selger. {mark('graph')}Det ser du på grafen "
            "også: tangenten i x lik to hundre og trettifem stiger litt. Overskuddet øker fortsatt, men sakte, "
            "for toppen er ikke langt unna."
        ):
            self.play(Create(axes), FadeIn(x_cap, y_cap), Create(graph), Write(answer), Create(answer_box),
                      run_time=2)
            self.wait_until_bookmark("unit")
            self.play(FadeIn(unit, shift=UP * 0.15))
            self.wait_until_bookmark("tolk")
            self.play(FadeIn(meaning), run_time=1.2)
            self.wait_until_bookmark("graph")
            self.play(GrowFromCenter(dot), Create(line))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(RULE, font_size=72).shift(UP * 1.4)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Flytt eksponenten ned foran", font_size=28),
            Text("2. Trekk 1 fra eksponenten", font_size=28),
            Text("3. Tall foran blir stående, konstantledd blir 0", font_size=28),
            Text("4. f′(a) er stigningstallet til tangenten i x = a", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: når du deriverer x opphøyd i n, flytter du eksponenten ned foran og trekker én fra "
            "eksponenten. Tall foran blir stående, og konstantledd forsvinner. Og f derivert av a er "
            "stigningstallet til tangenten, den momentane vekstfarten i x lik a. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
