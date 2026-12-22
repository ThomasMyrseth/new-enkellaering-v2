"""Gjennomsnittlig vekstfart · Matematikk 1T · Vekstfart og derivasjon · Gjennomsnittlig vekstfart.

Content: server/knowledge_base/1t/vekstfart-og-derivasjon/gjennomsnittlig-vekstfart.md, rule «Gjennomsnittlig
vekstfart», with the slope-through-two-points rule and the key points on units, negative answers, endpoints only
and programs.
Exam task: Eksamen 1T vår 2024 (MAT1021, LK20), del 1, oppgave 4, Utdanningsdirektoratet, PDF page 14.
(The topic file rewrites it with other numbers; the video shows Ada's original program.) The solutions are our
own. Every number was checked with sympy: f(x) = x² − 2x gives f(4) = 16 − 8 = 8, f(1) = 1 − 2 = −1,
8 − (−1) = 9, 4 − 1 = 3, 9/3 = 3; the secant y = 3x − 4 goes through (1, −1), (4, 8) and the step triangle
(2, 2) to (3, 5); f'(1) = 0 and f'(4) = 6 (flat and steep); f(1 + √11) = 10 (plot range); mistakes:
(−1 − 8)/3 = −3, (−1 − 8)/(1 − 4) = 3, 8 − 1 = 7 gives 7/3, 8 − (−1) = 8 + 1 = 9; x² − 4x has f(0) = f(4) = 0,
average 0, minimum f(2) = −4; pool (1100 − 300)/(30 − 10) = 800/20 = 40; car (180 000 − 300 000)/(2024 − 2020)
= −120 000/4 = −30 000; exam: x² − 3x + 7 gives f(5) = 25 − 15 + 7 = 17, f(0) = 7, (17 − 7)/(5 − 0) = 10/5 = 2,
the secant y = 2x + 7, minimum f(3/2) = 19/4, and running the program prints 2.0.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/gjennomsnittlig-vekstfart/gjennomsnittlig_vekstfart.py GjennomsnittligVekstfart
Both passes:           ./render.sh scenes/1t/gjennomsnittlig-vekstfart/gjennomsnittlig_vekstfart.py GjennomsnittligVekstfart [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"\frac{\Delta y}{\Delta x} = \frac{f(b) - f(a)}{b - a}"
TOPIC_URL = "enkellaering.no/pensum/1t/vekstfart-og-derivasjon/gjennomsnittlig-vekstfart"
AGENDA = [
    "Hva er gjennomsnittlig vekstfart?",
    "Stigningstallet til sekanten",
    "Enhet og tolkning",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Ada's program, word for word from the exam (PDF page 14), with its line numbers.
PROGRAM = [
    "def f(x):",
    "    return x ** 2 - 3 * x + 7",
    "",
    "a = 0",
    "b = 5",
    "",
    "v = (f(b) - f(a))/ (b - a)",
    "",
    "print(v)",
]
CODE_FONT = "Menlo"


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def f(x: float) -> float:
    return x * x - 2 * x


def secant(axes: Axes, p: tuple, q: tuple, before: float = 0.15, after: float = 0.15) -> Line:
    """The line through two graph points, drawn a little past both (fractions of the gap between them)."""
    a, b = axes.c2p(*p), axes.c2p(*q)
    return Line(a - (b - a) * before, b + (b - a) * after, color=ACCENT, stroke_width=5)


def triangle(axes: Axes, p: tuple, q: tuple) -> VGroup:
    """Δx along the bottom from p, then Δy up to q."""
    corner = axes.c2p(q[0], p[1])
    return VGroup(
        DashedLine(axes.c2p(*p), corner, color=MUTED, stroke_width=4),
        DashedLine(corner, axes.c2p(*q), color=MUTED, stroke_width=4),
    )


def program() -> tuple[VGroup, Text, list[VGroup]]:
    """Ada's program in a code card, and the glyphs of each code line (without its number)."""
    src = "\n".join(f"{i}  {line}" for i, line in enumerate(PROGRAM, 1))
    code = Text(src, font=CODE_FONT, font_size=22, disable_ligatures=True, line_spacing=1.1)
    lines, start = [], 0  # Text keeps one glyph per character of src, spaces and newlines included
    for i, line in enumerate(src.split("\n")):
        code[start].set_color(MUTED)  # the line number
        lines.append(VGroup(*(code[start + k] for k in range(3, len(line)) if not line[k].isspace())))
        start += len(line) + 1
    code.set_z_index(1)  # above the yellow line marker
    card = SurroundingRectangle(code, color=LINE, buff=0.3, corner_radius=0.1, fill_color=LINE, fill_opacity=0.35)
    return VGroup(card, code), code, lines


