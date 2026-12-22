"""Faktorsetningen · Matematikk 1T · Polynomdivisjon · Polynomdivisjon og faktorsetningen.

Content: server/knowledge_base/1t/polynomdivisjon/polynomdivisjon.md, rule «Faktorsetningen», with the
restsetningen as the reason, the constant example and the sign mistake from the same rule.
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 4a, Utdanningsdirektoratet, PDF page 14 (bokmål).
(The KB's tredjegradslikninger topic cites this task with other numbers; the video uses the original.)
The solutions are our own. Every number was checked with sympy: P(x) = x³ − 7x + 6 = (x + 3)(x − 1)(x − 2),
P(2) = 8 − 14 + 6 = 0, P(1) = 1 − 7 + 6 = 0, P(−3) = −27 + 21 + 6 = 0; mistakes: P(−2) = −8 + 14 + 6 = 12,
P(3) = 27 − 21 + 6 = 12; constant: x³ + kx − 4 gives P(1) = 1 + k − 4 = 0, k = 3, and
x³ + 3x − 4 = (x − 1)(x² + x + 4); exam: P(1) = 1 − 7 − 10 + 16 = 0, every row of
(x³ − 7x² − 10x + 16) : (x − 1) = x² − 6x − 16 with rest 0, (−6)² − 4·1·(−16) = 36 + 64 = 100,
x = (6 ± 10)/2 = 8 or −2, P(8) = 512 − 448 − 80 + 16 = 0, P(−2) = −8 − 28 + 20 + 16 = 0,
x³ − 7x² − 10x + 16 = (x + 2)(x − 1)(x − 8); all three plotted curves stay inside their axes.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/polynomdivisjon/faktorsetningen.py Faktorsetningen
Both passes:           ./render.sh scenes/1t/polynomdivisjon/faktorsetningen.py Faktorsetningen [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = (r"P(a) = 0", r"\;\Leftrightarrow\;", r"x - a \text{ er en faktor i } P(x)")
TOPIC_URL = "enkellaering.no/pensum/1t/polynomdivisjon/polynomdivisjon"
AGENDA = [
    "Hva sier faktorsetningen?",
    "Et eksempel",
    "Bestem en ukjent konstant",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Column widths (em) of the long division: the x³, x², x and constant columns.
DIV_COLS = (2.6, 3.7, 3.7, 2.4)


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def p(x: float) -> float:
    return x**3 - 7 * x + 6


def cubic_axes(x_length=6.0, y_length=5.0, font_size=24) -> Axes:
    axes = Axes(
        x_range=[-4, 4, 1], y_range=[-6, 14, 2], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS},
        x_axis_config={"include_numbers": True, "font_size": font_size, "numbers_to_exclude": [0, -3]},
    )
    # The curve runs through the spot under −3, so that number sits up-left of the crossing, where it is empty.
    minus3 = DecimalNumber(-3, num_decimal_places=0, font_size=font_size).next_to(axes.c2p(-3, 0), UL, 0.12)
    return axes.add(minus3)


def cubic(axes: Axes) -> Mobject:
    """P(x) = x³ − 7x + 6, cut where it leaves the axes (y = −6 and y = 14)."""
    return axes.plot(p, x_range=[-3.26, 3.09], color=FG, stroke_width=5)


def division_row(cells: list[str], *tail: str, font_size=40) -> MathTex:
    """One row of a long division: fixed-width, right-aligned columns after an anchor glyph (\\vert)."""
    boxes = ""
    for c, w in zip(cells + [""] * (len(DIV_COLS) - len(cells)), DIV_COLS):
        inner = f"${c}$" if c else ""
        boxes += rf"\makebox[{w}em][r]{{{inner}}}"
    return MathTex(r"\vert" + boxes + (tail[0] if tail else ""), *tail[1:], font_size=font_size)


def long_division(rows: list[list[str]], tail: tuple[str, ...], font_size=40, row_height=0.62) -> VGroup:
    """Rows lined up on their anchors, so the columns match from row to row; the anchors are removed."""
    out = VGroup()
    for i, cells in enumerate(rows):
        row = division_row(cells, *(tail if i == 0 else ()), font_size=font_size)
        anchor = row[0][0]
        row.shift(DOWN * i * row_height - anchor.get_center())
        row[0].remove(anchor)
        out.add(row)
    return out


def underline(row: Mobject) -> Line:
    y = row.get_bottom()[1] - 0.08
    return Line([row.get_left()[0] - 0.05, y, 0], [row.get_right()[0] + 0.05, y, 0], color=FG, stroke_width=2.5)


class Faktorsetningen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_says()
        self.example()
        self.constant()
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

    # --- intro: three crossings, three factors, then the agenda -------------------------------

    def intro(self):
        axes = cubic_axes().shift(LEFT * 3.4 + DOWN * 0.3)
        graph = cubic(axes)
        label = MathTex("P(x)", "=", "x^3 - 7x + 6", font_size=40).next_to(axes, UP, 0.15)

        title = fit(Text("Faktorsetningen", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Polynomdivisjon", font_size=26, color=MUTED)
        rule = fit(MathTex(*RULE, font_size=40), 5.6)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label, right, brand)

        dots = VGroup(*(Dot(axes.c2p(x, 0), radius=0.12, color=ACCENT) for x in (-3, 1, 2)))
        product = MathTex("P(x)", "=", "(x + 3)", "(x - 1)", "(x - 2)", font_size=40).move_to(label)
        with self.voiceover(
            f"Denne grafen krysser x-aksen tre steder: {mark('d0')}i minus tre, {mark('d1')}i én "
            f"{mark('d2')}og i to. {mark('prod')}Skriver du polynomet som et produkt, får du x pluss tre, "
            f"ganger x minus én, ganger x minus to. {mark('l0')}Ser du sammenhengen? Nullpunktet minus tre "
            f"gir faktoren x pluss tre, {mark('l1')}én gir x minus én, {mark('l2')}og to gir x minus to. "
            f"{mark('rule')}Det er faktorsetningen. Med den kan du faktorisere polynomer og løse "
            "tredjegradslikninger uten hjelpemidler."
        ):
            for i, d in enumerate(dots):
                self.wait_until_bookmark(f"d{i}")
                self.play(GrowFromCenter(d), Flash(d, color=ACCENT, line_length=0.25), run_time=0.6)
            self.wait_until_bookmark("prod")
            self.play(TransformMatchingTex(label, product))
            for i, d in enumerate(dots):
                self.wait_until_bookmark(f"l{i}")
                factor = product[2 + i]
                self.play(factor.animate.set_color(ACCENT), Indicate(d, color=ACCENT, scale_factor=1.6), run_time=0.8)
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
            f"I denne videoen ser vi først {mark('r1')}hva faktorsetningen sier. {mark('r2')}Så tar vi et "
            f"eksempel, {mark('r3')}og bruker setningen til å bestemme en ukjent konstant. {mark('r4')}Vi ser "
            f"på de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer "
            "til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, product, dots, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier den ------------------------------------------------------------------------

    def what_it_says(self):
        self.section(1)
        rule = fit(MathTex(*RULE, font_size=60), 12.4).shift(UP * 0.6)
        left = VGroup(
            MathTex(r"a \text{ er et nullpunkt}", font_size=38, color=MUTED),
            MathTex(r"\text{grafen krysser } x\text{-aksen i } a", font_size=32, color=MUTED),
        ).arrange(DOWN, buff=0.2).next_to(rule[0], DOWN, 0.8)
        right = VGroup(
            MathTex(r"P(x) = (x - a) \cdot Q(x)", font_size=42),
            MathTex(r"Q \text{ er et annet polynom}", font_size=32, color=MUTED),
        ).arrange(DOWN, buff=0.2).next_to(rule[2], DOWN, 0.8)
        with self.voiceover(
            "Faktorsetningen sier dette: P av a er lik null, nøyaktig når x minus a er en faktor i P av x. "
            f"{mark('left')}Venstre side betyr at a er et nullpunkt. Setter du inn a, blir svaret null, og "
            f"grafen krysser x-aksen der. {mark('right')}Høyre side betyr at polynomet kan skrives som x minus a "
            f"ganger et annet polynom, som vi kaller Q av x. {mark('both')}Pilen går begge veier: vet du det "
            "ene, vet du også det andre."
        ):
            self.play(Write(rule), run_time=2.5)
            self.wait_until_bookmark("left")
            self.play(rule[0].animate.set_color(ACCENT), FadeIn(left, shift=UP * 0.15))
            self.wait_until_bookmark("right")
            self.play(rule[0].animate.set_color(FG), rule[2].animate.set_color(ACCENT), FadeIn(right, shift=UP * 0.15))
            self.wait_until_bookmark("both")
            self.play(rule[2].animate.set_color(FG), Indicate(rule[1], color=ACCENT, scale_factor=1.6), run_time=1.2)
        self.clear()

        self.heading(1)
        lab1 = MathTex(r"\text{Er } x - a \text{ en faktor? Sett inn } x = a\text{:}", font_size=40, color=MUTED)
        eq1 = MathTex(r"P(a) = ", r"(a - a)", r"\cdot Q(a) = 0 \cdot Q(a) = 0", font_size=50)
        lab2 = MathTex(r"\text{Er } P(a) = 0\text{? Del } P(x) \text{ på } x - a\text{:}", font_size=40, color=MUTED)
        eq2 = MathTex(r"P(x) = (x - a) \cdot Q(x) + R", font_size=50)
        eq3 = MathTex(r"R = P(a) = 0", r"\quad\Rightarrow\quad", r"P(x) = (x - a) \cdot Q(x)", font_size=50)
        eq3[2].set_color(ACCENT)
        block = VGroup(lab1, eq1, lab2, eq2, eq3).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        for eq in (eq1, eq2, eq3):
            eq.shift(RIGHT * 0.5)
        lab2.shift(DOWN * 0.35)
        eq2.shift(DOWN * 0.35)
        eq3.shift(DOWN * 0.35)
        block.move_to(DOWN * 0.3)
        with self.voiceover(
            f"Hvorfor stemmer det? {mark('one')}Den ene veien er lett. Er x minus a en faktor, og du setter inn "
            f"x lik a, {mark('zero')}blir x minus a lik null. Null ganger hva som helst er null, så P av a er null."
        ):
            self.wait_until_bookmark("one")
            self.play(FadeIn(lab1))
            self.play(Write(eq1), run_time=2)
            self.wait_until_bookmark("zero")
            self.play(Circumscribe(eq1[1], color=ACCENT, fade_out=True), run_time=1.2)
        with self.voiceover(
            f"{mark('two')}Den andre veien kommer fra polynomdivisjon. Deler du P av x på x minus a, får du en "
            f"kvotient Q og en rest R. {mark('rest')}Restsetningen sier at resten er lik P av a. Er P av a null, "
            f"går divisjonen opp, {mark('fact')}og x minus a er en faktor."
        ):
            self.wait_until_bookmark("two")
            self.play(FadeIn(lab2))
            self.play(Write(eq2), run_time=1.6)
            self.wait_until_bookmark("rest")
            self.play(Write(eq3[0]))
            self.wait_until_bookmark("fact")
            self.play(FadeIn(eq3[1]), Write(eq3[2]))
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        axes = cubic_axes(5.6, 5.0, 22).move_to(LEFT * 3.7 + DOWN * 0.4)
        graph = cubic(axes)
        dots = {a: Dot(axes.c2p(a, 0), radius=0.11, color=ACCENT) for a in (-3, 1, 2)}

        top = MathTex(r"P(x) = x^3 - 7x + 6", font_size=44)
        calcs = VGroup(
            MathTex(r"P(2) = 8 - 14 + 6 = 0", font_size=38),
            MathTex(r"P(1) = 1 - 7 + 6 = 0", font_size=38),
            MathTex(r"P(-3) = -27 + 21 + 6 = 0", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        facts = VGroup()
        for calc, tex in zip(calcs, (r"x - 2", r"x - 1", r"x + 3")):
            fact = MathTex(r"\Rightarrow\;", tex, font_size=38)
            fact[1].set_color(ACCENT)
            facts.add(fact.next_to(calc, RIGHT, 0.35))
        x_facts = max(f.get_left()[0] for f in facts)
        for f in facts:
            f.shift(RIGHT * (x_facts - f.get_left()[0]))
        product = MathTex(r"x^3 - 7x + 6 = (x - 1)(x - 2)(x + 3)", font_size=38)
        product_box = SurroundingRectangle(product, color=ACCENT, buff=0.2, corner_radius=0.08)
        column = VGroup(top, VGroup(calcs, facts), VGroup(product, product_box)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.6
        )
        fit(column, 6.4).move_to(RIGHT * 3.4 + DOWN * 0.2)

        with self.voiceover(
            "La oss se på polynomet P av x er lik x i tredje minus sju x pluss seks, "
            f"{mark('graph')}som har grafen du så i starten. Vi prøver x lik to. {mark('p2')}To i tredje er åtte, "
            f"og sju ganger to er fjorten. Åtte minus fjorten pluss seks er null. {mark('f2')}Altså er x minus to "
            f"en faktor, {mark('d2')}og grafen krysser x-aksen i to."
        ):
            self.play(Write(top))
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(graph), run_time=1.5)
            self.wait_until_bookmark("p2")
            self.play(Write(calcs[0]), run_time=1.5)
            self.wait_until_bookmark("f2")
            self.play(FadeIn(facts[0], shift=RIGHT * 0.15))
            self.wait_until_bookmark("d2")
            self.play(GrowFromCenter(dots[2]), Flash(dots[2], color=ACCENT, line_length=0.2), run_time=0.7)

        with self.voiceover(
            f"Prøv x lik én: {mark('p1')}én minus sju pluss seks er også null. {mark('f1')}Så x minus én er en faktor."
        ):
            self.wait_until_bookmark("p1")
            self.play(Write(calcs[1]), run_time=1.2)
            self.wait_until_bookmark("f1")
            self.play(FadeIn(facts[1], shift=RIGHT * 0.15), GrowFromCenter(dots[1]))

        with self.voiceover(
            "Et tredjegradspolynom kan ha tre nullpunkter. Prøv minus tre. "
            f"{mark('p3')}Minus tre i tredje er minus tjuesju, og minus sju ganger minus tre er pluss tjueen. "
            f"Summen blir null. {mark('f3')}Nullpunktet minus tre gir faktoren x minus minus tre, altså x pluss tre."
        ):
            self.wait_until_bookmark("p3")
            self.play(Write(calcs[2]), run_time=1.5)
            self.wait_until_bookmark("f3")
            self.play(FadeIn(facts[2], shift=RIGHT * 0.15), GrowFromCenter(dots[-3]))
            self.play(Circumscribe(facts[2][1], color=ACCENT, fade_out=True), run_time=1)

        with self.voiceover(
            f"Tre nullpunkter gir tre faktorer. {mark('prod')}Tallet foran x i tredje er én, så polynomet er "
            "x minus én, ganger x minus to, ganger x pluss tre. Ganger du ut, får du x i tredje minus sju x "
            "pluss seks tilbake."
        ):
            self.wait_until_bookmark("prod")
            self.play(Write(product), run_time=2)
            self.play(Create(product_box))
        self.clear()

    # --- 3 · ukjent konstant --------------------------------------------------------------------

    def constant(self):
        self.section(3)
        task = VGroup(
            MathTex(r"\text{Bestem } k \text{ slik at } x - 1", font_size=40),
            MathTex(r"\text{er en faktor i } P(x) = x^3 + kx - 4", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        steps = VGroup(
            MathTex(r"P(1) = 0", font_size=44),
            MathTex(r"1 + k - 4 = 0", font_size=44),
            MathTex(r"k = 3", font_size=50),
        ).arrange(DOWN, buff=0.4)
        k_box = SurroundingRectangle(steps[2], color=ACCENT, buff=0.18, corner_radius=0.08)
        left = VGroup(VGroup(frame, task), VGroup(steps, k_box)).arrange(DOWN, buff=0.6)
        fit(left, 6.2).move_to(LEFT * 3.5 + DOWN * 0.3)

        axes = Axes(
            x_range=[-2, 3, 1], y_range=[-12, 12, 4], x_length=5.6, y_length=5.2,
            axis_config={"color": AXIS}, x_axis_config={"include_numbers": True, "font_size": 22},
        ).move_to(RIGHT * 3.6 + DOWN * 0.5)
        k = ValueTracker(0)
        graph = always_redraw(
            lambda: axes.plot(lambda x: x**3 + k.get_value() * x - 4, x_range=[-1.4, 2.0], color=FG, stroke_width=5)
        )
        guide = DashedLine(axes.c2p(1, -12), axes.c2p(1, 12), color=AXIS, stroke_width=2)
        dot = always_redraw(lambda: Dot(axes.c2p(1, k.get_value() - 3), radius=0.12, color=ACCENT))
        k_value = DecimalNumber(0, num_decimal_places=1, font_size=40)
        k_label = VGroup(MathTex("k =", font_size=40), k_value).arrange(RIGHT, buff=0.2).next_to(axes, UP, 0.2)
        k_value.add_updater(lambda d: d.set_value(k.get_value()))

        with self.voiceover(
            f"Faktorsetningen virker også baklengs. {mark('task')}Bestem k slik at x minus én er en faktor i "
            f"x i tredje pluss k x minus fire. {mark('need')}Skal x minus én være en faktor, må P av én være null. "
            f"{mark('calc')}Vi setter inn én: én i tredje er én, og k ganger én er k. Det gir én pluss k minus fire "
            f"er lik null. {mark('k')}Altså er k lik tre."
        ):
            self.play(FadeIn(frame), Write(task), run_time=2)
            self.wait_until_bookmark("task")
            self.play(Create(axes), FadeIn(k_label), Create(guide), run_time=1.2)
            self.add(graph, dot)
            self.wait_until_bookmark("need")
            self.play(Write(steps[0]))
            self.wait_until_bookmark("calc")
            self.play(Write(steps[1]), run_time=1.5)
            self.wait_until_bookmark("k")
            self.play(Write(steps[2]), Create(k_box))

        with self.voiceover(
            f"{mark('graph')}Se på grafen. Med k lik null ligger punktet over x lik én på minus tre, under "
            f"x-aksen. {mark('slide')}Når k øker, løftes punktet, og akkurat ved k lik tre går grafen gjennom "
            f"x-aksen i x lik én. {mark('fact')}Da er x i tredje pluss tre x minus fire lik x minus én, ganger "
            "x i andre pluss x pluss fire."
        ):
            self.wait_until_bookmark("graph")
            self.play(Indicate(dot, color=ACCENT, scale_factor=1.8), run_time=1)
            self.wait_until_bookmark("slide")
            self.play(k.animate.set_value(3), run_time=3, rate_func=smooth)
            self.play(Flash(dot, color=ACCENT, line_length=0.25))
            self.wait_until_bookmark("fact")
            fact = MathTex(r"x^3 + 3x - 4 = (x - 1)(x^2 + x + 4)", font_size=36, color=FG)
            fit(fact, 6.2).next_to(left, DOWN, 0.4)
            if fact.get_bottom()[1] < -3.7:
                fact.to_edge(DOWN, buff=0.35)
            self.play(Write(fact), run_time=2)
        graph.clear_updaters()
        dot.clear_updaters()
        k_value.clear_updaters()
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong = MathTex(r"P(2) = 0", r"\;\Rightarrow\;", r"x + 2 \text{ er en faktor}", font_size=52, color=RED)
        check = MathTex(r"P(-2) = -8 + 14 + 6 = 12", r"\neq 0", font_size=44, color=MUTED)
        check[1].set_color(RED)
        right = MathTex(r"P(2) = 0", r"\;\Rightarrow\;", r"x - 2 \text{ er en faktor}", font_size=52, color=GREEN)
        tip = Text("Faktoren er null i nullpunktet: x − 2 = 0 når x = 2", font_size=28, color=MUTED)
        VGroup(wrong, check, right, tip).arrange(DOWN, buff=0.6).shift(DOWN * 0.2)
        with self.voiceover(
            f"Den vanligste feilen er fortegnet. {mark('wrong')}Mange ser at P av to er null, og skriver at "
            f"x pluss to er en faktor. {mark('check')}Men sett inn minus to: minus åtte pluss fjorten pluss seks "
            f"er tolv, ikke null. Så x pluss to er ikke en faktor. {mark('right')}Faktoren skal være null i "
            f"nullpunktet. {mark('tip')}x minus to er null når x er to, så det er x minus to som er faktoren."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=1.5)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        question = MathTex(r"\text{Er } x + 3 \text{ en faktor i } x^3 - 7x + 6\text{?}", font_size=48)
        wrong2 = MathTex(r"P(3) = 27 - 21 + 6 = 12 \neq 0", r"\;\Rightarrow\;", r"\text{nei}", font_size=46, color=RED)
        right2 = MathTex(r"x + 3 = 0 \text{ gir } x = -3", r"\qquad P(-3) = 0", r"\;\Rightarrow\;", r"\text{ja}",
                         font_size=46, color=GREEN)
        tip2 = Text("Sett faktoren lik null, så vet du hvilket tall du skal sette inn", font_size=28, color=MUTED)
        rows = VGroup(question, wrong2, right2, tip2).arrange(DOWN, buff=0.7).shift(DOWN * 0.2)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            "Den samme feilen finnes også andre veien. "
            f"{mark('q')}Skal du sjekke om x pluss tre er en faktor, {mark('wrong')}setter mange inn x lik tre. "
            f"P av tre blir tolv, og de svarer nei. {mark('right')}Men x pluss tre er null når x er minus tre. "
            "Det er minus tre du skal sette inn, og P av minus tre er null, som vi så. Så x pluss tre er en "
            f"faktor. {mark('tip')}Sett faktoren lik null, så vet du hvilket tall du skal sette inn."
        ):
            self.wait_until_bookmark("q")
            self.play(Write(question))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2), run_time=1.5)
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2), run_time=1.5)
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip2))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 1 · Oppgave 4a", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Løs likningen", font_size=32),
            MathTex(r"x^3 - 7x^2 - 10x + 16 = 0", font_size=52),
        ).arrange(DOWN, buff=0.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.45, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én, uten hjelpemidler, i 1T våren 2025. "
            f"{mark('task')}Løs likningen x i tredje minus sju x i andre minus ti x pluss seksten er lik null. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        # Step 1: one zero gives one factor.
        self.heading(5)
        pdef = MathTex(r"P(x) = x^3 - 7x^2 - 10x + 16", font_size=46)
        tip = MathTex(r"\text{Prøv tall som går opp i } 16\text{:}\quad \pm 1,\ \pm 2,\ \pm 4,\ \pm 8,\ \pm 16",
                      font_size=38, color=MUTED)
        p1 = MathTex(r"P(1) = 1 - 7 - 10 + 16 = 0", font_size=46)
        f1 = MathTex(r"\Rightarrow\quad", r"x - 1", r"\text{ er en faktor}", font_size=46)
        f1[1].set_color(ACCENT)
        VGroup(pdef, tip, p1, f1).arrange(DOWN, buff=0.55).shift(DOWN * 0.2)
        with self.voiceover(
            "Kall venstresiden P av x. Først trenger vi ett nullpunkt. "
            f"{mark('tip')}En heltallsløsning må gå opp i konstantleddet seksten. Så vi prøver pluss minus én, "
            f"to, fire, åtte og seksten, og starter med én. {mark('p1')}P av én er bare summen av tallene: "
            f"én minus sju minus ti pluss seksten. Det er null! {mark('f1')}Faktorsetningen sier da at x minus én "
            "er en faktor."
        ):
            self.play(Write(pdef))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
            self.wait_until_bookmark("p1")
            self.play(Write(p1), run_time=1.5)
            self.wait_until_bookmark("f1")
            self.play(FadeIn(f1, shift=UP * 0.15))
            self.play(Circumscribe(f1[1], color=ACCENT, fade_out=True), run_time=1)
        self.clear()

        # Step 2: the long division by x − 1.
        self.heading(5)
        rows = [
            ["(x^3", "-7x^2", "-10x", r"+16\rlap{$)$}"],
            ["-(x^3", r"-x^2\rlap{$)$}"],
            ["", "-6x^2", "-10x"],
            ["", "-(-6x^2", r"+6x\rlap{$)$}"],
            ["", "", "-16x", "+16"],
            ["", "", "-(-16x", r"+16\rlap{$)$}"],
            ["", "", "", "0"],
        ]
        div = long_division(rows, (r"\hphantom{)}\ :\ (x - 1) = ", "x^2", "-6x", "-16"), font_size=46, row_height=0.7)
        fit(div, 12.5).move_to(DOWN * 0.4)
        quotient = div[0][1:]
        for q in quotient:
            q.set_color(ACCENT)
        lines = [underline(div[i]) for i in (1, 3, 5)]
        rest_box = SurroundingRectangle(div[6], color=ACCENT, buff=0.16, corner_radius=0.06)
        with self.voiceover(
            f"Nå deler vi P av x på x minus én. {mark('q1')}x i tredje delt på x er x i andre. "
            f"{mark('m1')}x i andre ganger x minus én er x i tredje minus x i andre, og det trekker vi fra. "
            f"{mark('r1')}Det gir minus seks x i andre, og vi tar ned minus ti x."
        ):
            self.play(Write(div[0][0]), run_time=1.5)
            self.wait_until_bookmark("q1")
            self.play(FadeIn(quotient[0], shift=LEFT * 0.1))
            self.wait_until_bookmark("m1")
            self.play(Write(div[1]), Create(lines[0]))
            self.wait_until_bookmark("r1")
            self.play(Write(div[2]))
        with self.voiceover(
            f"{mark('q2')}Minus seks x i andre delt på x er minus seks x. {mark('m2')}Ganger vi tilbake, får vi "
            f"minus seks x i andre pluss seks x. {mark('r2')}Når vi trekker fra, står vi igjen med minus seksten x, "
            "og vi tar ned seksten."
        ):
            self.wait_until_bookmark("q2")
            self.play(FadeIn(quotient[1], shift=LEFT * 0.1))
            self.wait_until_bookmark("m2")
            self.play(Write(div[3]), Create(lines[1]))
            self.wait_until_bookmark("r2")
            self.play(Write(div[4]))
        with self.voiceover(
            f"{mark('q3')}Minus seksten x delt på x er minus seksten. {mark('m3')}Ganger vi tilbake, får vi "
            f"minus seksten x pluss seksten. {mark('r3')}Resten er null, akkurat som faktorsetningen lovet."
        ):
            self.wait_until_bookmark("q3")
            self.play(FadeIn(quotient[2], shift=LEFT * 0.1))
            self.wait_until_bookmark("m3")
            self.play(Write(div[5]), Create(lines[2]))
            self.wait_until_bookmark("r3")
            self.play(Write(div[6]), Create(rest_box))
        self.clear()

        # Step 3: the quadratic factor, and the answer.
        self.heading(5)
        eq_a = MathTex(r"(x - 1)(x^2 - 6x - 16) = 0", font_size=50)
        eq_b = MathTex(r"x = \frac{-(-6) \pm \sqrt{(-6)^2 - 4 \cdot 1 \cdot (-16)}}{2 \cdot 1}",
                       r"= \frac{6 \pm \sqrt{100}}{2}", r"= \frac{6 \pm 10}{2}", font_size=46)
        eq_c = MathTex(r"x = 8 \quad \text{eller} \quad x = -2", font_size=50)
        answer = MathTex(r"x = -2,\quad x = 1 \quad \text{eller} \quad x = 8", font_size=58)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        stack = VGroup(eq_a, eq_b, eq_c, VGroup(answer, answer_box)).arrange(DOWN, buff=0.5).shift(DOWN * 0.3)
        fit(eq_b, 12.5)
        with self.voiceover(
            "Nå kan likningen skrives som x minus én, ganger x i andre minus seks x minus seksten, er lik null. "
            f"{mark('abc')}Andregradsfaktoren løser vi med a-b-c-formelen, med a lik én, b lik minus seks og c lik "
            "minus seksten. Under rottegnet får vi trettiseks pluss sekstifire, altså hundre, og kvadratroten av "
            f"hundre er ti. {mark('sol')}Seks pluss ti delt på to er åtte, og seks minus ti delt på to er minus to."
        ):
            self.play(Write(eq_a), run_time=1.5)
            self.wait_until_bookmark("abc")
            self.play(Write(eq_b[0]), run_time=2)
            self.play(Write(eq_b[1]))
            self.play(Write(eq_b[2]))
            self.wait_until_bookmark("sol")
            self.play(Write(eq_c))
        with self.voiceover(
            f"Ikke glem x lik én fra starten! {mark('ans')}Likningen har tre løsninger: minus to, én og åtte."
        ):
            self.play(Indicate(eq_a[0][0:5], color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.clear()

        # Step 4: check with the factor theorem and the graph.
        self.heading(5)
        axes = Axes(
            x_range=[-3, 9, 1], y_range=[-100, 40, 20], x_length=6.2, y_length=5.2,
            axis_config={"color": AXIS},
            x_axis_config={"include_numbers": True, "font_size": 20, "numbers_to_exclude": [0, -2, 8]},
        ).move_to(LEFT * 3.5 + DOWN * 0.5)
        # The curve runs through the spots under −2 and 8, so those numbers sit up-left, where it is empty.
        axes.add(*(DecimalNumber(a, num_decimal_places=0, font_size=20).next_to(axes.c2p(a, 0), UL, 0.1) for a in (-2, 8)))
        graph = axes.plot(lambda x: x**3 - 7 * x**2 - 10 * x + 16, x_range=[-2.8, 8.5], color=FG, stroke_width=4)
        dots = VGroup(*(Dot(axes.c2p(a, 0), radius=0.1, color=ACCENT) for a in (-2, 1, 8)))
        checks = VGroup(
            MathTex(r"P(8) = 512 - 448 - 80 + 16 = 0", font_size=36),
            MathTex(r"P(-2) = -8 - 28 + 20 + 16 = 0", font_size=36),
            MathTex(r"P(x) = (x + 2)(x - 1)(x - 8)", font_size=38, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        fit(checks, 6.2).move_to(RIGHT * 3.5 + DOWN * 0.2)
        with self.voiceover(
            f"Faktorsetningen kan også sjekke svaret. {mark('c8')}P av åtte blir null, {mark('c2')}og P av minus "
            f"to blir null. {mark('fac')}Så polynomet er x pluss to, ganger x minus én, ganger x minus åtte, "
            f"{mark('graph')}og grafen krysser x-aksen nettopp i minus to, én og åtte."
        ):
            self.play(Create(axes), Create(graph), run_time=2)
            self.wait_until_bookmark("c8")
            self.play(Write(checks[0]), run_time=1.2)
            self.wait_until_bookmark("c2")
            self.play(Write(checks[1]), run_time=1.2)
            self.wait_until_bookmark("fac")
            self.play(Write(checks[2]), run_time=1.5)
            self.wait_until_bookmark("graph")
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = fit(MathTex(*RULE, font_size=56), 11.5).shift(UP * 1.5)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Prøv små tall som går opp i konstantleddet", font_size=28),
            Text("2. Blir P(a) = 0, er x − a en faktor", font_size=28),
            Text("3. Del på x − a for å finne de andre faktorene", font_size=28),
            Text("4. Nullpunktet a gir x − a, ikke x + a", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: P av a er null nøyaktig når x minus a er en faktor. Prøv små tall som går opp i "
            "konstantleddet. Blir P av a null, har du en faktor, og polynomdivisjon gir deg resten. Og pass på "
            f"fortegnet: nullpunktet a gir faktoren x minus a. {mark('more')}Vil du øve mer, finner du oppgaver med "
            "hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
