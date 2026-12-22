"""Lineær funksjon · Matematikk 1P · Lineære funksjoner.

Content: server/knowledge_base/1p/funksjoner/lineaere-funksjoner.md, rule «Lineær funksjon», with the
nøkkelpunkter on reading a and b off a graph and out of a practical situation.
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 1, oppgave 9, Utdanningsdirektoratet, PDF page 15
(bokmål). The KB's «Leie av kano» is our rewrite of this task; the video shows the original (bom, årsavgift).
The solutions are our own. Every number was checked with sympy: bike f(x) = 40x + 100 gives 100, 140, 180,
220, 260, 300 for x = 0…5, f(3) = 40 · 3 + 100 = 220, (300 − 100)/5 = 40; swapped 100x + 40 gives 340 for
3 hours; tank f(x) = −15x + 300 gives f(8) = −120 + 300 = 180, f(20) = 0, while 15x + 300 gives 420;
exam: 6200 − 3200 = 3000, 100 − 40 = 60, 3000/60 = 50, 40 · 50 = 2000, 3200 − 2000 = 1200, so
f(x) = 50x + 1200 with f(40) = 3200 and f(100) = 6200; 50x + 1200 = 5200 gives 50x = 4000 and x = 80.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1p/lineaere-funksjoner/lineaer_funksjon.py LineaerFunksjon
With voice:            uv run manim -ql scenes/1p/lineaere-funksjoner/lineaer_funksjon.py LineaerFunksjon
Final:                 ./render.sh scenes/1p/lineaere-funksjoner/lineaer_funksjon.py LineaerFunksjon final
"""

import numpy as np
from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = "f(x) = ax + b"
TITLE = "Hva er en lineær funksjon? | 1P matematikk"  # the default title would drop «en»
TOPIC_URL = "enkellaering.no/pensum/1p/funksjoner/lineaere-funksjoner"
AGENDA = [
    "Hva er en lineær funksjon?",
    "Les av a og b på grafen",
    "Når grafen synker",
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


def graph_axes(x_range, y_range, x_length: float, y_length: float, font_size: int = 22) -> Axes:
    return Axes(
        x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": font_size,
                     "decimal_number_config": {"num_decimal_places": 0, "group_with_commas": False}},
    )


def paper(axes: Axes, dx: float, dy: float) -> VGroup:
    """Light graph paper behind a graph, every dx and dy, so points can be read off as on an exam."""
    (x0, x1, _), (y0, y1, _) = axes.x_range, axes.y_range
    xs, ys = np.arange(x0, x1 + 1e-9, dx), np.arange(y0, y1 + 1e-9, dy)
    return VGroup(
        *(Line(axes.c2p(x, y0), axes.c2p(x, ys[-1])) for x in xs[1:]),
        *(Line(axes.c2p(x0, y), axes.c2p(xs[-1], y)) for y in ys[1:]),
    ).set_stroke(LINE, 1.5)


def captions(axes: Axes, x_text: str, y_text: str) -> VGroup:
    """The 0 at the origin (Axes leaves it out) and what each axis measures."""
    zero = MathTex("0", font_size=22).next_to(axes.c2p(0, 0), DL, 0.12)
    x_cap = Text(x_text, font_size=22, color=MUTED).next_to(axes.x_axis, DOWN, 0.5).align_to(axes.x_axis, RIGHT)
    y_cap = Text(y_text, font_size=22, color=MUTED).next_to(axes.y_axis, UP, 0.15)
    return VGroup(zero, x_cap, y_cap)


def bike_graph(x_length: float, y_length: float) -> tuple[Axes, VGroup, VGroup, Line]:
    """Sykkelutleie: 100 kr i fast avgift og 40 kr per time, f(x) = 40x + 100."""
    axes = graph_axes([0, 6.5, 1], [0, 440, 100], x_length, y_length)
    line = Line(axes.c2p(0, 100), axes.c2p(6, 340), color=FG, stroke_width=5)
    return axes, paper(axes, 1, 20), captions(axes, "timer", "kroner"), line


def tank_graph(x_length: float, y_length: float) -> tuple[Axes, VGroup, VGroup, Line]:
    """Vanntanken: 300 liter som tappes med 15 liter per minutt, f(x) = −15x + 300."""
    axes = graph_axes([0, 26, 4], [0, 340, 100], x_length, y_length)
    line = Line(axes.c2p(0, 300), axes.c2p(20, 0), color=FG, stroke_width=5)
    return axes, paper(axes, 2, 20), captions(axes, "minutter", "liter"), line


def dot(axes: Axes, x: float, y: float, color=ACCENT) -> Dot:
    return Dot(axes.c2p(x, y), radius=0.1, color=color)


def guides(axes: Axes, x: float, y: float) -> VGroup:
    """Dashed lines from a point down to the x-axis and across to the y-axis."""
    p = axes.c2p(x, y)
    return VGroup(
        DashedLine(axes.c2p(x, 0), p, color=ACCENT, dash_length=0.08, stroke_width=3),
        DashedLine(axes.c2p(0, y), p, color=ACCENT, dash_length=0.08, stroke_width=3),
    )


