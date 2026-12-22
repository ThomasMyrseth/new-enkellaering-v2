"""Horisontal asymptote for (ax + b)/(cx + d) · Matematikk 1T · Funksjoner · Rasjonale funksjoner og asymptoter.

Content: server/knowledge_base/1t/funksjoner/rasjonale-funksjoner.md, rule «Horisontal asymptote for
(ax + b)/(cx + d)», with its «Vanlig feil» (b/d is f(0)), and the key points that a graph may cross a horizontal
asymptote for small x and that equal degrees give the ratio of the leading coefficients.
Exam task: Eksamen 1T vår 2023 (MAT1021, LK20), del 1, oppgave 4, Utdanningsdirektoratet, PDF page 14.
The task is a figure; the video redraws it from the PDF (asymptotes x = 1 and y = 3, through (0, 6), (2, 0),
(4, 2) and (−2, 4)). The vertical asymptote is its own video (vertikal_asymptote.py); this one points to it once.
The solutions are our own. Every number was checked with sympy: (4x + 2)/(2x − 1) tends to 2 at ±∞, 4/2 = 2,
2x − 1 = 0 gives x = 1/2 with numerator 4, f(0) = 2/(−1) = −2 = b/d, f(x) = 2 has no solution, f = 2 + 2/(x − 1/2),
f(1) = 6, f(9) = 38/17, f(−7) = 26/15, f(10) = 42/19 ≈ 2,21, f(100) = 402/199 ≈ 2,02, f(1000) = 4002/1999 ≈ 2,002,
f(−1000) = 3998/2001 ≈ 1,998, f = (4 + 2/x)/(2 − 1/x) with 2/x, 1/x → 0, 4x/2x = 2; in general
(ax + b)/(cx + d) → a/c, equals a/c nowhere unless bc = ad, and is b/d at x = 0; (2x² + 4x)/(x² + 2) tends to
2/1 = 2, g(1) = 6/3 = 2 is its only crossing of y = 2, x² + 2 has no real zero, zeros 0 and −2; exam: a/1 = 3
gives a = 3, b/(−1) = 6 gives b = −6, (3x − 6)/(x − 1) has x − 1 = 0 at 1 with numerator −3, limit 3 at ±∞,
f(0) = −6/(−1) = 6, zero x = 2, f(4) = 6/3 = 2, f(−2) = 4, f(−7) = 27/8, f(5) = 9/4, −∞ right of 1 and +∞ left
of it, and (6x − 12)/(2x − 2) is the same function.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1t/rasjonale-funksjoner/horisontal_asymptote_for_frac_ax_b_cx_d.py HorisontalAsymptote
Both passes:           ./render.sh scenes/1t/rasjonale-funksjoner/horisontal_asymptote_for_frac_ax_b_cx_d.py HorisontalAsymptote [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hvordan finner du den horisontale asymptoten? | 1T matematikk"
RULE = (
    r"f(x) = \frac{ax + b}{cx + d},\quad c \neq 0",
    r"\Rightarrow\; y = \frac{a}{c} \text{ er horisontal asymptote}",
)
A, B, C, D = 5, 8, 10, 13  # glyphs of a, b, c and d in MathTex(r"f(x) = \frac{ax + b}{cx + d}")[0]
TOPIC_URL = "enkellaering.no/pensum/1t/funksjoner/rasjonale-funksjoner"
AGENDA = [
    "Hva er en horisontal asymptote?",
    "Hvorfor blir det a delt på c?",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Layout: the graph on the left, the algebra in a column on the right.
GRAPH_CENTER = LEFT * 3.4 + DOWN * 0.45
RIGHT_X = 3.6  # centre of the right-hand column
EXAMPLE = ([-7, 9, 1], [-4, 8, 1])  # x and y ranges for (4x + 2)/(2x − 1)
F = r"f(x) = \frac{4x + 2}{2x - 1}"


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def example_f(x: float) -> float:
    return (4 * x + 2) / (2 * x - 1)


def cross_g(x: float) -> float:
    return (2 * x * x + 4 * x) / (x * x + 2)


def exam_f(x: float) -> float:
    return (3 * x - 6) / (x - 1)


def graph_axes(x_range, y_range, x_numbers, y_numbers, font_size: int = 20) -> Axes:
    """The graph on the left, numbered only where no asymptote or curve runs through the number."""
    axes = Axes(
        x_range=x_range, y_range=y_range, x_length=5.8, y_length=5.0,
        axis_config={"color": AXIS, "font_size": font_size},
    ).move_to(GRAPH_CENTER)
    axes.x_axis.add_numbers(x_numbers, font_size=font_size)
    axes.y_axis.add_numbers(y_numbers, font_size=font_size)
    return axes


def example_axes() -> Axes:
    # no −2 on the y-axis: the graph crosses it there; no 2: the asymptote
    return graph_axes(*EXAMPLE, [-6, -4, -2, 2, 4, 6, 8], [-4, 4, 6, 8])


def cut(f, inside: float, outside: float, y_lo: float, y_hi: float) -> float:
    """Where f leaves the axes between `inside` (on the axes) and `outside` (the asymptote), by bisection.
    40 halvings stop far short of evaluating f at the asymptote itself."""
    for _ in range(40):
        mid = (inside + outside) / 2
        if y_lo <= f(mid) <= y_hi:
            inside = mid
        else:
            outside = mid
    return inside


def pieces(axes: Axes, f, a: float, color=FG, width: float = 5) -> VGroup:
    """The graph of f on each side of the asymptote x = a, cut where it leaves the axes: it is never drawn
    across the asymptote. A fine step, since the default one makes the steep part jagged."""
    x_lo, x_hi = axes.x_range[:2]
    y_lo, y_hi = axes.y_range[:2]
    left = axes.plot(f, x_range=[x_lo, cut(f, x_lo, a, y_lo, y_hi), 0.01], color=color, stroke_width=width)
    right = axes.plot(f, x_range=[cut(f, x_hi, a, y_lo, y_hi), x_hi, 0.01], color=color, stroke_width=width)
    return VGroup(left, right)


def vline(axes: Axes, a: float, color=ACCENT, width: float = 4) -> DashedLine:
    return DashedLine(axes.c2p(a, axes.y_range[0]), axes.c2p(a, axes.y_range[1]), color=color, stroke_width=width,
                      dash_length=0.12)


def hline(axes: Axes, b: float, color=ACCENT) -> DashedLine:
    return DashedLine(axes.c2p(axes.x_range[0], b), axes.c2p(axes.x_range[1], b), color=color, stroke_width=4,
                      dash_length=0.12)


def grid(axes: Axes) -> VGroup:
    """The exam figure's grid: a thin line at every whole number, behind the axes."""
    (x0, x1), (y0, y1) = axes.x_range[:2], axes.y_range[:2]
    return VGroup(
        *(Line(axes.c2p(i, y0), axes.c2p(i, y1)) for i in range(int(x0), int(x1) + 1)),
        *(Line(axes.c2p(x0, j), axes.c2p(x1, j)) for j in range(int(y0), int(y1) + 1)),
    ).set_stroke(LINE, 2)


