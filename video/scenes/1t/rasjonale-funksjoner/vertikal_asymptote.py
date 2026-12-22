"""Vertikal asymptote · Matematikk 1T · Funksjoner · Rasjonale funksjoner og asymptoter.

Content: server/knowledge_base/1t/funksjoner/rasjonale-funksjoner.md, rule «Vertikal asymptote», and the key
points on a hole where the numerator is also 0 and on writing asymptotes as equations.
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 1, Utdanningsdirektoratet, PDF page 13 (bokmål).
(The topic file rewrites it as (6x + 4)/(3x − 6); the video uses the original (12x − 3)/(2x + 1).) The
horizontal asymptote is its own rule and video; the exam part shows it briefly because the task asks for
every asymptote. The solutions are our own. Every number was checked with sympy: (2x + 1)/(x − 3) has
x − 3 = 0 for x = 3, 2 · 3 + 1 = 7, limits +∞ from the right and −∞ from the left, f(3,01) = 7,02/0,01 =
702, f(2,99) = 6,98/(−0,01) = −698, 7/0,1 = 70, 7/0,01 = 700, 7/0,001 = 7000, 7/(−0,01) = −700, and
2x + 1 = 0 gives x = −1/2 with denominator −7/2 = −3,5 and f(−1/2) = 0; (x² − 1)/(x − 1): 1² − 1 = 0,
x² − 1 = (x + 1)(x − 1), cancel gives x + 1 and the limit at 1 is 2, so a hole in (1, 2); exam: 2x + 1 = 0
gives x = −1/2, 12 · (−1/2) − 3 = −6 − 3 = −9, limits +∞ from the left and −∞ from the right, limit 6 at
±∞, (12x − 3)/(2x + 1) = 6 − 9/(2x + 1), f(0) = −3, zero x = 1/4.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1t/rasjonale-funksjoner/vertikal_asymptote.py VertikalAsymptote
Both passes:           ./render.sh scenes/1t/rasjonale-funksjoner/vertikal_asymptote.py VertikalAsymptote [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hva er en vertikal asymptote? | 1T matematikk"
RULE = (
    r"f(x) = \frac{p(x)}{q(x)}",
    r"q(a) = 0 \text{ og } p(a) \neq 0",
    r"\Rightarrow\; x = a \text{ er vertikal asymptote}",
)
TOPIC_URL = "enkellaering.no/pensum/1t/funksjoner/rasjonale-funksjoner"
AGENDA = [
    "Hva er en vertikal asymptote?",
    "Et eksempel steg for steg",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Layout: the graph on the left, the algebra in a column on the right.
GRAPH_CENTER = LEFT * 3.4 + DOWN * 0.45
RIGHT_X = 3.6  # centre of the right-hand column
EXAMPLE = ([-3, 9, 1], [-8, 12, 4])  # x and y ranges for (2x + 1)/(x − 3)


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def example_f(x: float) -> float:
    return (2 * x + 1) / (x - 3)


def exam_f(x: float) -> float:
    return (12 * x - 3) / (2 * x + 1)


def graph_axes(x_range, y_range, x_numbers, y_numbers, y_side=LEFT) -> Axes:
    """The graph on the left, numbered only where no asymptote or curve runs through the number.
    y_side=RIGHT puts the y-axis numbers right of the axis, clear of an asymptote just left of it."""
    axes = Axes(
        x_range=x_range, y_range=y_range, x_length=5.8, y_length=5.0,
        axis_config={"color": AXIS, "font_size": 20},
    ).move_to(GRAPH_CENTER)
    axes.x_axis.add_numbers(x_numbers, font_size=20)
    axes.y_axis.add_numbers(y_numbers, font_size=20, direction=y_side)
    return axes


def example_axes() -> Axes:
    return graph_axes(*EXAMPLE, [-2, 2, 4, 6, 8], [-8, -4, 4, 8, 12])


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


def vline(axes: Axes, a: float, color=ACCENT) -> DashedLine:
    return DashedLine(axes.c2p(a, axes.y_range[0]), axes.c2p(a, axes.y_range[1]), color=color, stroke_width=4,
                      dash_length=0.12)


def hline(axes: Axes, b: float, color=ACCENT) -> DashedLine:
    return DashedLine(axes.c2p(axes.x_range[0], b), axes.c2p(axes.x_range[1], b), color=color, stroke_width=4,
                      dash_length=0.12)


def step(text: str, *body: Mobject, buff: float = 0.15) -> VGroup:
    """A numbered step in the right-hand column: a small grey caption over its maths."""
    return VGroup(Text(text, font_size=24, color=MUTED), *body).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def column(*items: Mobject, buff: float = 0.45, y: float = 0.0) -> VGroup:
    col = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)
    fit(col, 5.9)
    return col.move_to([RIGHT_X, y, 0])


class VertikalAsymptote(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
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

    def rule_card(self, font_size: int = 38, width: float = 5.8) -> VGroup:
        rules = VGroup(*(MathTex(r, font_size=font_size) for r in RULE)).arrange(DOWN, buff=0.25)
        fit(rules, width - 0.6)
        card = SurroundingRectangle(rules, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rules)

    def example_picture(self) -> tuple[Axes, VGroup, DashedLine, MathTex, MathTex]:
        """(2x + 1)/(x − 3) with its asymptote x = 3, labelled left of the line's top (the right piece is there)."""
        axes = example_axes()
        graph = pieces(axes, example_f, 3)
        line = vline(axes, 3)
        name = MathTex(r"x = 3", font_size=30, color=ACCENT).next_to(axes.c2p(3, 12), LEFT, 0.15).shift(DOWN * 0.15)
        label = MathTex(r"f(x) = \frac{2x + 1}{x - 3}", font_size=34).next_to(axes, UP, 0.1)
        return axes, graph, line, name, label

    # --- intro: a point runs up and down along the asymptote, then the agenda ------------------

    def intro(self):
        axes, graph, line, name, label = self.example_picture()
        right_x = ValueTracker(9.0)
        left_x = ValueTracker(-3.0)
        right_dot = always_redraw(lambda: Dot(axes.c2p(right_x.get_value(), example_f(right_x.get_value())),
                                              radius=0.1, color=ACCENT))
        left_dot = always_redraw(lambda: Dot(axes.c2p(left_x.get_value(), example_f(left_x.get_value())),
                                             radius=0.1, color=ACCENT))

        title = fit(Text("Vertikal asymptote", font_size=56, weight=BOLD), 5.8)
        sub = fit(Text("Matematikk 1T · Rasjonale funksjoner", font_size=26, color=MUTED), 5.8)
        card = self.rule_card()
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to([RIGHT_X, 0.2, 0])
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label, right, brand)

        with self.voiceover(
            "Hva skjer med en brøk når nevneren nærmer seg null? Se på grafen til f av x lik to x pluss én, delt "
            f"på x minus tre. {mark('right')}Når x nærmer seg tre fra høyre, skyter grafen rett opp. "
            f"{mark('left')}Fra venstre stuper den rett ned. {mark('line')}Men den når aldri den loddrette linja "
            f"x lik tre. {mark('name')}En slik linje kaller vi en vertikal asymptote. Den ligger der nevneren er null."
        ):
            self.wait_until_bookmark("right")
            self.add(right_dot)
            self.play(right_x.animate.set_value(cut(example_f, 9, 3, -8, 12)), run_time=2.5, rate_func=rate_functions.ease_in_sine)
            self.wait_until_bookmark("left")
            self.add(left_dot)
            self.play(left_x.animate.set_value(cut(example_f, -3, 3, -8, 12)), run_time=2.5, rate_func=rate_functions.ease_in_sine)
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
            f"I denne videoen ser vi først {mark('r1')}hva en vertikal asymptote er, og hvorfor den oppstår. "
            f"{mark('r2')}Så finner vi asymptoten i et eksempel, steg for steg. {mark('r3')}Vi går gjennom de "
            f"vanligste feilene, {mark('r4')}løser en ekte eksamensoppgave, {mark('r5')}og oppsummerer til slutt."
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

    # --- 1 · hva er en vertikal asymptote --------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        axes, graph, line, name, label = self.example_picture()
        what = Text("En loddrett linje som grafen\nnærmer seg, men aldri når", font_size=28, line_spacing=1.2)
        card = self.rule_card(40)
        parts = VGroup(
            MathTex(r"p(x):", r"\ \text{telleren}", font_size=32),
            MathTex(r"q(x):", r"\ \text{nevneren}", font_size=32),
        ).arrange(RIGHT, buff=0.8)
        for p in parts:
            p[1].set_color(MUTED)
        column(what, card, parts, buff=0.55, y=0.2)
        with self.voiceover(
            "En vertikal asymptote er en loddrett linje som grafen kommer nærmere og nærmere, uten å nå den. "
            f"{mark('line')}Her er det linja x lik tre. {mark('rule')}Regelen gjelder for brøker: f av x er p av x "
            f"delt på q av x, {mark('parts')}med telleren p over nevneren q. {mark('cond')}Er nevneren null i x lik "
            f"a, mens telleren ikke er null der, {mark('res')}så er linja x lik a en vertikal asymptote."
        ):
            self.play(Create(axes), FadeIn(graph), FadeIn(label), FadeIn(what), run_time=1.5)
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(name))
            self.wait_until_bookmark("rule")
            self.play(FadeIn(card[0]), Write(card[1][0]))
            self.wait_until_bookmark("parts")
            self.play(FadeIn(parts, shift=UP * 0.15))
            self.wait_until_bookmark("cond")
            self.play(Write(card[1][1]))
            self.wait_until_bookmark("res")
            self.play(Write(card[1][2]))
        self.clear()

        self.heading(1)
        near = Text("Nær x = 3 er telleren nesten 7, og nevneren nesten 0", font_size=30).move_to(UP * 2.2)
        fracs = VGroup(
            MathTex(r"\frac{7}{0{,}1} = 70", font_size=46),
            MathTex(r"\frac{7}{0{,}01} = 700", font_size=46),
            MathTex(r"\frac{7}{0{,}001} = 7000", font_size=46),
            MathTex(r"\frac{7}{-0{,}01} = -700", font_size=46),
        ).arrange(RIGHT, buff=0.75).move_to(UP * 0.85)
        fit(fracs, config.frame_width - 1.2)
        undefined = VGroup(
            MathTex(r"x = 3:\quad \frac{7}{0}", font_size=46), Text("ikke definert", font_size=30, color=ACCENT)
        ).arrange(RIGHT, buff=0.5).move_to(DOWN * 0.75)
        how = VGroup(
            Text("Slik gjør du:", font_size=26, color=MUTED),
            Text("1  Finn hvor nevneren er 0", font_size=28),
            Text("2  Sjekk at telleren ikke er 0 der", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(DOWN * 2.45)
        with self.voiceover(
            "Hvorfor skjer det? I eksemplet er telleren nesten sju når x er nær tre, mens nevneren er nesten null. "
            f"{mark('d1')}Sju delt på null komma én er sytti. {mark('d2')}Sju delt på null komma null én er sju "
            f"hundre, {mark('d3')}og delt på null komma null null én blir det sju tusen. Jo nærmere null nevneren "
            f"kommer, jo større blir brøken. {mark('neg')}Er nevneren negativ, blir svaret et stort negativt tall. "
            "Derfor skyter grafen opp på den ene siden og ned på den andre. "
            f"{mark('zero')}Og i selve x lik tre deler du på null. Det går ikke, så f er ikke definert der."
        ):
            self.play(FadeIn(near))
            for key, frac in zip(("d1", "d2", "d3", "neg"), fracs):
                self.wait_until_bookmark(key)
                self.play(FadeIn(frac, shift=UP * 0.15), run_time=0.6)
            self.wait_until_bookmark("zero")
            self.play(Write(undefined[0]))
            self.play(FadeIn(undefined[1], shift=LEFT * 0.2))
        with self.voiceover(
            f"Fremgangsmåten har to steg. {mark('s1')}Finn hvor nevneren er null. {mark('s2')}Og sjekk at telleren "
            "ikke er null i de samme punktene."
        ):
            self.play(FadeIn(how[0]))
            for i in (1, 2):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(how[i], shift=RIGHT * 0.2), run_time=0.5)
        self.clear()

    # --- 2 · et eksempel steg for steg ---------------------------------------------------------

    def example(self):
        self.section(2)
        axes, graph, line, name, label = self.example_picture()
        f = MathTex(r"f(x) = \frac{2x + 1}{x - 3}", font_size=44)
        steps = (
            step("1  Nevneren er null", MathTex(r"x - 3 = 0 \;\Leftrightarrow\; x = 3", font_size=40)),
            step("2  Sjekk telleren", MathTex(r"2 \cdot 3 + 1 = 7 \neq 0", font_size=40)),
        )
        answer = MathTex(r"\text{Vertikal asymptote: } x = 3", font_size=40)
        column(f, *steps, answer, buff=0.5, y=0.1)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            "La oss gjøre det steg for steg med funksjonen fra starten: f av x er lik to x pluss én, delt på x "
            f"minus tre. {mark('s1')}Steg én: nevneren, x minus tre, er null når x er tre. {mark('s2')}Steg to: "
            f"sjekk telleren i x lik tre. To ganger tre pluss én er sju, og sju er ikke null. {mark('s3')}Da er "
            f"x lik tre en vertikal asymptote. {mark('line')}På grafen tegner vi den som en stiplet linje."
        ):
            self.play(Create(axes), Write(f), run_time=1.5)
            for key, s in zip(("s1", "s2"), steps):
                self.wait_until_bookmark(key)
                self.play(FadeIn(s[0]), Write(s[1]))
            self.wait_until_bookmark("s3")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(name))

        near = VGroup(
            Text("Like ved asymptoten", font_size=24, color=MUTED),
            MathTex(r"f(3{,}01) = \frac{7{,}02}{0{,}01} = 702", font_size=40),
            MathTex(r"f(2{,}99) = \frac{6{,}98}{-0{,}01} = -698", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(f, DOWN, 0.5, LEFT)
        boxed = VGroup(answer, answer_box)
        target = boxed.copy().next_to(near, DOWN, 0.5, LEFT)
        with self.voiceover(
            f"{mark('near')}Sjekk det gjerne med et tall like ved. f av tre komma null én er sju komma null to, delt "
            "på null komma null én. Det er sju hundre og to, langt over toppen av figuren. "
            f"{mark('right')}Derfor går grafen rett opp når x nærmer seg tre fra høyre. {mark('left')}Like til "
            "venstre, i to komma ni ni, er nevneren minus null komma null én, og f blir minus seks hundre og "
            f"nittiåtte. {mark('down')}Der stuper grafen rett ned."
        ):
            self.wait_until_bookmark("near")
            self.play(FadeOut(VGroup(*steps)), boxed.animate.move_to(target))
            self.play(FadeIn(near[0]), Write(near[1]))
            self.wait_until_bookmark("right")
            self.play(Create(graph[1]), run_time=1.5)
            self.wait_until_bookmark("left")
            self.play(Write(near[2]))
            self.wait_until_bookmark("down")
            self.play(Create(graph[0]), run_time=1.5)
        self.wait(1)
        self.clear()

    # --- 3 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes, graph, line, name, label = self.example_picture()
        fake = vline(axes, -0.5, RED)
        zero = Dot(axes.c2p(-0.5, 0), radius=0.1, color=GREEN)
        zero_name = Text("nullpunkt", font_size=24, color=GREEN).move_to(axes.c2p(-2, 5))  # clear of the y-axis 4
        zero_arrow = Arrow(zero_name.get_bottom(), zero.get_center(), buff=0.12, color=GREEN, stroke_width=3,
                           max_tip_length_to_length_ratio=0.2)
        f = MathTex(r"f(x) = \frac{2x + 1}{x - 3}", font_size=42)
        wrong = VGroup(
            MathTex(r"2x + 1 = 0 \;\Rightarrow\; x = -\tfrac{1}{2}", font_size=40, color=RED),
            MathTex(r"\Rightarrow\ \text{asymptote?}", font_size=40, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        right = VGroup(
            MathTex(r"f\!\left(-\tfrac{1}{2}\right) = \frac{0}{-3{,}5} = 0", font_size=40, color=GREEN),
            MathTex(r"\Rightarrow\ \text{nullpunkt}", font_size=40, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        note = Text("Telleren er 0: nullpunkt\nNevneren er 0: asymptote", font_size=26, color=MUTED, line_spacing=1.2)
        column(f, wrong, right, note, buff=0.5, y=0.0)
        with self.voiceover(
            f"Den første feilen er å lete etter asymptoten i telleren. {mark('w')}To x pluss én er null når x er "
            f"minus en halv, og noen skriver at x lik minus en halv er en vertikal asymptote. {mark('x')}Det "
            f"stemmer ikke. {mark('r')}I x lik minus en halv er telleren null, mens nevneren er minus tre komma fem. "
            f"Null delt på et tall er null. {mark('g')}Der skjærer grafen x-aksen. Det er et nullpunkt, ikke en "
            f"asymptote. {mark('n')}Husk: telleren lik null gir nullpunkt, nevneren lik null gir asymptote."
        ):
            self.play(Create(axes), FadeIn(graph), FadeIn(line), FadeIn(name), Write(f), run_time=1.5)
            self.wait_until_bookmark("w")
            self.play(Write(wrong), Create(fake))
            self.wait_until_bookmark("x")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeOut(fake))
            self.wait_until_bookmark("r")
            self.play(Write(right[0]))
            self.wait_until_bookmark("g")
            self.play(GrowFromCenter(zero), FadeIn(zero_name), GrowArrow(zero_arrow), Write(right[1]))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("n")
            self.play(FadeIn(note))
        self.clear()

        self.heading(3)
        # no −1 or 1 on the x-axis and no 1 on the y-axis: the line and the dashed x = 1 cross the axes there
        axes = graph_axes([-3, 4, 1], [-2, 5, 1], [-3, -2, 2, 3, 4], [-2, -1, 2, 3, 4, 5])
        fake = vline(axes, 1, RED)
        lin = axes.plot(lambda x: x + 1, x_range=[-3, 4], color=FG, stroke_width=5)
        hole = Circle(radius=0.1, color=FG, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(axes.c2p(1, 2))
        hole_name = MathTex(r"(1,\ 2)", font_size=30).next_to(hole, DR, 0.1)
        f = MathTex(r"f(x) = \frac{x^2 - 1}{x - 1}", font_size=42)
        wrong = VGroup(
            MathTex(r"x - 1 = 0 \;\Rightarrow\; x = 1", font_size=38, color=RED),
            MathTex(r"\Rightarrow\ \text{asymptote?}", font_size=38, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        check = MathTex(r"\text{Telleren: } 1^2 - 1 = 0", font_size=38)
        right = VGroup(
            MathTex(r"\frac{(x + 1)(x - 1)}{x - 1} = x + 1,\quad x \neq 1", font_size=38, color=GREEN),
            MathTex(r"\text{Hull i } (1,\ 2)\text{, ingen asymptote}", font_size=38, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        column(f, wrong, check, right, buff=0.45, y=-0.1)
        with self.voiceover(
            f"Den andre feilen er å hoppe over steg to. {mark('f')}Ta x i andre minus én, delt på x minus én. "
            f"{mark('w')}Nevneren er null når x er én, så det er fristende å svare at x lik én er en vertikal "
            f"asymptote. {mark('chk')}Men sjekk telleren: én i andre minus én er også null. {mark('fac')}Da har "
            "teller og nevner en felles faktor. Med konjugatsetningen er telleren x pluss én ganger x minus én, og "
            "x minus én kan forkortes bort. Funksjonen er altså x pluss én, bare at den ikke er definert i x lik én. "
            f"{mark('g')}Grafen er en rett linje med et hull i punktet én, to. Ingen asymptote."
        ):
            self.play(Create(axes), run_time=1)
            self.wait_until_bookmark("f")
            self.play(Write(f))
            self.wait_until_bookmark("w")
            self.play(Write(wrong), Create(fake))
            self.wait_until_bookmark("chk")
            self.play(Write(check))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeOut(fake))
            self.wait_until_bookmark("fac")
            self.play(Write(right[0]), run_time=1.8)
            self.wait_until_bookmark("g")
            self.play(Create(lin), run_time=1.5)
            self.play(GrowFromCenter(hole), FadeIn(hole_name), Write(right[1]))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(3)
        axes = example_axes()
        line = vline(axes, 3)
        flat = hline(axes, 3, RED)
        flat_name = MathTex(r"y = 3", font_size=30, color=RED).next_to(axes.c2p(9, 3), UP, 0.12, RIGHT)
        dots = VGroup(*(Dot(axes.c2p(3, y), radius=0.09, color=ACCENT) for y in (10, 6, -6)))
        dot_names = VGroup(*(MathTex(rf"(3,\ {y})", font_size=30, color=ACCENT).next_to(d, RIGHT, 0.15)
                             for d, y in zip(dots, (10, 6, -6))))
        wrong = VGroup(
            MathTex(r"\text{Asymptote: } 3", font_size=40, color=RED),
            MathTex(r"\text{Asymptote: } y = 3", font_size=40, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        right = MathTex(r"\text{Vertikal asymptote: } x = 3", font_size=40, color=GREEN)
        note = Text("Alle punktene på linja har x = 3", font_size=26, color=MUTED)
        column(wrong, right, note, buff=0.6, y=0.2)
        with self.voiceover(
            f"Den tredje feilen gjelder hvordan du skriver svaret. {mark('w')}Bare tretallet er ikke nok. "
            f"{mark('y')}Og y lik tre er en vannrett linje, ikke den du mener. {mark('r')}En vertikal asymptote er "
            f"en loddrett linje, {mark('pts')}og alle punktene på den har x-verdien tre. Derfor skriver du "
            "likningen x lik tre."
        ):
            self.play(Create(axes), Create(line), run_time=1.2)
            self.wait_until_bookmark("w")
            self.play(Write(wrong[0]))
            self.wait_until_bookmark("y")
            self.play(Write(wrong[1]), Create(flat), FadeIn(flat_name))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("r")
            self.play(FadeOut(flat), FadeOut(flat_name), Write(right))
            self.wait_until_bookmark("pts")
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.3), FadeIn(dot_names))
            self.remove(*dots)  # LaggedStart added the dots one by one, not their group
            self.add(dots)
            self.play(FadeIn(note), Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 1 · Oppgave 1", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # Word for word from the task (bokmål, PDF page 13).
        task = VGroup(
            MarkupText("En funksjon <i>f</i> er gitt ved", font_size=32),
            MathTex(r"f(x) = \frac{12x - 3}{2x + 1}", font_size=52),
            MarkupText("Bestem likningene for eventuelle asymptoter til grafen til <i>f</i>.", font_size=32),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        task[1].set_x(task.get_x())
        fit(task, config.frame_width - 2.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            f"Nå en ekte eksamensoppgave, fra 1T våren 2025, del én, uten hjelpemidler. {mark('task')}En funksjon f "
            "er gitt ved f av x lik tolv x minus tre, delt på to x pluss én. Bestem likningene for eventuelle "
            f"asymptoter til grafen til f. {mark('hint')}Oppgaven sier asymptoter, i flertall, så du skal finne "
            "alle. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
            self.wait_until_bookmark("hint")
            self.play(Circumscribe(task[2], color=ACCENT, fade_out=True), run_time=1.5)
        self.wait(1)
        self.clear()

        self.heading(4)
        axes = graph_axes([-4, 3, 1], [-8, 16, 4], [-4, -3, -2, -1, 1, 2, 3], [-8, -4, 4, 8, 12, 16], y_side=RIGHT)
        graph = pieces(axes, exam_f, -0.5)
        v_line = vline(axes, -0.5)
        h_line = hline(axes, 6)
        # the bottom left of the vertical line is empty (the left piece lies above y = 6); the y-axis is right of it
        v_name = MathTex(r"x = -\tfrac{1}{2}", font_size=30, color=ACCENT).next_to(axes.c2p(-0.5, -8), LEFT, 0.15)
        v_name.shift(UP * 0.3)
        h_name = MathTex(r"y = 6", font_size=30, color=ACCENT).next_to(axes.c2p(3, 6), UP, 0.12, RIGHT)

        f = MathTex(r"f(x) = \frac{12x - 3}{2x + 1}", font_size=42)
        steps = (
            step("1  Nevneren er null", MathTex(r"2x + 1 = 0 \;\Leftrightarrow\; x = -\tfrac{1}{2}", font_size=38)),
            step("2  Sjekk telleren", MathTex(r"12 \cdot \left(-\tfrac{1}{2}\right) - 3 = -6 - 3 = -9 \neq 0",
                                               font_size=38)),
        )
        va = MathTex(r"\text{Vertikal asymptote: } x = -\tfrac{1}{2}", font_size=38)
        column(f, *steps, va, buff=0.5, y=0.1)
        with self.voiceover(
            f"{mark('s1')}Vi starter med nevneren. To x pluss én er null når x er minus en halv. {mark('s2')}Så "
            "sjekker vi telleren der. Tolv ganger minus en halv er minus seks, og minus seks minus tre er minus ni. "
            f"Telleren er ikke null, så det er ikke et hull. {mark('va')}Den vertikale asymptoten er x lik minus "
            "en halv."
        ):
            self.play(Create(axes), Write(f), run_time=1.5)
            for key, s in zip(("s1", "s2"), steps):
                self.wait_until_bookmark(key)
                self.play(FadeIn(s[0]), Write(s[1]), run_time=1.3)
            self.wait_until_bookmark("va")
            self.play(Write(va), Create(v_line), FadeIn(v_name))

        ha_step = step("Når x blir svært stor", MathTex(r"f(x) \approx \frac{12x}{2x} = 6", font_size=38))
        answer = VGroup(
            MathTex(r"\text{Vertikal asymptote: } x = -\tfrac{1}{2}", font_size=38),
            MathTex(r"\text{Horisontal asymptote: } y = 6", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        ha_step.next_to(f, DOWN, 0.5, LEFT)
        answer.next_to(ha_step, DOWN, 0.5, LEFT)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"{mark('h')}Så den horisontale. Den har en egen video, men kort fortalt: når x blir svært stor, betyr "
            "konstantleddene nesten ingenting. Da er f av x omtrent tolv x delt på to x, altså seks. "
            f"{mark('ha')}Den horisontale asymptoten er y lik seks. {mark('graph')}Grafen bekrefter begge. "
            f"{mark('ans')}Svar med likninger: x lik minus en halv, og y lik seks."
        ):
            self.wait_until_bookmark("h")
            self.play(FadeOut(VGroup(*steps)), ReplacementTransform(va, answer[0]))
            self.play(FadeIn(ha_step[0]), Write(ha_step[1]))
            self.wait_until_bookmark("ha")
            self.play(Write(answer[1]), Create(h_line), FadeIn(h_name))
            self.wait_until_bookmark("graph")
            self.play(Create(graph[0]), Create(graph[1]), run_time=2)
            self.wait_until_bookmark("ans")
            self.play(Create(answer_box))
        self.wait(1)
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        card = self.rule_card(46, width=7.5).shift(UP * 1.35)
        recap = VGroup(
            Text("1. Vertikal asymptote der nevneren er 0", font_size=28),
            Text("2. Sjekk at telleren ikke er 0 der (ellers kan det være et hull)", font_size=28),
            Text("3. Der telleren er 0, ligger nullpunktene", font_size=28),
            Text("4. Skriv svaret som en likning: x = a", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.5)
        fit(recap, config.frame_width - 1.2)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: en vertikal asymptote finner du der nevneren er null. "
            f"{mark('c2')}Sjekk alltid at telleren ikke er null i det samme punktet. Er den det, kan det være et "
            f"hull i stedet. {mark('c3')}Der telleren er null, ligger nullpunktene. {mark('c4')}Og skriv svaret som "
            f"en likning: x lik a. {mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på "
            "Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            self.play(FadeIn(recap[0], shift=RIGHT * 0.2))
            for key, r in zip(("c2", "c3", "c4"), recap[1:]):
                self.wait_until_bookmark(key)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