def lines(*texts: str, font_size: int = 26, color=FG, buff: float = 0.14) -> VGroup:
    return VGroup(*(Text(t, font_size=font_size, color=color) for t in texts)).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def hanging(label: str, *texts: str, font_size: int = 26) -> VGroup:
    """A bullet or «a)» with its lines indented after it, like the exam paper."""
    body = lines(*texts, font_size=font_size)
    head = Text(label, font_size=font_size)
    head.next_to(body[0], LEFT, 0.25).set_y(body[0].get_y())
    return VGroup(head, body)


class LineaerFunksjon(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.read_graph()
        self.falling()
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

    # --- intro: a bike rental, then the agenda ---------------------------------------------

    def intro(self):
        axes, grid, caps, line = bike_graph(5.4, 4.0)
        VGroup(axes, grid, caps, line).shift(LEFT * 3.4 + DOWN * 0.8)
        title = fit(Text("Lineær funksjon", font_size=70, weight=BOLD), 6.2)
        sub = Text("Matematikk 1P · Funksjoner", font_size=26, color=MUTED)
        formula = MathTex(RULE, font_size=60)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(grid, axes, caps, right, brand)

        bike = Text("Sykkelutleie", font_size=32, weight=BOLD)
        fee = Text("100 kr i fast avgift", font_size=26)
        hour = Text("+ 40 kr per time", font_size=26, color=ACCENT)
        info = VGroup(bike, VGroup(fee, hour).arrange(RIGHT, buff=0.25)).arrange(DOWN, buff=0.18)
        info.move_to([-3.4, 3.2, 0])
        start = dot(axes, 0, 100)
        step = VGroup(
            Line(axes.c2p(0, 100), axes.c2p(1, 100), color=ACCENT, stroke_width=4),
            Line(axes.c2p(1, 100), axes.c2p(1, 140), color=ACCENT, stroke_width=4),
        )
        plus = Text("+40", font_size=22, color=ACCENT).next_to(step[1], RIGHT, 0.1)
        calc = MathTex(r"100 + 3 \cdot 40 = 220", font_size=40).move_to([-3.4, 2.0, 0])
        three = dot(axes, 3, 220)
        three_guides = guides(axes, 3, 220)
        dots = VGroup(*(dot(axes, t, 40 * t + 100) for t in range(7)))
        label = MathTex("f(x)", "=", "40x + 100", font_size=36).next_to(axes.c2p(0.25, 400), RIGHT, 0)
        with self.voiceover(
            "Du skal leie en sykkel. "
            f"{mark('fee')}Det koster hundre kroner i fast avgift, uansett hvor lenge du sykler. "
            f"{mark('hour')}I tillegg betaler du førti kroner per time. "
            f"{mark('calc')}Tre timer koster da hundre pluss tre ganger førti. Det er to hundre og tjue kroner. "
            f"{mark('line')}Regner du ut prisen for alle timene, havner punktene på en rett linje. "
            f"{mark('f')}Prisen er en lineær funksjon: f av x er lik førti x pluss hundre. I denne videoen lærer du "
            "hva de to tallene betyr, og hvordan du finner dem."
        ):
            self.play(FadeIn(bike, shift=DOWN * 0.15), run_time=0.8)
            self.wait_until_bookmark("fee")
            self.play(FadeIn(fee), GrowFromCenter(start), run_time=0.8)
            self.play(Flash(start, color=ACCENT, line_length=0.2), run_time=0.6)
            self.wait_until_bookmark("hour")
            self.play(FadeIn(hour), Create(step), FadeIn(plus), run_time=1.2)
            self.wait_until_bookmark("calc")
            self.play(Write(calc), run_time=1.5)
            self.play(Create(three_guides), GrowFromCenter(three), run_time=1)
            self.wait_until_bookmark("line")
            self.play(FadeOut(step, plus, three_guides),
                      LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.25), run_time=1.5)
            self.play(Create(line), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(Write(label), run_time=1.2)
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
            f"Vi ser først på {mark('r1')}hva en lineær funksjon er, {mark('r2')}og hvordan du leser av a og b på "
            f"en graf. {mark('r3')}Så tar vi en graf som synker. {mark('r4')}Vi går gjennom de vanligste feilene, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(grid, axes, caps, line, dots, start, three, label, info, calc, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er en lineær funksjon -------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        axes, grid, caps, line = bike_graph(5.6, 4.2)
        VGroup(axes, grid, caps, line).shift(RIGHT * 3.3 + DOWN * 0.5)
        head = VGroup(Text("timer", font_size=26, color=MUTED), Text("pris", font_size=26, color=MUTED))
        head[0].move_to([-5.0, 2.2, 0])
        head[1].move_to([-3.0, 2.2, 0])
        rule = Line([-5.9, 1.9, 0], [-2.1, 1.9, 0], color=LINE, stroke_width=3)
        rows, dots = [], []
        for t in range(5):
            y = 1.4 - 0.8 * t
            rows.append(VGroup(MathTex(str(t), font_size=40).move_to([-5.0, y, 0]),
                               Text(f"{40 * t + 100} kr", font_size=32).move_to([-3.0, y, 0])))
            dots.append(dot(axes, t, 40 * t + 100))
        steps = VGroup(*(Text("+40 kr", font_size=22, color=ACCENT).move_to([-1.5, 1.0 - 0.8 * t, 0]) for t in range(4)))
        with self.voiceover(
            "Vi setter sykkelprisen opp i en tabell. "
            f"{mark('r0')}Null timer koster hundre kroner, bare den faste avgiften. "
            f"{mark('r1')}Én time koster hundre og førti, {mark('r2')}to timer hundre og åtti, "
            f"{mark('r3')}og så videre. "
            f"{mark('plus')}Ser du mønsteret? For hver time øker prisen med førti kroner. "
            f"{mark('line')}Derfor ligger punktene på en rett linje. Når noe øker like mye hver gang, "
            "er det en lineær funksjon."
        ):
            self.play(FadeIn(head), Create(rule), FadeIn(grid), Create(axes), FadeIn(caps), run_time=1)
            for t in range(3):
                self.wait_until_bookmark(f"r{t}")
                self.play(FadeIn(rows[t], shift=RIGHT * 0.15), GrowFromCenter(dots[t]), run_time=0.5)
            self.wait_until_bookmark("r3")
            self.play(*(FadeIn(r, shift=RIGHT * 0.15) for r in rows[3:]), *(GrowFromCenter(d) for d in dots[3:]),
                      run_time=0.6)
            self.wait_until_bookmark("plus")
            self.play(LaggedStart(*(FadeIn(s, shift=LEFT * 0.15) for s in steps), lag_ratio=0.3), run_time=1.5)
            self.wait_until_bookmark("line")
            self.play(Create(line), run_time=1.5)
        self.clear()

        self.heading(1)
        general = MathTex("f(x)", "=", "a", "x", "+", "b", font_size=96).move_to(UP * 2.0)
        a_text = lines("a er stigningstallet", font_size=30)
        a_text.add(Text("endringen når x øker med 1", font_size=24, color=MUTED))
        a_text.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        b_text = lines("b er konstantleddet", font_size=30)
        b_text.add(Text("verdien når x = 0", font_size=24, color=MUTED))
        b_text.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        VGroup(a_text, b_text).arrange(RIGHT, buff=1.4, aligned_edge=UP).move_to(UP * 0.55)
        a_text[0][0].set_color(ACCENT)
        b_text[0][0].set_color(ACCENT)
        bike = MathTex("f(x)", "=", "40", "x", "+", "100", font_size=72).move_to(DOWN * 1.0)
        bike[2].set_color(ACCENT)
        bike[5].set_color(ACCENT)
        per = Text("kr per time", font_size=24, color=MUTED).next_to(bike[2], DOWN, 0.2)
        fixed = Text("fast avgift", font_size=24, color=MUTED).next_to(bike[5], DOWN, 0.2)
        f3 = MathTex(r"f(3) = 40 \cdot 3 + 100 = 220", font_size=50).move_to(DOWN * 2.6)
        f3_box = SurroundingRectangle(f3, color=ACCENT, buff=0.15, corner_radius=0.08)
        use = Text("kroner per time  ·  liter per minutt  ·  centimeter per år", font_size=24, color=MUTED)
        use.to_edge(DOWN, buff=0.35)
        with self.voiceover(
            f"{mark('f')}En lineær funksjon kan alltid skrives som f av x er lik a ganger x pluss b. "
            f"{mark('a')}Tallet a kalles stigningstallet. Det sier hvor mye f av x endrer seg når x øker med én. "
            f"{mark('b')}Tallet b kalles konstantleddet. Det er verdien når x er null, altså der du starter. "
            f"{mark('bike')}For sykkelen er a lik førti, for prisen øker med førti kroner per time. "
            f"{mark('fixed')}Og b er hundre, den faste avgiften."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(general), run_time=1.5)
            self.wait_until_bookmark("a")
            self.play(general[2].animate.set_color(ACCENT), FadeIn(a_text, shift=UP * 0.15), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(general[5].animate.set_color(ACCENT), FadeIn(b_text, shift=UP * 0.15), run_time=0.8)
            self.wait_until_bookmark("bike")
            self.play(Write(bike), run_time=1.2)
            self.play(FadeIn(per, shift=UP * 0.1), Indicate(bike[2], color=ACCENT), run_time=0.8)
            self.wait_until_bookmark("fixed")
            self.play(FadeIn(fixed, shift=UP * 0.1), Indicate(bike[5], color=ACCENT), run_time=0.8)

        with self.voiceover(
            f"{mark('f3')}Prisen for tre timer finner du ved å sette inn tre for x. Førti ganger tre pluss hundre er "
            f"to hundre og tjue kroner. {mark('use')}Du bruker en lineær funksjon når endringen per enhet er fast: "
            "kroner per time, liter per minutt eller centimeter per år."
        ):
            self.wait_until_bookmark("f3")
            self.play(Write(f3), run_time=1.6)
            self.play(Create(f3_box))
            self.wait_until_bookmark("use")
            self.play(FadeIn(use))
        self.clear()

    # --- 2 · les av a og b på grafen ---------------------------------------------------------

    def read_graph(self):
        self.section(2)
        axes, grid, caps, line = bike_graph(6.2, 4.8)
        VGroup(axes, grid, caps, line).shift(LEFT * 2.9 + DOWN * 0.45)
        cross = dot(axes, 0, 100)
        b_step = VGroup(Text("b: der linja krysser y-aksen", font_size=26), MathTex("b = 100", font_size=46))
        a_step = VGroup(Text("a: 1 time bort, 2 ruter opp", font_size=26), Text("1 rute = 20 kr", font_size=26, color=MUTED),
                        MathTex(r"a = 2 \cdot 20 = 40", font_size=46))
        col = VGroup(b_step.arrange(DOWN, aligned_edge=LEFT, buff=0.2), a_step.arrange(DOWN, aligned_edge=LEFT, buff=0.2))
        col.arrange(DOWN, aligned_edge=LEFT, buff=0.6).align_to([1.6, 0, 0], LEFT).to_edge(UP, buff=1.3)
        run = Line(axes.c2p(0, 100), axes.c2p(1, 100), color=ACCENT, stroke_width=5)
        rise = Line(axes.c2p(1, 100), axes.c2p(1, 140), color=ACCENT, stroke_width=5)
        run_label = MathTex("1", font_size=26, color=ACCENT).next_to(run, DOWN, 0.1)
        rise_label = Text("2 ruter", font_size=22, color=ACCENT).next_to(rise, RIGHT, 0.12)
        scale = VGroup(*(
            Line(axes.c2p(0, y), axes.c2p(0.25, y), color=ACCENT, stroke_width=4) for y in range(0, 101, 20)
        ))
        scale_label = Text("5 ruter = 100 kr", font_size=22, color=ACCENT).next_to(axes.c2p(0.3, 50), RIGHT, 0.1)
        with self.voiceover(
            "Ofte får du bare grafen, og må finne a og b selv. "
            f"{mark('b')}Start med b. Det er verdien når x er null, så du ser der linja krysser y-aksen. "
            f"Her krysser den i hundre, så b er hundre. {mark('run')}Så a. Gå én time til høyre. "
            f"{mark('rise')}Hvor mye stiger linja? To ruter opp. {mark('scale')}Men pass på skalaen! Fra null til "
            f"hundre er det fem ruter, så én rute er tjue kroner. {mark('a')}To ruter er førti kroner, så a er førti."
        ):
            self.play(FadeIn(grid), Create(axes), FadeIn(caps), Create(line), run_time=1.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(b_step[0]), GrowFromCenter(cross), run_time=0.8)
            self.play(Flash(cross, color=ACCENT, line_length=0.2), Write(b_step[1]), run_time=0.8)
            self.wait_until_bookmark("run")
            self.play(Create(run), FadeIn(run_label), FadeIn(a_step[0]), run_time=0.8)
            self.wait_until_bookmark("rise")
            self.play(Create(rise), FadeIn(rise_label), run_time=0.8)
            self.wait_until_bookmark("scale")
            self.play(LaggedStart(*(Create(s) for s in scale), lag_ratio=0.2), FadeIn(scale_label), FadeIn(a_step[1]),
                      run_time=1.2)
            self.wait_until_bookmark("a")
            self.play(Write(a_step[2]), run_time=1)

        far = VGroup(dot(axes, 0, 100), dot(axes, 5, 300))
        across = DashedLine(axes.c2p(0, 100), axes.c2p(5, 100), color=ACCENT, dash_length=0.1, stroke_width=3)
        up = DashedLine(axes.c2p(5, 100), axes.c2p(5, 300), color=ACCENT, dash_length=0.1, stroke_width=3)
        across_label = Text("5 timer", font_size=22, color=ACCENT).next_to(across, DOWN, 0.1).shift(RIGHT * 0.8)
        up_label = Text("200 kr", font_size=22, color=ACCENT).next_to(up, RIGHT, 0.12)
        check = MathTex(r"a = \frac{200}{5} = 40", font_size=46)
        result = MathTex("f(x) = 40x + 100", font_size=50)
        result_box = SurroundingRectangle(result, color=ACCENT, buff=0.2, corner_radius=0.08)
        VGroup(check, VGroup(result_box, result)).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        VGroup(check, result_box, result).next_to(col, DOWN, 0.6, aligned_edge=LEFT)
        with self.voiceover(
            f"{mark('far')}Sjekk gjerne med to punkter langt fra hverandre, der linja treffer et kryss i rutenettet. "
            f"{mark('across')}På fem timer {mark('up')}stiger prisen fra hundre til tre hundre, altså to hundre kroner. "
            f"{mark('div')}To hundre delt på fem er førti. Samme svar. "
            f"{mark('f')}Da har du både a og b: f av x er lik førti x pluss hundre."
        ):
            self.play(FadeOut(run, rise, run_label, rise_label, scale, scale_label, cross), run_time=0.6)
            self.wait_until_bookmark("far")
            self.play(*(GrowFromCenter(d) for d in far), run_time=0.8)
            self.wait_until_bookmark("across")
            self.play(Create(across), FadeIn(across_label), run_time=0.8)
            self.wait_until_bookmark("up")
            self.play(Create(up), FadeIn(up_label), run_time=0.8)
            self.wait_until_bookmark("div")
            self.play(Write(check), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(Write(result), Create(result_box), run_time=1.2)
        self.clear()

    # --- 3 · når grafen synker ---------------------------------------------------------------

    def falling(self):
        self.section(3)
        axes, grid, caps, line = tank_graph(6.2, 4.8)
        VGroup(axes, grid, caps, line).shift(LEFT * 2.9 + DOWN * 0.45)
        given = lines("300 liter i tanken", "15 liter renner ut per minutt", color=MUTED)
        b_eq = MathTex("b = 300", font_size=46)
        a_eq = MathTex("a = -15", font_size=46)
        a_note = Text("minker, så a er negativ", font_size=24, color=ACCENT)
        f = MathTex("f(x)", "=", "-15", "x", "+", "300", font_size=50)
        f[2].set_color(ACCENT)
        col = VGroup(given, b_eq, VGroup(a_eq, a_note).arrange(DOWN, aligned_edge=LEFT, buff=0.15), f)
        col.arrange(DOWN, aligned_edge=LEFT, buff=0.45).align_to([1.6, 0, 0], LEFT).to_edge(UP, buff=1.3)
        start = dot(axes, 0, 300)
        empty = dot(axes, 20, 0)
        empty_label = Text("tom etter 20 min", font_size=22, color=ACCENT).next_to(empty, UP, 0.2).shift(RIGHT * 0.3)
        with self.voiceover(
            "Nå et eksempel der noe minker. En vanntank har tre hundre liter, og det renner ut femten liter hvert "
            f"minutt. {mark('b')}Ved start, når x er null, er det tre hundre liter. Så b er tre hundre. "
            f"{mark('a')}Hvert minutt blir det femten liter mindre. Når noe minker, er stigningstallet negativt, så a er "
            f"minus femten. {mark('f')}Funksjonen blir f av x er lik minus femten x pluss tre hundre. "
            f"{mark('graph')}Grafen synker, og den treffer x-aksen etter tjue minutter. Da er tanken tom."
        ):
            self.play(FadeIn(grid), Create(axes), FadeIn(caps), FadeIn(given), run_time=1.2)
            self.wait_until_bookmark("b")
            self.play(GrowFromCenter(start), Write(b_eq), run_time=1)
            self.wait_until_bookmark("a")
            self.play(Write(a_eq), FadeIn(a_note), run_time=1)
            self.wait_until_bookmark("f")
            self.play(Write(f), run_time=1.4)
            self.wait_until_bookmark("graph")
            self.play(Create(line), run_time=1.5)
            self.play(GrowFromCenter(empty), FadeIn(empty_label), run_time=0.8)

        eight = dot(axes, 8, 180)
        eight_guides = guides(axes, 8, 180)
        f8 = MathTex(r"f(8) = -15 \cdot 8 + 300", font_size=44)
        f8b = MathTex(r"= -120 + 300 = 180", font_size=44)
        calc = VGroup(f8, f8b).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        f8b.shift(RIGHT * (f8[0][4].get_left()[0] - f8b[0][0].get_left()[0]))  # line up the = signs
        calc.align_to(col, LEFT).next_to(col, DOWN, 0.5, aligned_edge=LEFT)
        answer = Text("180 liter igjen", font_size=28, color=ACCENT).next_to(calc, DOWN, 0.3, aligned_edge=LEFT)
        with self.voiceover(
            f"{mark('q')}Hvor mye vann er igjen etter åtte minutter? {mark('sub')}Sett inn åtte for x. Minus femten "
            f"ganger åtte er minus hundre og tjue, {mark('sum')}og pluss tre hundre gir hundre og åtti liter. "
            f"{mark('read')}Det ser du på grafen også: gå opp fra åtte på x-aksen til linja, og les av hundre og "
            "åtti på y-aksen."
        ):
            self.play(FadeOut(empty_label), run_time=0.4)
            self.wait_until_bookmark("sub")
            self.play(Write(f8), run_time=1.2)
            self.wait_until_bookmark("sum")
            self.play(Write(f8b), run_time=1.2)
            self.play(FadeIn(answer))
            self.wait_until_bookmark("read")
            self.play(Create(eight_guides), GrowFromCenter(eight), run_time=1.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        given = Text("100 kr i fast avgift og 40 kr per time", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        wrong = VGroup(
            Text("Feil", font_size=30, color=RED),
            MathTex(r"f(x) = 100x + 40", font_size=46, color=RED),
            MathTex(r"f(3) = 100 \cdot 3 + 40 = 340", font_size=42, color=RED),
        ).arrange(DOWN, buff=0.4).move_to(LEFT * 3.5 + UP * 0.3)
        right = VGroup(
            Text("Riktig", font_size=30, color=GREEN),
            MathTex(r"f(x) = 40x + 100", font_size=46),
            MathTex(r"f(3) = 40 \cdot 3 + 100 = 220", font_size=42),
        ).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.5 + UP * 0.3)
        tip = VGroup(
            Text("Det du betaler per time, står sammen med x.", font_size=28),
            Text("Det du betaler uansett, står alene.", font_size=28),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            "Den vanligste feilen er å bytte om a og b. "
            f"{mark('wrong')}Da får du hundre x pluss førti, og tre timer koster tre hundre og førti kroner. "
            f"{mark('right')}Men det er førti kroner per time, så det er førti som skal stå sammen med x. Da koster tre "
            f"timer to hundre og tjue. {mark('tip')}Spør deg selv: hva betaler jeg per time, "
            "og hva betaler jeg uansett?"
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong[0]), Write(wrong[1]), run_time=1.2)
            self.play(Write(wrong[2]), run_time=1.2)
            self.play(Create(Cross(wrong[1:], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(FadeIn(right[0]), Write(right[1]), run_time=1.2)
            self.play(Write(right[2]), run_time=1.2)
            self.play(Create(SurroundingRectangle(right[1:], color=GREEN, buff=0.2)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        given = Text("300 liter, 15 liter renner ut per minutt", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        wrong = VGroup(
            Text("Feil", font_size=30, color=RED),
            MathTex(r"f(x) = 15x + 300", font_size=46, color=RED),
            MathTex(r"f(8) = 15 \cdot 8 + 300 = 420", font_size=42, color=RED),
        ).arrange(DOWN, buff=0.4).move_to(LEFT * 3.5 + UP * 0.3)
        more = Text("Mer vann enn du startet med?", font_size=26, color=RED).next_to(wrong, DOWN, 0.5)
        right = VGroup(
            Text("Riktig", font_size=30, color=GREEN),
            MathTex(r"f(x) = -15x + 300", font_size=46),
            MathTex(r"f(8) = -15 \cdot 8 + 300 = 180", font_size=42),
        ).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.5 + UP * 0.3)
        tip = Text("Når noe minker, er a negativ", font_size=30).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            "Den andre feilen er å glemme minustegnet når noe minker. "
            f"{mark('wrong')}Med femten x pluss tre hundre får du fire hundre og tjue liter etter åtte minutter. "
            f"{mark('more')}Det er mer vann enn tanken hadde da du startet, og det kan jo ikke stemme. "
            f"{mark('right')}Vannet renner ut, så a er minus femten. Da blir det hundre og åtti liter igjen. "
            f"{mark('tip')}Husk: når noe minker, er a negativ."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong[0]), Write(wrong[1]), run_time=1)
            self.play(Write(wrong[2]), run_time=1.2)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more), Create(Cross(wrong[1:], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(FadeIn(right[0]), Write(right[1]), run_time=1)
            self.play(Write(right[2]), run_time=1.2)
            self.play(Create(SurroundingRectangle(right[1:], color=GREEN, buff=0.2)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        axes, grid, caps, line = tank_graph(6.2, 4.8)
        VGroup(axes, grid, caps, line).shift(LEFT * 2.9 + DOWN * 0.45)
        x_hit = dot(axes, 20, 0, color=RED)
        y_hit = dot(axes, 0, 300, color=GREEN)
        wrong = VGroup(MathTex("b = 20", font_size=46, color=RED),
                       Text("20 er nullpunktet:", font_size=26, color=RED),
                       Text("da er tanken tom", font_size=26, color=RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        right = VGroup(MathTex("b = 300", font_size=46, color=GREEN),
                       Text("b leser du på y-aksen,", font_size=26),
                       Text("der x = 0", font_size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        VGroup(wrong, right).arrange(DOWN, aligned_edge=LEFT, buff=0.9).align_to([1.6, 0, 0], LEFT).shift(UP * 0.4)
        with self.voiceover(
            "Den siste feilen skjer på grafen. "
            f"{mark('wrong')}Noen leser av b der linja krysser x-aksen, og sier at b er tjue. Men tjue er tiden da "
            f"tanken er tom. Det punktet heter nullpunktet. {mark('right')}Konstantleddet b leser du av der linja "
            "krysser y-aksen, der x er null. Her er b tre hundre."
        ):
            self.play(FadeIn(grid), FadeIn(axes), FadeIn(caps), Create(line), run_time=1)
            self.wait_until_bookmark("wrong")
            self.play(GrowFromCenter(x_hit), Flash(x_hit, color=RED, line_length=0.2), run_time=0.8)
            self.play(Write(wrong[0]), FadeIn(wrong[1:]), run_time=1)
            self.play(Create(Cross(wrong[0], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(GrowFromCenter(y_hit), Flash(y_hit, color=GREEN, line_length=0.2), run_time=0.8)
            self.play(Write(right[0]), FadeIn(right[1:]), run_time=1)
            self.play(Create(SurroundingRectangle(right[0], color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 1 · Oppgave 9", font_size=28, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.12, aligned_edge=RIGHT).to_corner(UR, buff=0.45)
        task = VGroup(
            lines(
                "Petter, Ola og Ine eier hver sin hytte. Hyttene ligger i et stort hyttefelt.",
                "På veien inn til hyttefeltet er det satt opp en bom. Alle hytteeierne må",
                "betale en fast årsavgift for å kunne bruke veien. I tillegg må de betale",
                "for hver bompassering.",
            ),
            VGroup(
                hanging("•", "I fjor passerte Petter bommen 40 ganger.",
                        "Han betalte til sammen 3200 kroner i årsavgift og for passeringer."),
                hanging("•", "Ola passerte bommen 100 ganger og betalte til sammen 6200 kroner."),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
            VGroup(
                hanging("a)", "Hvor mye betaler hver hytteeier i årsavgift?", "Hva er prisen per bompassering?"),
                hanging("b)", "Sett opp en lineær modell som viser sammenhengen mellom antall",
                        "bompasseringer og den totale prisen hver hytteeier må betale hvert år."),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.25),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        task[1].shift(RIGHT * 0.5)
        task[2].shift(RIGHT * 0.5)
        fit(task, config.frame_width - 2.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).move_to(DOWN * 0.45)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. "
            f"{mark('task')}Hytteeierne betaler en fast årsavgift for å bruke veien, og i tillegg for hver "
            f"bompassering. {mark('petter')}Petter passerte bommen førti ganger og betalte tre tusen to hundre kroner. "
            f"{mark('ola')}Ola passerte hundre ganger og betalte seks tusen to hundre. "
            f"{mark('a')}I a skal du finne årsavgiften og prisen per passering, {mark('b')}og i b skal du sette opp "
            f"en lineær modell. {mark('pause')}Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task[0]), run_time=2.5)
            self.wait_until_bookmark("petter")
            self.play(FadeIn(task[1][0]), run_time=0.8)
            self.wait_until_bookmark("ola")
            self.play(FadeIn(task[1][1]), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(task[2][0]), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(FadeIn(task[2][1]), run_time=0.8)
        self.wait(1)
        self.clear()

        # a) the price per passing and the yearly fee, next to the graph of the model
        self.heading(5)
        axes = graph_axes([0, 130, 20], [0, 7500, 1000], 5.4, 4.6, font_size=20)
        grid = paper(axes, 10, 500)
        caps = captions(axes, "passeringer", "kroner")
        VGroup(axes, grid, caps).shift(RIGHT * 3.4 + DOWN * 0.45)
        petter, ola = dot(axes, 40, 3200), dot(axes, 100, 6200)
        # above-left of each point: the line runs down-left through them
        names = VGroup(Text("Petter", font_size=22).next_to(petter, UL, 0.05),
                       Text("Ola", font_size=22).next_to(ola, UL, 0.05))
        across = DashedLine(axes.c2p(40, 3200), axes.c2p(100, 3200), color=ACCENT, dash_length=0.1, stroke_width=3)
        up = DashedLine(axes.c2p(100, 3200), axes.c2p(100, 6200), color=ACCENT, dash_length=0.1, stroke_width=3)
        across_label = Text("+60", font_size=22, color=ACCENT).next_to(across, DOWN, 0.1)
        up_label = Text("+3000 kr", font_size=22, color=ACCENT).next_to(up, RIGHT, 0.1)
        line = Line(axes.c2p(0, 1200), axes.c2p(120, 7200), color=FG, stroke_width=4)
        fee = dot(axes, 0, 1200)
        fee_label = Text("1200", font_size=22, color=ACCENT).next_to(fee, DR, 0.08)

        given = lines("Petter: 40 passeringer, 3200 kr", "Ola: 100 passeringer, 6200 kr", color=MUTED)
        calc = VGroup(
            MathTex(r"100 - 40 = 60 \text{ passeringer}", font_size=40),
            MathTex(r"6200 - 3200 = 3000 \text{ kr}", font_size=40),
            MathTex(r"\frac{3000}{60} = 50 \text{ kr per passering}", font_size=40),
            MathTex(r"40 \cdot 50 = 2000 \text{ kr}", font_size=40),
            MathTex(r"3200 - 2000 = 1200 \text{ kr}", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        col = VGroup(given, calc).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        fit(col, 6.0).align_to([-6.6, 0, 0], LEFT).to_edge(UP, buff=1.3)
        with self.voiceover(
            f"{mark('pts')}Petter og Ola betaler den samme årsavgiften. {mark('more')}Ola passerte bommen seksti "
            f"ganger mer enn Petter, {mark('kr')}og han betalte tre tusen kroner mer. De tre tusen kronene er altså "
            f"bare for de seksti ekstra passeringene. {mark('div')}Tre tusen delt på seksti er femti. Hver passering "
            "koster femti kroner."
        ):
            self.play(FadeIn(grid), Create(axes), FadeIn(caps), FadeIn(given), run_time=1.2)
            self.wait_until_bookmark("pts")
            self.play(GrowFromCenter(petter), GrowFromCenter(ola), FadeIn(names), run_time=0.8)
            self.wait_until_bookmark("more")
            self.play(Write(calc[0]), Create(across), FadeIn(across_label), run_time=1.2)
            self.wait_until_bookmark("kr")
            self.play(Write(calc[1]), Create(up), FadeIn(up_label), run_time=1.2)
            self.wait_until_bookmark("div")
            self.play(Write(calc[2]), run_time=1.4)
            self.play(Circumscribe(calc[2], color=ACCENT, fade_out=True), run_time=1)

        with self.voiceover(
            f"{mark('p')}Så årsavgiften. Petter passerte førti ganger, og det koster førti ganger femti, altså to "
            f"tusen kroner. {mark('rest')}Resten av de tre tusen to hundre er årsavgiften: tusen to hundre kroner. "
            f"{mark('line')}På grafen er årsavgiften der linja krysser y-aksen. Den betaler du selv om du aldri "
            "passerer bommen."
        ):
            self.wait_until_bookmark("p")
            self.play(Write(calc[3]), run_time=1.2)
            self.wait_until_bookmark("rest")
            self.play(Write(calc[4]), run_time=1.2)
            self.play(Create(SurroundingRectangle(calc[4], color=ACCENT, buff=0.12, corner_radius=0.06)))
            self.wait_until_bookmark("line")
            self.play(Create(line), run_time=1.5)
            self.play(GrowFromCenter(fee), FadeIn(fee_label), Flash(fee, color=ACCENT, line_length=0.2), run_time=1)
        self.clear()

        # b) the model
        self.heading(5)
        question = hanging("b)", "Sett opp en lineær modell som viser sammenhengen mellom antall",
                           "bompasseringer og den totale prisen hver hytteeier må betale hvert år.")
        question.set_color(MUTED).to_edge(UP, buff=1.3)
        meaning = lines("x er antall bompasseringer", "f(x) er den totale prisen i kroner", font_size=28)
        model = MathTex("f(x)", "=", "50", "x", "+", "1200", font_size=80)
        model[2].set_color(ACCENT)
        model[5].set_color(ACCENT)
        per = Text("per passering", font_size=24, color=MUTED).next_to(model[2], DOWN, 0.25)
        fee = Text("årsavgift", font_size=24, color=MUTED).next_to(model[5], DOWN, 0.25)
        model_group = VGroup(model, per, fee)
        model_box = SurroundingRectangle(model_group, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL,
                                         fill_opacity=0.25)
        check = MathTex(r"f(100) = 50 \cdot 100 + 1200 = 6200", font_size=44, color=MUTED)
        check_note = Text("Ola", font_size=26, color=MUTED)
        VGroup(meaning, VGroup(model_box, model_group), VGroup(check, check_note).arrange(RIGHT, buff=0.4)).arrange(
            DOWN, buff=0.55).next_to(question, DOWN, 0.6).set_x(0)
        with self.voiceover(
            "I b bruker vi det vi fant. "
            f"{mark('x')}x er antall passeringer, og f av x er den totale prisen i kroner. "
            f"{mark('a')}Stigningstallet er prisen per passering, femti kroner. "
            f"{mark('b')}Konstantleddet er årsavgiften, tusen to hundre. "
            f"Modellen er f av x er lik femti x pluss tusen to hundre. {mark('check')}Sjekk med Ola: femti ganger hundre "
            "pluss tusen to hundre er seks tusen to hundre. Det stemmer."
        ):
            self.play(FadeIn(question), run_time=0.8)
            self.wait_until_bookmark("x")
            self.play(FadeIn(meaning), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(model_box), Write(model[:4]), FadeIn(per), run_time=1.2)
            self.wait_until_bookmark("b")
            self.play(Write(model[4:]), FadeIn(fee), run_time=1)
            self.wait_until_bookmark("check")
            self.play(Write(check), FadeIn(check_note), run_time=1.5)
        self.clear()

        # c) the original text, then the equation
        self.heading(5)
        question = VGroup(
            Text("Ine betalte til sammen 5200 kroner.", font_size=28),
            hanging("c)", "Hvor mange ganger passerte hun bommen?", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        question[1].shift(RIGHT * 0.5)
        frame = SurroundingRectangle(question, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL,
                                     fill_opacity=0.25)
        VGroup(frame, question).to_edge(UP, buff=1.3)
        steps = VGroup(
            MathTex("50x + 1200", "=", "5200", font_size=56),
            MathTex("50x", "=", "4000", font_size=56),
            MathTex("x", "=", "80", font_size=56),
        )
        steps.arrange(DOWN, buff=0.45)
        for s in steps[1:]:
            s.shift(RIGHT * (steps[0][1].get_x() - s[1].get_x()))  # line up the = signs
        steps.next_to(frame, DOWN, 0.6).set_x(-0.6)
        notes = VGroup(
            Text("− 1200 på begge sider", font_size=24, color=MUTED).next_to(steps[1], RIGHT, 0.6),
            Text(": 50 på begge sider", font_size=24, color=MUTED).next_to(steps[2], RIGHT, 0.6),
        )
        notes[1].align_to(notes[0], LEFT)
        answer = Text("Ine passerte bommen 80 ganger.", font_size=32, weight=BOLD)
        check = MathTex(r"50 \cdot 80 + 1200 = 4000 + 1200 = 5200", font_size=40, color=MUTED)
        VGroup(answer, check).arrange(DOWN, buff=0.55).next_to(steps, DOWN, 0.6).set_x(0)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"{mark('q')}Til slutt c. Ine betalte til sammen fem tusen to hundre kroner. Hvor mange ganger passerte "
            f"hun bommen? {mark('eq')}Vi setter modellen lik fem tusen to hundre. {mark('s1')}Først trekker vi fra årsavgiften. Da er femti x lik fire tusen. {mark('s2')}Så deler "
            f"vi på femti, og får at x er lik åtti. {mark('ans')}Ine passerte bommen åtti ganger. {mark('check')}Sjekk: "
            "femti ganger åtti pluss tusen to hundre er fem tusen to hundre. Det stemmer."
        ):
            self.wait_until_bookmark("q")
            self.play(FadeIn(frame), Write(question), run_time=1.8)
            self.wait_until_bookmark("eq")
            self.play(Write(steps[0]), run_time=1.2)
            self.wait_until_bookmark("s1")
            self.play(FadeIn(notes[0]), Write(steps[1]), run_time=1.2)
            self.wait_until_bookmark("s2")
            self.play(FadeIn(notes[1]), Write(steps[2]), run_time=1.2)
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box), run_time=1.2)
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=1.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(RULE, font_size=72).shift(UP * 1.6)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. a er stigningstallet: endringen når x øker med 1, som kroner per time", font_size=28),
            Text("2. b er konstantleddet: verdien når x = 0, som en fast avgift", font_size=28),
            Text("3. På grafen: b der linja krysser y-aksen. Se på skalaen når du leser av a.", font_size=28),
            Text("4. Når noe minker, er a negativ", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: en lineær funksjon er f av x er lik a ganger x pluss b. a er stigningstallet, "
            "endringen per enhet, som kroner per time. b er konstantleddet, verdien når x er null, som en fast "
            "avgift. På grafen finner du b der linja krysser y-aksen, og når du leser av a, ser du på skalaen. "
            "Og når noe minker, er a negativ. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