def highlight(glyphs: Mobject) -> Mobject:
    return SurroundingRectangle(glyphs, color=FILL, buff=0.08, stroke_width=0, fill_color=FILL, fill_opacity=0.8)


class GjennomsnittligVekstfart(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.secant_slope()
        self.units()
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

    def example_graph(self) -> tuple[Axes, VGroup, Dot, Dot]:
        """f(x) = x² − 2x with the points (1, −1) and (4, 8): the example of the intro and chapters 1–2."""
        axes = Axes(
            x_range=[-1, 5, 1], y_range=[-2, 10, 2], x_length=6, y_length=5.2,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
            x_axis_config={"numbers_to_exclude": [1]},  # under the dot at (1, −1)
        ).shift(LEFT * 3.4 + DOWN * 0.5)
        graph = axes.plot(f, x_range=[-0.8, 1 + 11**0.5], color=FG, stroke_width=5)
        label = MathTex(r"f(x) = x^2 - 2x", font_size=40).next_to(axes, UP, 0.15)
        p = Dot(axes.c2p(1, -1), radius=0.11, color=ACCENT)
        q = Dot(axes.c2p(4, 8), radius=0.11, color=ACCENT)
        return axes, VGroup(axes, graph, label), p, q

    # --- intro: two points on a curve and the line through them, then the agenda ---------------

    def intro(self):
        axes, plot, p, q = self.example_graph()
        label = plot[2]
        p_lab = MathTex(r"(1,\ -1)", font_size=32, color=ACCENT).next_to(p, DR, 0.1)
        q_lab = MathTex(r"(4,\ 8)", font_size=32, color=ACCENT).next_to(q, UL, 0.1)
        line = secant(axes, (1, -1), (4, 8), before=0.08, after=0.2)
        readout = MathTex(r"\text{stigningstall} = 3", font_size=36, color=ACCENT)
        VGroup(label, readout).arrange(RIGHT, buff=0.8).next_to(axes, UP, 0.15)

        title = fit(Text("Gjennomsnittlig vekstfart", font_size=64, weight=BOLD), 6.4)
        sub = fit(Text("Matematikk 1T · Vekstfart og derivasjon", font_size=26, color=MUTED), 6.2)
        formula = MathTex(RULE, font_size=50)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(plot, right, brand)

        with self.voiceover(
            f"Her er grafen til en funksjon f. {mark('p')}Der x er én, er f av x lik minus én, "
            f"{mark('q')}og der x er fire, er f av x lik åtte. {mark('t')}Hvor fort vokser f mellom de to punktene? "
            f"{mark('sec')}Trekk en rett linje gjennom "
            f"de to punktene. {mark('res')}Stigningstallet til linja er tre. Det betyr at f i gjennomsnitt vokser med "
            f"tre for hver enhet x øker. {mark('f')}Det tallet heter den gjennomsnittlige vekstfarten, og du finner "
            "det med én brøk."
        ):
            self.wait_until_bookmark("p")
            self.play(GrowFromCenter(p), FadeIn(p_lab))
            self.wait_until_bookmark("q")
            self.play(GrowFromCenter(q), FadeIn(q_lab))
            self.wait_until_bookmark("t")
            self.play(Indicate(plot[1], color=ACCENT, scale_factor=1.02), run_time=1.5)
            self.wait_until_bookmark("sec")
            self.play(Create(line), run_time=1.2)
            self.wait_until_bookmark("res")
            self.play(FadeIn(readout, shift=UP * 0.15))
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
            f"Først ser vi {mark('r1')}hva gjennomsnittlig vekstfart er, {mark('r2')}så hvorfor det er "
            f"stigningstallet til sekanten, {mark('r3')}og hvordan du svarer med enhet og tolkning. {mark('r4')}Vi går "
            f"gjennom de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave med et Python-program, "
            f"{mark('r6')}og oppsummerer."
        ):
            self.play(
                FadeOut(VGroup(plot, p, q, p_lab, q_lab, line, readout, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er gjennomsnittlig vekstfart ---------------------------------------------------

    def what_it_is(self):
        self.section(1)
        rule = MathTex(RULE, font_size=80).shift(UP * 1.3)
        delta = Text("Δ betyr «endring i»", font_size=30, color=MUTED).next_to(rule, DOWN, 0.5)
        dy = VGroup(MathTex(r"\Delta y = f(b) - f(a)", font_size=48),
                    Text("endring i funksjonsverdi", font_size=28, color=MUTED))
        dx = VGroup(MathTex(r"\Delta x = b - a", font_size=48), Text("endring i x", font_size=28, color=MUTED))
        neq = VGroup(MathTex(r"a \neq b", font_size=48), Text("ellers deler du på null", font_size=28, color=MUTED))
        rows = VGroup(dy, dx, neq)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(delta, DOWN, 0.55)
        column = max(r[0].get_right()[0] for r in rows) + 0.6
        for r in rows:  # the notes in one column
            r[1].next_to(r[0], RIGHT).set_x(column, direction=LEFT)
        rows.set_x(0)
        with self.voiceover(
            "Den gjennomsnittlige vekstfarten til f fra x lik a til x lik b er delta y delt på delta x. "
            f"{mark('d')}Delta er en gresk bokstav, og betyr «endring i». {mark('dy')}Delta y er f av b minus f av a, "
            f"altså hvor mye funksjonsverdien endrer seg. {mark('dx')}Delta x er b minus a, hvor mye x endrer seg. "
            f"{mark('per')}Brøken gir endringen per enhet x, i gjennomsnitt over hele intervallet. "
            f"{mark('neq')}Og a og b må være forskjellige, ellers deler du på null."
        ):
            self.play(Write(rule), run_time=2)
            self.wait_until_bookmark("d")
            self.play(FadeIn(delta, shift=UP * 0.15))
            self.wait_until_bookmark("dy")
            self.play(Write(dy[0]), FadeIn(dy[1]))
            self.wait_until_bookmark("dx")
            self.play(Write(dx[0]), FadeIn(dx[1]))
            self.wait_until_bookmark("per")
            self.play(Circumscribe(rule, color=ACCENT, fade_out=True), run_time=1.5)
            self.wait_until_bookmark("neq")
            self.play(Write(neq[0]), FadeIn(neq[1]))
        self.clear()

        head = self.heading(1)
        axes, plot, p, q = self.example_graph()
        legs = triangle(axes, (1, -1), (4, 8))
        dx_lab = MathTex(r"\Delta x = 3", font_size=32).next_to(legs[0], DOWN, 0.15)
        dy_lab = MathTex(r"\Delta y = 9", font_size=32).next_to(legs[1], RIGHT, 0.15)
        f4 = MathTex(r"f(4) = 4^2 - 2 \cdot 4 = 8", font_size=44)
        f1 = MathTex(r"f(1) = 1^2 - 2 \cdot 1 = -1", font_size=44)
        frac = MathTex(r"\frac{f(4) - f(1)}{4 - 1}", font_size=44)
        step = MathTex(r"= \frac{8 - (-1)}{3}", font_size=44)
        res = MathTex(r"= \frac{9}{3} = 3", font_size=44)
        right = VGroup(f4, f1, VGroup(frac, step).arrange(RIGHT, buff=0.2), res)
        right.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 3.5 + UP * 0.1)
        res.next_to(step, DOWN, 0.5, LEFT)
        res_box = SurroundingRectangle(res, color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            "Tilbake til grafen fra starten: f av x lik x i andre minus to x, fra x lik én til x lik fire. "
            f"{mark('f4')}f av fire er seksten minus åtte, altså åtte. {mark('f1')}Så f av én: én minus to er minus én. {mark('frac')}Sett inn i brøken: f av fire "
            f"minus f av én, delt på fire minus én. {mark('dy')}Oppe får du åtte minus minus én, som er ni. Det er "
            f"delta y: grafen stiger ni. {mark('dx')}Nede får du tre. Det er delta x: tre steg bortover. "
            f"{mark('res')}Ni delt på tre er tre. Den gjennomsnittlige vekstfarten er tre."
        ):
            self.play(Create(plot[0]), Create(plot[1]), FadeIn(plot[2]), run_time=1.5)
            self.wait_until_bookmark("f4")
            self.play(Write(f4), GrowFromCenter(q))
            self.wait_until_bookmark("f1")
            self.play(Write(f1), GrowFromCenter(p))
            self.wait_until_bookmark("frac")
            self.play(Write(frac))
            self.wait_until_bookmark("dy")
            self.play(Write(step), Create(legs[1]), FadeIn(dy_lab))
            self.wait_until_bookmark("dx")
            self.play(Create(legs[0]), FadeIn(dx_lab))
            self.wait_until_bookmark("res")
            self.play(Write(res), Create(res_box))
        # Chapter 2 goes on with the same graph.
        self.keep = VGroup(axes, plot, p, q, legs, dx_lab, dy_lab)
        self.play(FadeOut(VGroup(head, right, res_box)), run_time=0.6)

    # --- 2 · stigningstallet til sekanten -----------------------------------------------------------

    def secant_slope(self):
        axes, plot, p, q, legs, dx_lab, dy_lab = self.keep
        self.section(2)
        line = secant(axes, (1, -1), (4, 8), before=0.08, after=0.2)
        name = Text("sekant", font_size=28, color=ACCENT).next_to(axes.c2p(2.6, 3.8), LEFT, 0.2)
        slope = MathTex(r"a = \frac{y_2 - y_1}{x_2 - x_1}", font_size=48)
        same = MathTex(r"\frac{f(b) - f(a)}{b - a}", font_size=48)
        same_note = Text("samme brøk", font_size=26, color=MUTED)
        top = VGroup(slope, VGroup(same_note, same).arrange(RIGHT, buff=0.3)).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        top.move_to(RIGHT * 3.5 + UP * 1.4)
        small = triangle(axes, (2, 2), (3, 5)).set_color(ACCENT)
        one = MathTex("1", font_size=30, color=ACCENT).next_to(small[0], DOWN, 0.1)
        three = MathTex("3", font_size=30, color=ACCENT).next_to(small[1], RIGHT, 0.1)
        per = Text("3 opp for hvert steg mot høyre", font_size=26).next_to(top, DOWN, 0.6, LEFT)
        flat = axes.plot(f, x_range=[0.4, 1.6], color=FILL, stroke_width=16).set_z_index(-1)
        steep = axes.plot(f, x_range=[3.7, 4.3], color=FILL, stroke_width=16).set_z_index(-1)
        notes = VGroup(
            Text("ved x = 1: nesten flat", font_size=26, color=MUTED),
            Text("ved x = 4: bratt", font_size=26, color=MUTED),
            Text("i gjennomsnitt: 3 per steg", font_size=26, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(per, DOWN, 0.5, LEFT)
        with self.voiceover(
            f"Linja gjennom de to punktene kaller vi en sekant. {mark('slope')}Den gjennomsnittlige vekstfarten er "
            f"stigningstallet til sekanten. {mark('a')}Du kjenner formelen for stigningstallet gjennom to punkter: "
            f"y to minus y én, delt på x to minus x én. {mark('same')}Det er samme brøk, med f av a og f av b som "
            f"y-verdier. {mark('step')}Sekanten stiger tre for hvert steg mot høyre. "
            f"{mark('flat')}Grafen selv gjør ikke det. Ved x lik én er den nesten flat, {mark('steep')}og ved x lik "
            f"fire er den mye brattere. {mark('avg')}Men i gjennomsnitt over hele intervallet stiger den tre per steg. "
            "Derfor heter det gjennomsnittlig vekstfart."
        ):
            self.play(Create(line), FadeIn(name), run_time=1.2)
            self.wait_until_bookmark("slope")
            self.play(Indicate(line, color=ACCENT, scale_factor=1.04))
            self.wait_until_bookmark("a")
            self.play(Write(slope))
            self.wait_until_bookmark("same")
            self.play(FadeIn(same_note), Write(same))
            self.wait_until_bookmark("step")
            self.play(FadeOut(VGroup(legs, dx_lab, dy_lab)), Create(small), FadeIn(one, three), FadeIn(per))
            self.wait_until_bookmark("flat")
            self.play(FadeIn(flat), FadeIn(notes[0]))
            self.wait_until_bookmark("steep")
            self.play(FadeIn(steep), FadeIn(notes[1]))
            self.wait_until_bookmark("avg")
            self.play(FadeIn(notes[2]), Indicate(line, color=ACCENT, scale_factor=1.04))
        self.clear()

        self.heading(2)
        axes = Axes(
            x_range=[-1, 5, 1], y_range=[-5, 3, 1], x_length=6, y_length=5.2,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
        ).shift(LEFT * 3.4 + DOWN * 0.5)
        graph = axes.plot(lambda x: x * x - 4 * x, x_range=[-0.15, 4.15], color=FG, stroke_width=5)
        label = MathTex(r"f(x) = x^2 - 4x", font_size=40).next_to(axes, UP, 0.15)
        ends = VGroup(Dot(axes.c2p(0, 0), radius=0.11, color=ACCENT), Dot(axes.c2p(4, 0), radius=0.11, color=ACCENT))
        flat_line = secant(axes, (0, 0), (4, 0))
        bottom = Dot(axes.c2p(2, -4), radius=0.1, color=FG)
        bottom_lab = MathTex(r"(2,\ -4)", font_size=32).next_to(bottom, DOWN, 0.2)
        e1 = MathTex(r"f(0) = 0, \quad f(4) = 16 - 16 = 0", font_size=40)
        e2 = MathTex(r"\frac{f(4) - f(0)}{4 - 0} = \frac{0 - 0}{4} = 0", font_size=44)
        e3 = Text("Men f synker til −4 og stiger igjen.", font_size=26)
        e4 = VGroup(Text("Vekstfart i ett punkt:", font_size=26, color=MUTED),
                    MathTex(r"f'(x)", font_size=40, color=ACCENT)).arrange(RIGHT, buff=0.25)
        right = VGroup(e1, e2, e3, e4).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(RIGHT * 3.6 + UP * 0.2)
        fit(right, 6.4)
        with self.voiceover(
            "Men pass på: brøken bruker bare de to endepunktene. Ta en ny funksjon, f av x lik x i andre minus "
            f"fire x, fra x lik null til x lik fire. {mark('ends')}Både f av null og f av fire er null, "
            f"{mark('zero')}så brøken blir null delt på fire, altså null. Sekanten er vannrett. {mark('dip')}Men funksjonen står ikke stille! Den synker til minus fire i x lik to, og stiger "
            f"så opp igjen. {mark('mom')}Vil du vite hvor fort en funksjon endrer seg "
            "i ett bestemt punkt, trenger du den momentane vekstfarten, f derivert av x."
        ):
            self.play(Create(axes), Create(graph), FadeIn(label), run_time=1.5)
            self.wait_until_bookmark("ends")
            self.play(Write(e1), GrowFromCenter(ends[0]), GrowFromCenter(ends[1]))
            self.wait_until_bookmark("zero")
            self.play(Write(e2), Create(flat_line))
            self.wait_until_bookmark("dip")
            self.play(GrowFromCenter(bottom), FadeIn(bottom_lab), FadeIn(e3))
            walker = ends[0].copy()
            self.play(MoveAlongPath(walker, axes.plot(lambda x: x * x - 4 * x, x_range=[0, 4])), run_time=2.5)
            self.wait_until_bookmark("mom")
            self.play(FadeIn(e4, shift=UP * 0.15))
        self.clear()

    # --- 3 · enhet og tolkning ------------------------------------------------------------------

    def units(self):
        self.section(3)
        task = VGroup(
            Text("Et basseng fylles med vann: V(t) liter etter t minutter.", font_size=28),
            MathTex(r"V(10) = 300 \qquad V(30) = 1100", font_size=44),
        ).arrange(DOWN, buff=0.35).to_edge(UP, buff=1.4)
        calc = MathTex(r"\frac{V(30) - V(10)}{30 - 10} = \frac{1100 - 300}{30 - 10} = \frac{800}{20} = 40",
                       font_size=48).next_to(task, DOWN, 0.6)
        fit(calc, config.frame_width - 1.5)
        unit = MathTex(r"\frac{\text{liter}}{\text{minutt}} = \text{liter per minutt}", font_size=40, color=ACCENT)
        unit.next_to(calc, DOWN, 0.45)
        tolk = Text("«Fra 10 til 30 minutter økte vannmengden\ni gjennomsnitt med 40 liter per minutt.»",
                    font_size=30, line_spacing=1.2)
        tolk_box = SurroundingRectangle(tolk, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL,
                                        fill_opacity=0.3)
        VGroup(tolk_box, tolk).next_to(unit, DOWN, 0.5)
        with self.voiceover(
            f"Svaret har alltid en enhet: enheten til y per enhet til x. {mark('task')}Et basseng fylles med vann. V av t er antall liter etter t minutter. "
            f"Etter ti minutter er det tre hundre liter, og etter tretti minutter elleve hundre liter. "
            f"{mark('calc')}Det er åtte hundre liter mer på tjue minutter, og åtte hundre delt på tjue er førti. "
            f"{mark('unit')}Liter delt på minutter gir liter per minutt. "
            f"{mark('tolk')}En god tolkning sier hvilket intervall det gjelder, hva som endrer seg, hvor mye per enhet, "
            "og at det er et gjennomsnitt: Fra ti til tretti minutter økte vannmengden i gjennomsnitt med førti "
            "liter per minutt."
        ):
            self.wait_until_bookmark("task")
            self.play(FadeIn(task[0]), Write(task[1]))
            self.wait_until_bookmark("calc")
            self.play(Write(calc), run_time=2)
            self.wait_until_bookmark("unit")
            self.play(FadeIn(unit, shift=UP * 0.15))
            self.wait_until_bookmark("tolk")
            self.play(FadeIn(tolk_box), FadeIn(tolk), run_time=1.2)
        self.clear()

        self.heading(3)
        task = Text("En bil er verdt 300 000 kr i 2020 og 180 000 kr i 2024.", font_size=28).to_edge(UP, buff=1.4)
        calc = MathTex(r"\frac{180\,000 - 300\,000}{2024 - 2020} = \frac{-120\,000}{4} = -30\,000",
                       font_size=48).next_to(task, DOWN, 0.6)
        neg = Text("minus betyr nedgang", font_size=28, color=MUTED).next_to(calc, DOWN, 0.4)
        right = Text("«Fra 2020 til 2024 sank verdien i gjennomsnitt\nmed 30 000 kr per år.»",
                     font_size=30, line_spacing=1.2, color=GREEN)
        wrong = Text("«Verdien sank med −30 000 kr per år.»", font_size=30, color=RED)
        VGroup(right, wrong).arrange(DOWN, buff=0.6).next_to(neg, DOWN, 0.5)
        with self.voiceover(
            f"Svaret kan også bli negativt. {mark('task')}En bil er verdt tre hundre tusen kroner i totusen og tjue, "
            f"og hundre og åtti tusen kroner i totusen og tjuefire. {mark('calc')}Telleren blir minus hundre og tjue "
            f"tusen, og nevneren fire. Det gir minus tretti tusen. {mark('neg')}Minus betyr at verdien har gått ned. "
            f"{mark('tolk')}Så du sier: Fra totusen og tjue til totusen og tjuefire sank verdien i gjennomsnitt med "
            f"tretti tusen kroner per år. {mark('wrong')}Ikke skriv at den sank med minus tretti tusen. Sank og minus "
            "sammen betyr at den økte."
        ):
            self.wait_until_bookmark("task")
            self.play(FadeIn(task))
            self.wait_until_bookmark("calc")
            self.play(Write(calc), run_time=2)
            self.wait_until_bookmark("neg")
            self.play(FadeIn(neg, shift=UP * 0.15))
            self.wait_until_bookmark("tolk")
            self.play(FadeIn(right), run_time=1.2)
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        rows = VGroup(
            MathTex(r"\frac{f(1) - f(4)}{4 - 1} = \frac{-1 - 8}{3} = -3", font_size=48, color=RED),
            MathTex(r"\frac{f(4) - f(1)}{4 - 1} = \frac{9}{3} = 3", font_size=48, color=GREEN),
            MathTex(r"\frac{f(1) - f(4)}{1 - 4} = \frac{-9}{-3} = 3", font_size=48, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(LEFT * 2.4 + DOWN * 0.3)
        notes = VGroup(
            Text("grafen stiger, så svaret\nmå være positivt", font_size=26, color=MUTED),
            Text("samme rekkefølge\noppe og nede", font_size=26, color=GREEN),
            Text("også riktig", font_size=26, color=MUTED),
        )
        for note, row in zip(notes, rows):
            note.next_to(row, RIGHT, 0).set_x(1.6, direction=LEFT)
        with self.voiceover(
            "Den vanligste feilen er å bytte rekkefølge bare i telleren. "
            f"{mark('w')}Her står f av én minus f av fire oppe, men fire minus én nede. Det gir minus én minus åtte, "
            f"minus ni, delt på tre: minus tre. {mark('why')}Men grafen går fra minus én opp til åtte, så den "
            f"gjennomsnittlige vekstfarten må være positiv. {mark('ok')}Bruk samme rekkefølge oppe og nede. Starter du "
            f"med f av fire oppe, starter du med fire nede, og får tre. {mark('also')}Du kan også starte med én begge "
            "steder. Minus ni delt på minus tre er også tre."
        ):
            self.wait_until_bookmark("w")
            self.play(Write(rows[0]), run_time=1.5)
            self.wait_until_bookmark("why")
            self.play(FadeIn(notes[0]))
            self.play(Create(Cross(rows[0], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("ok")
            self.play(Write(rows[1]), FadeIn(notes[1]))
            self.play(Create(SurroundingRectangle(rows[1], color=GREEN, buff=0.15)))
            self.wait_until_bookmark("also")
            self.play(Write(rows[2]), FadeIn(notes[2]))
        self.clear()

        self.heading(4)
        given = MathTex(r"f(4) = 8, \qquad f(1) = -1", font_size=44, color=MUTED)
        wrong = MathTex(r"f(4) - f(1) = 8 - 1 = 7", font_size=52, color=RED)
        right = MathTex(r"f(4) - f(1) = 8 - (-1) = 8 + 1 = 9", font_size=52, color=GREEN)
        res = MathTex(r"\frac{9}{3} = 3", font_size=52)
        tip = Text("Sett negative tall i parentes.", font_size=28, color=MUTED)
        VGroup(given, wrong, right, res, tip).arrange(DOWN, buff=0.55).shift(DOWN * 0.3)
        wrong_res = MathTex(r"\Rightarrow \frac{7}{3}", font_size=52, color=RED).next_to(wrong, RIGHT, 0.4)
        with self.voiceover(
            f"Den andre feilen er å miste et minustegn. {mark('given')}f av én er minus én. {mark('w')}Skriver du "
            f"åtte minus én, får du sju, og svaret blir sju tredjedeler. {mark('ok')}Sett negative tall i parentes: "
            f"åtte minus parentes minus én. Minus og minus blir pluss, så du får ni, {mark('res')}og ni delt på tre er "
            "tre, som før."
        ):
            self.wait_until_bookmark("given")
            self.play(FadeIn(given))
            self.wait_until_bookmark("w")
            self.play(Write(wrong), FadeIn(wrong_res))
            self.play(Create(Cross(VGroup(wrong, wrong_res), stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("ok")
            self.play(Write(right), FadeIn(tip))
            self.wait_until_bookmark("res")
            self.play(Write(res))
            self.play(Create(SurroundingRectangle(res, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2024 · Del 1 · Oppgave 4", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.25)
        card, code, lines = program()
        # Word for word from the task (bokmål, PDF page 14).
        intro = Text("Ada har laget programmet nedenfor.", font_size=30)
        question = Text("Hvilken verdi skrives ut når Ada kjører programmet, og hva forteller denne verdien?",
                        font_size=30)
        task = VGroup(intro, card, question).arrange(DOWN, buff=0.3)
        fit(task, config.frame_width - 1.6).next_to(source, DOWN, 0.35)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2024, del 1, uten hjelpemidler. "
            f"{mark('task')}Ada har laget et kort Python-program. {mark('q')}Hvilken verdi skrives ut når Ada kjører programmet, "
            "og hva forteller denne verdien? Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(intro), FadeIn(card), run_time=1.5)
            self.wait_until_bookmark("q")
            self.play(Write(question), run_time=1.5)
        self.wait(1)
        self.play(FadeOut(VGroup(source, intro, question)), run_time=0.6)

        # Read the program line by line, with the code card on the left.
        self.play(card.animate.scale_to_fit_width(6.4).move_to(LEFT * 3.4 + DOWN * 0.3))
        mark_bg = highlight(lines[1])
        notes = VGroup(
            VGroup(MathTex(r"f(x) = x^2 - 3x + 7", font_size=44),
                   Text("** er potens, * er ganging", font_size=24, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.15),
            MathTex(r"a = 0, \quad b = 5", font_size=44),
            VGroup(MathTex(r"\frac{f(b) - f(a)}{b - a}", font_size=44),
                   Text("gjennomsnittlig vekstfart!", font_size=26, color=ACCENT)).arrange(RIGHT, buff=0.3),
            Text("skriver ut v", font_size=28, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(RIGHT * 3.7 + DOWN * 0.1)
        fit(notes, 6.0)
        with self.voiceover(
            f"Les programmet linje for linje. {mark('l2')}Linje to er funksjonen. I Python betyr to stjerner potens, "
            "og én stjerne betyr ganging. Så f av x er x i andre minus tre x pluss sju. "
            f"{mark('l45')}På linje fire og fem er a lik null og b lik fem. {mark('l7')}Og linje sju kjenner du igjen: "
            "f av b minus f av a, delt på b minus a. Det er formelen for gjennomsnittlig vekstfart. "
            f"{mark('l9')}Til slutt skriver programmet ut v."
        ):
            self.wait_until_bookmark("l2")
            self.play(FadeIn(mark_bg), FadeIn(notes[0]))
            self.wait_until_bookmark("l45")
            self.play(Transform(mark_bg, highlight(VGroup(lines[3], lines[4]))), FadeIn(notes[1]))
            self.wait_until_bookmark("l7")
            self.play(Transform(mark_bg, highlight(lines[6])), FadeIn(notes[2]))
            self.wait_until_bookmark("l9")
            self.play(Transform(mark_bg, highlight(lines[8])), FadeIn(notes[3]))
        self.clear()

        self.heading(5)
        rows = VGroup(
            MathTex(r"f(5) = 5^2 - 3 \cdot 5 + 7 = 25 - 15 + 7 = 17", font_size=48),
            MathTex(r"f(0) = 0^2 - 3 \cdot 0 + 7 = 7", font_size=48),
            MathTex(r"v = \frac{f(5) - f(0)}{5 - 0} = \frac{17 - 7}{5} = \frac{10}{5} = 2", font_size=48),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        out_code = Text("2.0", font=CODE_FONT, font_size=30)
        out_card = SurroundingRectangle(out_code, color=LINE, buff=0.2, corner_radius=0.08, fill_color=LINE,
                                        fill_opacity=0.35)
        out = VGroup(Text("Programmet skriver ut", font_size=28, color=MUTED), VGroup(out_card, out_code))
        out.arrange(RIGHT, buff=0.3)
        VGroup(rows, out).arrange(DOWN, buff=0.7).shift(DOWN * 0.2)
        with self.voiceover(
            f"Da regner vi for hånd. {mark('f5')}f av fem er fem i andre minus tre ganger fem pluss sju: tjuefem minus "
            f"femten pluss sju, som er sytten. {mark('f0')}f av null er bare sju. {mark('v')}v er sytten minus sju, "
            f"delt på fem minus null. Det er ti delt på fem, altså to. {mark('out')}Python skriver svaret av en "
            "divisjon som et desimaltall, så programmet skriver ut to komma null."
        ):
            self.wait_until_bookmark("f5")
            self.play(Write(rows[0]), run_time=1.5)
            self.wait_until_bookmark("f0")
            self.play(Write(rows[1]))
            self.wait_until_bookmark("v")
            self.play(Write(rows[2]), run_time=1.5)
            self.wait_until_bookmark("out")
            self.play(FadeIn(out, shift=UP * 0.15))
        self.clear()

        axes = Axes(
            x_range=[-1, 6, 1], y_range=[0, 20, 5], x_length=6, y_length=5.2,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
        ).shift(LEFT * 3.4 + DOWN * 0.4)
        graph = axes.plot(lambda x: x * x - 3 * x + 7, x_range=[-0.5, (3 + 61**0.5) / 2], color=FG, stroke_width=5)
        label = MathTex(r"f(x) = x^2 - 3x + 7", font_size=40).next_to(axes, UP, 0.15)
        dots = VGroup(Dot(axes.c2p(0, 7), radius=0.11, color=ACCENT), Dot(axes.c2p(5, 17), radius=0.11, color=ACCENT))
        line = secant(axes, (0, 7), (5, 17))
        legs = triangle(axes, (0, 7), (5, 17))
        dx_lab = MathTex(r"\Delta x = 5", font_size=32).next_to(legs[0], UP, 0.15).set_x(axes.c2p(2, 0)[0])
        dy_lab = MathTex(r"\Delta y = 10", font_size=32).next_to(legs[1], RIGHT, 0.15)
        dip = axes.plot(lambda x: x * x - 3 * x + 7, x_range=[0, 3], color=FILL, stroke_width=16).set_z_index(-1)
        answer = MathTex(r"v = 2", font_size=56)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        meaning = VGroup(
            Text("den gjennomsnittlige vekstfarten\ntil f fra x = 0 til x = 5", font_size=26, line_spacing=1.2),
            Text("stigningstallet til sekanten\ngjennom (0, 7) og (5, 17)", font_size=26, line_spacing=1.2),
            Text("f øker i gjennomsnitt med 2\nper enhet x øker", font_size=26, line_spacing=1.2, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        right = VGroup(VGroup(answer_box, answer), meaning).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.6 + DOWN * 0.1)
        with self.voiceover(
            f"Hva forteller verdien? {mark('sec')}To er den gjennomsnittlige vekstfarten til f fra x lik null til x "
            f"lik fem. {mark('tri')}Grafisk er det stigningstallet til sekanten gjennom null, sju og fem, sytten: fem "
            f"steg bortover og ti opp. {mark('tolk')}I gjennomsnitt øker f med to for hver enhet x øker på "
            f"intervallet. {mark('dip')}Og legg merke til at grafen først synker litt. Det endrer ikke svaret, for "
            "bare endepunktene teller."
        ):
            self.play(Create(axes), Create(graph), FadeIn(label), FadeIn(answer_box, answer), run_time=1.5)
            self.wait_until_bookmark("sec")
            self.play(GrowFromCenter(dots[0]), GrowFromCenter(dots[1]), FadeIn(meaning[0]))
            self.wait_until_bookmark("tri")
            self.play(Create(line), FadeIn(meaning[1]))
            self.play(Create(legs), FadeIn(dx_lab, dy_lab))
            self.wait_until_bookmark("tolk")
            self.play(FadeIn(meaning[2], shift=UP * 0.15))
            self.wait_until_bookmark("dip")
            self.play(FadeIn(dip), run_time=1.2)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        formula = MathTex(RULE, font_size=64).shift(UP * 1.5)
        box = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL,
                                   fill_opacity=0.25)
        recap = VGroup(
            Text("1. Endring i y delt på endring i x", font_size=28),
            Text("2. Stigningstallet til sekanten gjennom (a, f(a)) og (b, f(b))", font_size=28),
            Text("3. Samme rekkefølge oppe og nede, negative tall i parentes", font_size=28),
            Text("4. Svar med enhet og tolkning: «i gjennomsnitt … per …»", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1.0)
        with self.voiceover(
            "Kort oppsummert: den gjennomsnittlige vekstfarten fra a til b er f av b minus f av a, delt på b minus a. "
            "Det er stigningstallet til sekanten gjennom de to punktene på grafen. Bruk samme rekkefølge oppe og "
            "nede, sett negative tall i parentes, og svar med enhet og en tolkning. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(formula))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