def step(text: str, *body: Mobject, buff: float = 0.15) -> VGroup:
    """A numbered step in the right-hand column: a small grey caption over its maths."""
    return VGroup(Text(text, font_size=24, color=MUTED), *body).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def column(*items: Mobject, buff: float = 0.45, y: float = 0.0) -> VGroup:
    col = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)
    fit(col, 5.9)
    return col.move_to([RIGHT_X, y, 0])


def check() -> MathTex:
    return MathTex(r"\checkmark", font_size=40, color=GREEN)


class HorisontalAsymptote(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.why()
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

    def rule_card(self, font_size: int = 38, width: float = 5.8) -> VGroup:
        rules = VGroup(*(MathTex(r, font_size=font_size) for r in RULE)).arrange(DOWN, buff=0.25)
        fit(rules, width - 0.6)
        card = SurroundingRectangle(rules, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rules)

    def example_picture(self) -> tuple[Axes, VGroup, DashedLine, MathTex, MathTex]:
        """(4x + 2)/(2x − 1) with its asymptote y = 2, labelled under the line's right end (the graph is above it)."""
        axes = example_axes()
        graph = pieces(axes, example_f, 0.5)
        line = hline(axes, 2)
        name = MathTex(r"y = 2", font_size=30, color=ACCENT).next_to(axes.c2p(9, 2), DOWN, 0.12, RIGHT)
        label = MathTex(F, font_size=34).next_to(axes, UP, 0.1)
        return axes, graph, line, name, label

    # --- intro: a point runs out along each branch towards y = 2, then the agenda --------------

    def intro(self):
        axes, graph, line, name, label = self.example_picture()
        right_x = ValueTracker(1.0)
        left_x = ValueTracker(0.0)
        right_dot = always_redraw(lambda: Dot(axes.c2p(right_x.get_value(), example_f(right_x.get_value())),
                                              radius=0.1, color=ACCENT))
        left_dot = always_redraw(lambda: Dot(axes.c2p(left_x.get_value(), example_f(left_x.get_value())),
                                             radius=0.1, color=ACCENT))

        title = fit(Text("Horisontal asymptote", font_size=56, weight=BOLD), 5.8)
        sub = fit(Text("Matematikk 1T · Rasjonale funksjoner", font_size=26, color=MUTED), 5.8)
        card = self.rule_card()
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to([RIGHT_X, 0.2, 0])
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label, right, brand)

        with self.voiceover(
            "Hva skjer med en brøk når x blir svært stor? Se på grafen til f av x lik fire x pluss to, delt på to "
            f"x minus én. {mark('right')}Når x vokser, flater grafen ut. {mark('left')}Og når x blir et stort "
            f"negativt tall, flater den også ut. {mark('line')}Begge veier legger grafen seg inntil den samme "
            f"vannrette linja, y lik to. {mark('name')}En slik linje kaller vi en horisontal asymptote. For denne "
            "typen brøk finner du den med én enkel divisjon."
        ):
            self.wait_until_bookmark("right")
            self.add(right_dot)
            self.play(right_x.animate.set_value(9), run_time=2.5, rate_func=rate_functions.ease_out_sine)
            self.wait_until_bookmark("left")
            self.add(left_dot)
            self.play(left_x.animate.set_value(-7), run_time=2.5, rate_func=rate_functions.ease_out_sine)
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(name), run_time=1.2)
            self.wait_until_bookmark("name")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
        right_dot.clear_updaters()
        left_dot.clear_updaters()

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for nm, t in zip(names, AGENDA):
            shown = self.chapters.shown(t)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(nm, LEFT, 0.45)
            times.add(time.align_to(nm[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva en horisontal asymptote er, og hvordan du finner den. "
            f"{mark('r2')}Så ser vi hvorfor regelen virker. {mark('r3')}Vi går gjennom de vanligste feilene, "
            f"{mark('r4')}løser en ekte eksamensoppgave, {mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, line, name, label, right_dot, left_dot, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, r in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er en horisontal asymptote ------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        axes, graph, line, name, label = self.example_picture()
        what = Text("En vannrett linje som grafen nærmer\nseg når x blir svært stor", font_size=28,
                    line_spacing=1.2)
        card = self.rule_card(40)
        top = card[1][0][0]
        parts = VGroup(
            MathTex(r"a:", r"\ \text{tallet foran } x \text{ i telleren}", font_size=30),
            MathTex(r"c:", r"\ \text{tallet foran } x \text{ i nevneren}", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        for p in parts:
            p[0].set_color(ACCENT)
            p[1].set_color(MUTED)
        column(what, card, parts, buff=0.55, y=0.1)
        with self.voiceover(
            "En horisontal asymptote er en vannrett linje som grafen nærmer seg når x blir svært stor, både mot "
            f"høyre og mot venstre. {mark('line')}Her er det linja y lik to. {mark('rule')}Regelen gjelder brøker "
            "med et førstegradsuttrykk både oppe og nede: a x pluss b, delt på c x pluss d, der c ikke er null. "
            f"{mark('res')}Da er den horisontale asymptoten y lik a delt på c. {mark('ac')}a og c er tallene foran "
            "x, i telleren og i nevneren. Konstantleddene b og d bruker du ikke."
        ):
            self.play(Create(axes), FadeIn(graph), FadeIn(label), FadeIn(what), run_time=1.5)
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(name))
            self.wait_until_bookmark("rule")
            self.play(FadeIn(card[0]), Write(card[1][0]))
            self.wait_until_bookmark("res")
            self.play(Write(card[1][1]))
            self.wait_until_bookmark("ac")
            self.play(top[A].animate.set_color(ACCENT), top[C].animate.set_color(ACCENT),
                      FadeIn(parts, shift=UP * 0.15))
        self.clear()

        self.heading(1)
        axes, graph, line, name, label = self.example_picture()
        v_line = vline(axes, 0.5, MUTED, 3)
        # the bottom right of x = 1/2 is empty: the right branch lies above y = 2
        v_name = MathTex(r"x = \tfrac{1}{2}", font_size=30, color=MUTED).next_to(axes.c2p(0.5, -4), RIGHT, 0.15)
        v_name.shift(UP * 0.35)
        f = MathTex(F, font_size=44)
        steps = (
            step("1  Tallene foran x", MathTex(r"a = 4, \quad c = 2", font_size=40)),
            step("2  Del a på c", MathTex(r"y = \frac{a}{c} = \frac{4}{2} = 2", font_size=40)),
        )
        answer = MathTex(r"\text{Horisontal asymptote: } y = 2", font_size=40)
        column(f, *steps, answer, buff=0.5, y=0.1)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            "La oss bruke regelen på funksjonen fra starten: f av x er fire x pluss to, delt på to x minus én. "
            f"{mark('s1')}Tallet foran x i telleren er fire, og tallet foran x i nevneren er to. Så a er fire, og "
            f"c er to. {mark('s2')}Del a på c: fire delt på to er to. {mark('s3')}Den horisontale asymptoten er y "
            f"lik to, {mark('line')}akkurat den linja grafen la seg inntil. {mark('va')}Den loddrette linja, x lik "
            "en halv, er den vertikale asymptoten. Den har sin egen video."
        ):
            self.play(Create(axes), FadeIn(graph), Write(f), run_time=1.5)
            self.wait_until_bookmark("s1")
            self.play(f[0][A].animate.set_color(ACCENT), f[0][C].animate.set_color(ACCENT))
            self.play(FadeIn(steps[0][0]), Write(steps[0][1]))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(steps[1][0]), Write(steps[1][1]))
            self.wait_until_bookmark("s3")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(name))
            self.wait_until_bookmark("va")
            self.play(Create(v_line), FadeIn(v_name))
        self.wait(0.5)
        self.clear()

    # --- 2 · hvorfor a delt på c ------------------------------------------------------------------

    def why(self):
        self.section(2)
        axes, graph, line, name, label = self.example_picture()
        rows = VGroup(
            MathTex(r"f(10) = \frac{42}{19} \approx 2{,}21", font_size=40),
            MathTex(r"f(100) = \frac{402}{199} \approx 2{,}02", font_size=40),
            MathTex(r"f(1000) = \frac{4002}{1999} \approx 2{,}002", font_size=40),
            MathTex(r"f(-1000) = \frac{-3998}{-2001} \approx 1{,}998", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        caption = Text("Sett inn store tall", font_size=24, color=MUTED)
        column(caption, rows, buff=0.3, y=0.0)
        with self.voiceover(
            "Hvorfor blir det fire delt på to? Prøv med store tall. "
            f"{mark('t1')}f av ti er førtito delt på nitten, omtrent to komma to én. {mark('t2')}f av hundre er "
            f"omtrent to komma null to. {mark('t3')}Og f av tusen er omtrent to komma null null to. {mark('t4')}Med "
            f"x lik minus tusen får du omtrent én komma ni ni åtte. {mark('near')}Jo større x er, positiv eller "
            "negativ, jo nærmere to kommer f av x."
        ):
            self.play(Create(axes), FadeIn(graph), FadeIn(label), Create(line), FadeIn(name), FadeIn(caption),
                      run_time=1.5)
            for key, r in zip(("t1", "t2", "t3", "t4"), rows):
                self.wait_until_bookmark(key)
                self.play(Write(r), run_time=1)
            self.wait_until_bookmark("near")
            self.play(Indicate(name, color=ACCENT), Circumscribe(rows, color=ACCENT, fade_out=True), run_time=1.5)
        self.clear()

        self.heading(2)
        big = MathTex(r"f(1000) = \frac{4000 + 2}{2000 - 1}", font_size=46)
        small = Text("Konstantleddene betyr nesten ingenting", font_size=26, color=MUTED)
        approx = MathTex(r"\frac{4x + 2}{2x - 1}", r"\approx \frac{4x}{2x}", r"= \frac{4}{2} = 2", font_size=46)
        exact = MathTex(r"\frac{4x + 2}{2x - 1} = \frac{4 + \frac{2}{x}}{2 - \frac{1}{x}}",
                        r"\;\to\; \frac{4 + 0}{2 - 0} = 2", font_size=46)
        general = MathTex(r"\frac{ax + b}{cx + d} \approx \frac{ax}{cx} = \frac{a}{c}", font_size=50)
        body = VGroup(VGroup(big, small).arrange(DOWN, buff=0.2), approx, exact, general).arrange(DOWN, buff=0.45)
        fit(body, config.frame_width - 2).move_to(DOWN * 0.45)
        general_box = SurroundingRectangle(general, color=ACCENT, buff=0.2, corner_radius=0.08,
                                           fill_color=FILL, fill_opacity=0.35)
        with self.voiceover(
            "Se på f av tusen. Telleren er fire tusen pluss to, og nevneren er to tusen minus én. "
            f"{mark('small')}Toeren og eneren betyr nesten ingenting ved siden av fire tusen og to tusen. "
            f"{mark('approx')}Når x er stor, er f av x derfor omtrent fire x delt på to x. {mark('cancel')}x "
            f"forkortes bort, og igjen står fire delt på to, som er to. {mark('exact')}Vil du skrive det helt presist, "
            "deler du teller og nevner på x. Når x blir stor, går to delt på x og én delt på x mot null, og brøken "
            f"går mot fire delt på to. {mark('gen')}Det samme skjer med alle slike brøker: når x blir stor, er det "
            "bare a x og c x som teller, og brøken nærmer seg a delt på c."
        ):
            self.play(Write(big), run_time=1.5)
            self.wait_until_bookmark("small")
            # glyphs 12–13 and 19–20: «+ 2» and «− 1» after f(1000) =
            self.play(big[0][12:14].animate.set_opacity(0.3), big[0][19:21].animate.set_opacity(0.3), FadeIn(small))
            self.wait_until_bookmark("approx")
            self.play(Write(approx[0]))
            self.play(approx[0][2:4].animate.set_opacity(0.3), approx[0][7:9].animate.set_opacity(0.3),
                      Write(approx[1]))
            self.wait_until_bookmark("cancel")
            self.play(Write(approx[2]))
            self.wait_until_bookmark("exact")
            self.play(Write(exact[0]), run_time=1.5)
            self.play(Write(exact[1]))
            self.wait_until_bookmark("gen")
            self.play(FadeIn(general_box), Write(general))
        self.wait(0.5)
        self.clear()

    # --- 3 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes, graph, line, name, label = self.example_picture()
        fake = hline(axes, -2, RED)
        fake_name = MathTex(r"y = -2", font_size=30, color=RED).next_to(axes.c2p(9, -2), DOWN, 0.12, RIGHT)
        meet = Dot(axes.c2p(0, -2), radius=0.1, color=GREEN)
        meet_name = MathTex(r"(0,\ -2)", font_size=30, color=GREEN).next_to(meet, DL, 0.12)
        f = MathTex(F, font_size=42)
        wrong = MathTex(r"y = \frac{b}{d} = \frac{2}{-1} = -2\ ?", font_size=40, color=RED)
        right = VGroup(
            MathTex(r"f(0) = \frac{4 \cdot 0 + 2}{2 \cdot 0 - 1} = \frac{2}{-1} = -2", font_size=38, color=GREEN),
            Text("skjæringen med y-aksen", font_size=26, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        correct = MathTex(r"y = \frac{a}{c} = \frac{4}{2} = 2", font_size=40, color=GREEN)
        column(f, wrong, right, correct, buff=0.45, y=-0.1)
        correct_box = SurroundingRectangle(correct, color=GREEN, buff=0.15)
        with self.voiceover(
            "Den første feilen er å bruke konstantleddene. "
            f"{mark('w')}Noen deler b på d, altså to delt på minus én, og svarer y lik minus to. {mark('g')}Men se "
            "på grafen: den går rett gjennom linja y lik minus to, der den skjærer y-aksen. "
            f"{mark('x')}Da kan det ikke være en asymptote. {mark('f0')}To delt på minus én er nemlig f av null. "
            "Setter du inn x lik null, forsvinner x-leddene, og bare konstantleddene står igjen. "
            f"{mark('r')}Asymptoten handler om store x, og da er det x-leddene som teller: fire delt på to, y lik to."
        ):
            self.play(Create(axes), FadeIn(graph), FadeIn(line), FadeIn(name), Write(f), run_time=1.5)
            self.wait_until_bookmark("w")
            self.play(f[0][B].animate.set_color(RED), f[0][D].animate.set_color(RED), Write(wrong), Create(fake),
                      FadeIn(fake_name))
            self.wait_until_bookmark("g")
            self.play(GrowFromCenter(meet), FadeIn(meet_name))
            self.wait_until_bookmark("x")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeOut(fake), FadeOut(fake_name))
            self.wait_until_bookmark("f0")
            self.play(Write(right[0]), run_time=1.5)
            self.play(FadeIn(right[1]))
            self.wait_until_bookmark("r")
            self.play(f[0][B].animate.set_color(FG), f[0][D].animate.set_color(FG),
                      f[0][A].animate.set_color(GREEN), f[0][C].animate.set_color(GREEN), Write(correct))
            self.play(Create(correct_box))
        self.clear()

        self.heading(3)
        # no −2 or 0 on the x-axis (the graph crosses there) and no 2 on the y-axis (the asymptote)
        axes = graph_axes([-8, 10, 1], [-2, 4, 1], [-8, -6, -4, 2, 4, 6, 8], [-2, -1, 1, 3, 4])
        curve = axes.plot(cross_g, x_range=[-8, 10, 0.02], color=FG, stroke_width=5)
        line = hline(axes, 2)
        name = MathTex(r"y = 2", font_size=30, color=ACCENT).next_to(axes.c2p(10, 2), DOWN, 0.12, RIGHT)
        meet = Dot(axes.c2p(1, 2), radius=0.1, color=GREEN)
        meet_name = MathTex(r"(1,\ 2)", font_size=30, color=GREEN).next_to(meet, DR, 0.1)
        g = MathTex(r"g(x) = \frac{2x^2 + 4x}{x^2 + 2}", font_size=42)
        ha = step("Samme grad: del tallene foran x²", MathTex(r"y = \frac{2}{1} = 2", font_size=40))
        wrong = Text("Grafen kan aldri krysse asymptoten?", font_size=28, color=RED)
        right = MathTex(r"g(1) = \frac{2 + 4}{1 + 2} = \frac{6}{3} = 2", font_size=40, color=GREEN)
        note = Text("Asymptoten sier bare hva som\nskjer når x blir svært stor", font_size=26, color=MUTED,
                    line_spacing=1.2)
        # the claim first: it is on screen while the voice states it, before g exists
        column(wrong, g, ha, right, note, buff=0.42, y=-0.1)
        with self.voiceover(
            "Den andre feilen er å tro at grafen aldri kan krysse en horisontal asymptote. Grafen til f krysser "
            f"riktignok aldri y lik to. Men det er ikke en regel for alle funksjoner. {mark('g')}Se på g av x lik "
            f"to x i andre pluss fire x, delt på x i andre pluss to. {mark('ha')}Telleren og nevneren har samme "
            "grad, så du deler tallene foran x i andre: to delt på én. Asymptoten er y lik to her også. "
            f"{mark('cross')}Men g av én er seks delt på tre, altså to. Grafen krysser asymptoten i punktet én, to, "
            f"{mark('far')}og nærmer seg den likevel når x blir stor. En asymptote sier bare hva som skjer langt "
            "ute, ikke nær origo."
        ):
            self.play(Create(axes), Create(line), FadeIn(name), FadeIn(wrong), run_time=1.2)
            self.wait_until_bookmark("g")
            self.play(Write(g), Create(curve), run_time=2.5)
            self.wait_until_bookmark("ha")
            self.play(FadeIn(ha[0]), Write(ha[1]))
            self.wait_until_bookmark("cross")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), Write(right))
            self.play(GrowFromCenter(meet), FadeIn(meet_name))
            self.wait_until_bookmark("far")
            self.play(FadeIn(note))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_figure(self) -> tuple[Axes, VGroup]:
        """The figure from the task (PDF page 14): asymptotes x = 1 and y = 3, on a grid of whole numbers."""
        # no 1 or 2 on the x-axis (the asymptote and the graph cross there), no 3 or 6 on the y-axis;
        # no −1 on the x-axis either: it runs into the y-axis numbers at the origin
        axes = graph_axes([-8, 10, 1], [-4, 9, 1], [-7, -6, -5, -4, -3, -2, 3, 4, 5, 6, 7, 8, 9],
                          [-3, -2, -1, 1, 2, 4, 5, 7, 8], font_size=18)
        figure = VGroup(grid(axes), axes, vline(axes, 1), hline(axes, 3), pieces(axes, exam_f, 1))
        return axes, figure

    def exam_task(self):
        self.section(4)
        axes, figure = self.exam_figure()
        source = VGroup(
            Text("Eksamen 1T vår 2023 · Del 1 · Oppgave 4", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        # Word for word from the task (bokmål, PDF page 14); the line breaks are ours.
        task = VGroup(
            MarkupText("Nedenfor ser du grafen til en\nrasjonal funksjon <i>f</i>.", font_size=30,
                       line_spacing=1.2),
            MarkupText("Bestem <i>f</i>(<i>x</i>). Husk å argumentere\nfor at svaret ditt er riktig.",
                       font_size=30, line_spacing=1.2),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        frame = SurroundingRectangle(task, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL,
                                     fill_opacity=0.25)
        right = column(source, VGroup(frame, task), buff=0.5, y=0.3)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2023, del én, uten hjelpemidler. "
            f"{mark('task')}Nedenfor ser du grafen til en rasjonal funksjon f. Bestem f av x. Husk å argumentere "
            f"for at svaret ditt er riktig. {mark('look')}Grafen har en loddrett og en vannrett asymptote, og den "
            "skjærer begge aksene. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(figure[:2]), Create(figure[4]), FadeIn(source), run_time=1.5)
            self.play(Create(figure[2]), Create(figure[3]))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
            self.wait_until_bookmark("look")
            self.play(Indicate(figure[2], color=ACCENT), Indicate(figure[3], color=ACCENT), run_time=1.5)
        self.wait(1)
        self.play(FadeOut(right), run_time=0.6)

        # the top right of x = 1 is empty (the right branch lies below y = 3), as is the line's right end above it
        v_name = MathTex(r"x = 1", font_size=28, color=ACCENT).next_to(axes.c2p(1, 9), RIGHT, 0.15).shift(DOWN * 0.2)
        h_name = MathTex(r"y = 3", font_size=28, color=ACCENT).next_to(axes.c2p(10, 3), UP, 0.1, RIGHT)
        top = Dot(axes.c2p(0, 6), radius=0.09, color=ACCENT)
        top_name = MathTex(r"(0,\ 6)", font_size=28, color=ACCENT).next_to(top, LEFT, 0.25).shift(UP * 0.05)
        form = MathTex(r"f(x) = \frac{ax + b}{cx + d}", font_size=40)
        steps = (
            step("1  Vertikal asymptote x = 1", MathTex(r"\text{Nevner } x - 1:\ \ c = 1,\ d = -1", font_size=36)),
            step("2  Horisontal asymptote y = 3",
                 MathTex(r"\frac{a}{c} = \frac{a}{1} = 3 \;\Rightarrow\; a = 3", font_size=36)),
            step("3  Grafen går gjennom (0, 6)",
                 MathTex(r"f(0) = \frac{b}{d} = \frac{b}{-1} = 6 \;\Rightarrow\; b = -6", font_size=36)),
        )
        answer = MathTex(r"f(x) = \frac{3x - 6}{x - 1}", font_size=42)
        column(form, *steps, answer, buff=0.35, y=-0.45)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            "Vi prøver en brøk av typen a x pluss b, delt på c x pluss d. "
            f"{mark('s1')}Den loddrette asymptoten er x lik én. Der må nevneren være null, så vi velger nevneren "
            f"x minus én. Da er c lik én og d lik minus én. {mark('s2')}Den vannrette asymptoten er y lik tre. "
            f"Etter regelen er den a delt på c, altså a delt på én. Da må a være tre. {mark('s3')}Nå mangler bare "
            "b. Grafen skjærer y-aksen i seks, så f av null er seks. f av null er b delt på d, altså b delt på "
            f"minus én, og da er b lik minus seks. {mark('ans')}Altså er f av x lik tre x minus seks, delt på x "
            "minus én. Her ble b delt på d lik seks: skjæringen med y-aksen, ikke asymptoten."
        ):
            self.play(Write(form))
            self.wait_until_bookmark("s1")
            self.play(FadeIn(steps[0][0]), Write(steps[0][1]), FadeIn(v_name))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(steps[1][0]), Write(steps[1][1]), FadeIn(h_name))
            self.wait_until_bookmark("s3")
            self.play(GrowFromCenter(top), FadeIn(top_name))
            self.play(FadeIn(steps[2][0]), Write(steps[2][1]))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.wait(0.5)

        zero = Dot(axes.c2p(2, 0), radius=0.09, color=ACCENT)
        zero_name = MathTex(r"(2,\ 0)", font_size=28, color=ACCENT).move_to(axes.c2p(3.6, -1.9))
        proofs = VGroup(
            MathTex(r"x = 1:\ \ 3 \cdot 1 - 6 = -3 \neq 0", font_size=36),
            MathTex(r"y = \frac{a}{c} = \frac{3}{1} = 3", font_size=36),
            MathTex(r"f(0) = \frac{-6}{-1} = 6", font_size=36),
            MathTex(r"3x - 6 = 0 \;\Leftrightarrow\; x = 2", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        ticks = VGroup(*(check().next_to(p, RIGHT, 0.3) for p in proofs))
        argue = VGroup(Text("Sjekk mot figuren", font_size=24, color=MUTED), VGroup(proofs, ticks)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.25)
        boxed = VGroup(answer, answer_box)
        VGroup(boxed.copy(), argue).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([RIGHT_X, -0.3, 0])
        with self.voiceover(
            f"Oppgaven ber deg argumentere, så sjekk svaret mot figuren. {mark('c1')}Nevneren er null i x lik én, og "
            "telleren er minus tre der, altså ikke null. Da er x lik én en vertikal asymptote. "
            f"{mark('c2')}a delt på c er tre delt på én, så y lik tre er den horisontale. {mark('c3')}f av null er "
            f"minus seks delt på minus én, altså seks. {mark('c4')}Og telleren er null når x er to, så grafen "
            "skjærer x-aksen i to. Alt stemmer med figuren."
        ):
            self.play(FadeOut(VGroup(form, *steps)), boxed.animate.next_to(argue, UP, 0.45, LEFT),
                      FadeIn(argue[0]))
            for key, p, t in zip(("c1", "c2", "c3", "c4"), proofs, ticks):
                self.wait_until_bookmark(key)
                self.play(Write(p), run_time=1)
                self.play(FadeIn(t, scale=1.5), run_time=0.4)
                if key == "c4":
                    self.play(GrowFromCenter(zero), FadeIn(zero_name))
        self.wait(1)
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        card = self.rule_card(46, width=7.5).shift(UP * 1.35)
        recap = VGroup(
            Text("1. Horisontal asymptote: y = a/c, tallene foran x", font_size=28),
            Text("2. Ikke b/d: det er f(0), skjæringen med y-aksen", font_size=28),
            Text("3. Den viser hva som skjer når x blir svært stor", font_size=28),
            Text("4. Andre grafer kan krysse den for små x", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.5)
        fit(recap, config.frame_width - 1.2)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: for a x pluss b, delt på c x pluss d, er den horisontale asymptoten y lik a delt på "
            f"c, tallene foran x. {mark('c2')}Ikke del b på d. Det gir f av null, skjæringen med y-aksen. "
            f"{mark('c3')}Asymptoten viser hva som skjer når x blir svært stor, positiv eller negativ. "
            f"{mark('c4')}Og for små x kan andre grafer godt krysse den. {mark('more')}Vil du øve mer, finner du "
            "oppgaver med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            self.play(FadeIn(recap[0], shift=RIGHT * 0.2))
            for key, r in zip(("c2", "c3", "c4"), recap[1:]):
                self.wait_until_bookmark(key)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
