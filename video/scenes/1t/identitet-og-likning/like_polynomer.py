"""Like polynomer · Matematikk 1T · Algebra · Identitet, likning, uttrykk og funksjon.

Content: server/knowledge_base/1t/algebra/identitet-og-likning.md, rule «Like polynomer», with its «Hvorfor»
(the difference has at most two zeros), the key point «multipliser ut og sammenlign koeffisientene» and
the mistake «å sette inn bare én verdi for x» from the same topic.
Exam task: Eksamen 1T vår 2023 (MAT1021, LK20), del 1, oppgave 3, Utdanningsdirektoratet, PDF page 13 (bokmål).
(The KB cites this task as eksamen-4 with other numbers; the video uses the original.)
The solutions are our own. Every number was checked with sympy: (x + 2)(x + 3) = x² + 5x + 6;
(x + 2)(x + p) = x² + px + 2x + 2p = x² + (p + 2)x + 2p, p + 2 = 5 gives p = 3, q = 2p = 6, and x = 1 gives
3 · 4 = 12 = 1 + 5 + 6; why: x² + 5x + 6 = x² + 3x + 4 gives 2x + 2 = 0, x = −1, y = 2 (one point only);
mistakes: x = 0 gives 2p = q only, p = 1, q = 2 gives (x + 2)(x + 1) = x² + 3x + 2 ≠ x² + 5x + 2;
writing px + 2x as 2px gives 2p = 5, p = 2,5, q = 5, and x = 1 gives 3 · 3,5 = 10,5 ≠ 1 + 5 + 5 = 11;
exam: (x + a)(x − b) = x² − bx + ax − ab = x² + (a − b)x − ab, (x − 1)(x² + (a − b)x − ab)
= x³ + (a − b)x² − abx − x² − (a − b)x + ab = x³ + (a − b − 1)x² + (b − a − ab)x + ab; a − b − 1 = −5 gives
a − b = −4 and a = b − 4, ab = 12 gives (b − 4)b = 12, b² − 4b − 12 = (b − 6)(b + 2) = 0, so (a, b) = (2, 6)
or (−6, −2); both give b − a − ab = −8 and (x − 1)(x + 2)(x − 6) = x³ − 5x² − 8x + 12. Graphs: x² + 5x + 6
leaves the axes (y = 8) at x = −5,372 and 0,372, x² + 3x + 4 at x = −4 and 1.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/identitet-og-likning/like_polynomer.py LikePolynomer
Both passes:           ./render.sh scenes/1t/identitet-og-likning/like_polynomer.py LikePolynomer [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Når er to polynomer like? | 1T matematikk"  # the default «Hva er like polynomer?» reads wrong
TOPIC_URL = "enkellaering.no/pensum/1t/algebra/identitet-og-likning"
AGENDA = [
    "Hva sier regelen?",
    "Et eksempel",
    "Hvorfor stemmer den?",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# The general rule, split so each coefficient can be lit up: a₂ = 0, a₁ = 3, a₀ = 6, b₂ = 8, b₁ = 11, b₀ = 14.
RULE_TOP = ("a_2", "x^2", "+", "a_1", "x", "+", "a_0", "=", "b_2", "x^2", "+", "b_1", "x", "+", "b_0",
            r"\text{ for alle } x")
RULE_BOTTOM = (r"\Leftrightarrow\quad", "a_2 = b_2", r",\quad", "a_1 = b_1", r",\quad", "a_0 = b_0")


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def f(x: float) -> float:
    return x * x + 5 * x + 6


def g(x: float) -> float:
    return x * x + 3 * x + 4


def rule_tex(font_size=44) -> VGroup:
    return VGroup(MathTex(*RULE_TOP, font_size=font_size), MathTex(*RULE_BOTTOM, font_size=font_size)).arrange(
        DOWN, buff=0.35
    )


def graph_axes(x_length=6.0, y_length=5.0, font_size=24) -> Axes:
    axes = Axes(
        x_range=[-6, 2, 1], y_range=[-2, 8, 2], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS},
        x_axis_config={"include_numbers": True, "font_size": font_size, "numbers_to_exclude": [0, -3, -2]},
    )
    # The parabola crosses the x-axis at −3 and −2, so those numbers sit below the axis, outside the dip.
    axes.add(
        DecimalNumber(-3, num_decimal_places=0, font_size=font_size).next_to(axes.c2p(-3, 0), DL, 0.1),
        DecimalNumber(-2, num_decimal_places=0, font_size=font_size).next_to(axes.c2p(-2, 0), DR, 0.1),
    )
    return axes


def f_graph(axes: Axes, **kwargs) -> Mobject:
    """y = x² + 5x + 6, cut where it leaves the top of the axes (y = 8)."""
    return axes.plot(f, x_range=[-5.37, 0.37], **({"color": FG, "stroke_width": 5} | kwargs))


def table(top: MathTex, bottom: MathTex, buff=0.16, gap=0.75) -> VGroup:
    """Two rows of terms in shared columns, so each coefficient stands over the one it is compared with."""
    x = 0.0
    for t, b in zip(top, bottom):
        w = max(t.width, b.width)
        t.set_x(x + w / 2)
        b.set_x(x + w / 2)
        x += w + buff
    bottom.shift(DOWN * gap)
    return VGroup(top, bottom)


class LikePolynomer(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_says()
        self.example()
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

    # --- intro: two expressions, one graph, then the agenda -----------------------------------

    def intro(self):
        axes = graph_axes().shift(LEFT * 3.4 + DOWN * 0.7)
        graph = f_graph(axes)
        label1 = MathTex("y = (x + 2)(x + 3)", font_size=38)
        label2 = MathTex("y = x^2 + 5x + 6", font_size=38, color=ACCENT)
        VGroup(label1, label2).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(axes, UP, 0.2)

        title = fit(Text("Like polynomer", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Algebra", font_size=26, color=MUTED)
        rule = fit(MathTex(r"\text{like for alle } x \;\Leftrightarrow\; \text{like koeffisienter}", font_size=40), 5.6)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label1, right, brand)

        twin = DashedVMobject(f_graph(axes, color=ACCENT, stroke_width=6), num_dashes=40)
        with self.voiceover(
            f"Her er grafen til x pluss to, ganger x pluss tre. {mark('g2')}Ganger du ut parentesene, får du "
            f"x i andre pluss fem x pluss seks. {mark('over')}Tegner du den grafen også, havner den nøyaktig oppå "
            "den første. De to uttrykkene er like for alle x, og da kaller vi likheten en identitet. "
            f"{mark('rule')}Regelen om like polynomer sier når det skjer: nøyaktig når koeffisientene er like, "
            "ledd for ledd. Med den kan du bestemme ukjente konstanter, og det er en vanlig eksamensoppgave."
        ):
            self.wait_until_bookmark("g2")
            self.play(Write(label2))
            self.wait_until_bookmark("over")
            self.play(Create(twin), run_time=2)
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
            f"I denne videoen ser vi først {mark('r1')}hva regelen sier. {mark('r2')}Så tar vi et eksempel, "
            f"{mark('r3')}og ser hvorfor regelen stemmer. {mark('r4')}Vi går gjennom de vanligste feilene, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, twin, label1, label2, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier regelen ---------------------------------------------------------------------

    def what_it_says(self):
        self.section(1)
        rule = fit(rule_tex(52), 12.4).shift(UP * 0.5)
        top, bottom = rule
        pairs = [(top[0], top[8], bottom[1]), (top[3], top[11], bottom[3]), (top[6], top[14], bottom[5])]
        words = VGroup(
            MathTex(r"\text{foran } x^2", font_size=34, color=MUTED),
            MathTex(r"\text{foran } x", font_size=34, color=MUTED),
            MathTex(r"\text{konstantledd}", font_size=34, color=MUTED),
        )
        for w, (_, _, eq) in zip(words, pairs):
            w.next_to(eq, DOWN, 0.3)
        note = Text("Gjelder for polynomer av alle grader", font_size=30, color=MUTED).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            "Regelen sier dette: To polynomer er like for alle x nøyaktig når koeffisientene er like, ledd for "
            f"ledd. {mark('c2')}Tallet foran x i andre må være likt på begge sider, {mark('c1')}tallet foran x må "
            f"være likt, {mark('c0')}og konstantleddene må være like. {mark('deg')}Det gjelder for polynomer av "
            "alle grader. Står det x i tredje, må også tallene foran x i tredje være like."
        ):
            self.play(Write(top), run_time=2.5)
            self.play(Write(bottom), run_time=1.5)
            lit = []
            for i, key in enumerate(("c2", "c1", "c0")):
                self.wait_until_bookmark(key)
                self.play(*(m.animate.set_color(FG) for m in lit), *(m.animate.set_color(ACCENT) for m in pairs[i]),
                          FadeIn(words[i], shift=UP * 0.1), run_time=0.7)
                lit = pairs[i]
            self.wait_until_bookmark("deg")
            self.play(*(m.animate.set_color(FG) for m in lit), FadeIn(note, shift=UP * 0.1))
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        task = fit(MathTex(r"\text{Bestem } p \text{ og } q \text{ slik at }", r"(x + 2)(x + p) = x^2 + 5x + q",
                           r"\text{ blir en identitet.}", font_size=40), 11.6)
        frame = SurroundingRectangle(task, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        boxed = VGroup(frame, task).to_edge(UP, buff=1.2)

        expand = MathTex(r"(x + 2)(x + p)", r"= x^2 + px + 2x + 2p", r"= x^2 + (p + 2)x + 2p", font_size=46)
        fit(expand, 12.4).next_to(boxed, DOWN, 0.8)
        terms = expand[1]  # x², px, 2x, 2p: x·x, x·p, 2·x and 2·p
        with self.voiceover(
            f"Nå bruker vi regelen. {mark('task')}Bestem p og q slik at x pluss to, ganger x pluss p, er lik "
            f"x i andre pluss fem x pluss q, for alle x. {mark('exp')}Først ganger vi ut venstre side: x ganger x "
            f"er x i andre, x ganger p er p x, to ganger x er to x, og to ganger p er to p. {mark('col')}De to "
            "leddene med x samler vi: p x pluss to x er p pluss to, ganger x."
        ):
            self.play(FadeIn(frame), Write(task), run_time=2)
            self.wait_until_bookmark("exp")
            self.play(Write(expand[0]))
            self.play(Write(terms), run_time=2)
            self.wait_until_bookmark("col")
            self.play(Write(expand[2]), run_time=1.5)
        self.play(FadeOut(expand[0]), FadeOut(terms), FadeOut(expand[2]), run_time=0.5)

        left = MathTex("x^2", "+", "(p + 2)", "x", "+", "2p", font_size=50)
        right = MathTex("x^2", "+", "5", "x", "+", "q", font_size=50)
        grid = table(left, right)
        tags = VGroup(
            Text("venstre side", font_size=24, color=MUTED).next_to(left, LEFT, 0.5),
            Text("høyre side", font_size=24, color=MUTED).next_to(right, LEFT, 0.5),
        )
        for t in tags:
            t.align_to(tags[0], RIGHT)
        VGroup(tags, grid).next_to(boxed, DOWN, 0.6)
        cols = [SurroundingRectangle(VGroup(left[i], right[i]), color=ACCENT, buff=0.12, corner_radius=0.06)
                for i in (0, 2, 5)]
        eq_p = MathTex(r"p + 2 = 5", r"\;\Rightarrow\;", r"p = 3", font_size=46)
        eq_q = MathTex(r"q = 2p", r"= 2 \cdot 3 = 6", font_size=46)
        VGroup(eq_p, eq_q).arrange(RIGHT, buff=1.2).next_to(grid, DOWN, 0.6)
        with self.voiceover(
            f"{mark('cmp')}Nå setter vi sidene under hverandre og sammenligner ledd for ledd. {mark('c2')}Foran "
            f"x i andre står det én på begge sider, så det stemmer allerede. {mark('c1')}Foran x står p pluss to "
            f"på venstre side og fem på høyre. {mark('p')}Altså er p pluss to lik fem, og p er tre. "
            f"{mark('c0')}Konstantleddene gir at q er lik to p. {mark('q')}Med p lik tre blir q lik seks."
        ):
            self.wait_until_bookmark("cmp")
            self.play(FadeIn(tags), Write(left), Write(right), run_time=1.5)
            self.wait_until_bookmark("c2")
            self.play(Create(cols[0]))
            self.wait_until_bookmark("c1")
            self.play(ReplacementTransform(cols[0], cols[1]))
            self.wait_until_bookmark("p")
            self.play(Write(eq_p))
            self.wait_until_bookmark("c0")
            self.play(ReplacementTransform(cols[1], cols[2]))
            self.wait_until_bookmark("q")
            self.play(Write(eq_q))
        self.play(FadeOut(cols[2]), run_time=0.4)

        answer = MathTex(r"(x + 2)(x + 3) = x^2 + 5x + 6", font_size=46, color=ACCENT)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.18, corner_radius=0.08)
        check = MathTex(r"x = 1\text{:}\quad 3 \cdot 4 = 12", r"\quad\text{og}\quad", r"1 + 5 + 6 = 12",
                        font_size=36, color=MUTED)
        VGroup(VGroup(answer, answer_box), check).arrange(DOWN, buff=0.35).next_to(VGroup(eq_p, eq_q), DOWN, 0.55)
        with self.voiceover(
            f"{mark('ans')}Likheten er altså x pluss to, ganger x pluss tre, er lik x i andre pluss fem x pluss "
            f"seks, akkurat den fra starten. {mark('chk')}Vil du sjekke svaret, sett inn for eksempel x lik én: "
            "tre ganger fire er tolv, og én pluss fem pluss seks er også tolv."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box), run_time=1.5)
            self.wait_until_bookmark("chk")
            self.play(FadeIn(check, shift=UP * 0.1))
        self.clear()

    # --- 3 · hvorfor ----------------------------------------------------------------------------

    def why(self):
        self.section(3)
        axes = graph_axes(5.8, 4.9, 22).move_to(LEFT * 3.6 + DOWN * 0.5)
        graph_f = f_graph(axes)
        graph_g = axes.plot(g, x_range=[-4, 1], color=ACCENT, stroke_width=5)
        lab_f = MathTex("y = x^2 + 5x + 6", font_size=32)
        lab_g = MathTex("y = x^2 + 3x + 4", font_size=32, color=ACCENT)
        VGroup(lab_f, lab_g).arrange(RIGHT, buff=0.6).next_to(axes, UP, 0.25)
        meet = Dot(axes.c2p(-1, 2), radius=0.11, color=FG)
        # Up-left of the crossing is the only empty spot: both curves dip below it, the y-axis is to the right.
        meet_label = MathTex("(-1, 2)", font_size=28).next_to(meet, UL, 0.1)

        steps = VGroup(
            MathTex(r"x^2 + 5x + 6 = x^2 + 3x + 4", font_size=40),
            MathTex(r"2x + 2 = 0", font_size=40),
            MathTex(r"x = -1", font_size=40),
        ).arrange(DOWN, buff=0.4)
        only = Text("Like bare for x = −1: en likning", font_size=28, color=MUTED)
        column = VGroup(steps, only).arrange(DOWN, buff=0.6)
        fit(column, 6.2).move_to(RIGHT * 3.5 + DOWN * 0.2)
        with self.voiceover(
            f"Men hvorfor må alle koeffisientene være like? {mark('f')}Her er x i andre pluss fem x pluss seks "
            f"igjen, {mark('g')}og x i andre pluss tre x pluss fire. Tallene foran x og konstantleddene er ulike. "
            f"{mark('eq')}Setter du dem like, forsvinner x i andre, og du får to x pluss to lik null. "
            f"{mark('pt')}Det gir bare x lik minus én. Grafene møtes i ett punkt, og ellers er de ulike. "
            f"{mark('only')}Det er en likning, ikke en identitet."
        ):
            self.play(Create(axes), run_time=1)
            self.wait_until_bookmark("f")
            self.play(Create(graph_f), FadeIn(lab_f), run_time=1.5)
            self.wait_until_bookmark("g")
            self.play(Create(graph_g), FadeIn(lab_g), run_time=1.5)
            self.wait_until_bookmark("eq")
            self.play(Write(steps[0]), run_time=1.5)
            self.play(Write(steps[1]))
            self.wait_until_bookmark("pt")
            self.play(Write(steps[2]), GrowFromCenter(meet), FadeIn(meet_label))
            self.play(Flash(meet, color=ACCENT, line_length=0.25))
            self.wait_until_bookmark("only")
            self.play(FadeIn(only))

        general = VGroup(
            MathTex(r"(a_2 - b_2)x^2 + (a_1 - b_1)x + (a_0 - b_0) = 0", font_size=38),
            Text("Ikke null overalt: høyst to nullpunkter", font_size=28, color=MUTED),
            MathTex(r"\text{Null for alle } x\text{:}\quad a_2 = b_2,\ a_1 = b_1,\ a_0 = b_0", font_size=38,
                    color=ACCENT),
        ).arrange(DOWN, buff=0.5)
        fit(general, 6.4).move_to(column)
        with self.voiceover(
            f"Slik er det alltid. {mark('move')}Flytter du alt over på én side, får du et nytt polynom. "
            f"{mark('two')}Er det ikke null overalt, har et andregradspolynom høyst to nullpunkter, så grafene kan "
            f"møtes i høyst to punkter. {mark('all')}Skal sidene være like for alle x, må forskjellen være null "
            "overalt, og da må hver koeffisient være lik."
        ):
            self.play(FadeOut(column))
            self.wait_until_bookmark("move")
            self.play(Write(general[0]), run_time=2)
            self.wait_until_bookmark("two")
            self.play(FadeIn(general[1]))
            self.wait_until_bookmark("all")
            self.play(Write(general[2]), run_time=1.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"(x + 2)(x + p) = x^2 + 5x + q", font_size=44, color=MUTED)
        wrong = MathTex(r"\text{Sett inn } x = 0\text{:}\quad 2p = q", font_size=50, color=RED)
        one = Text("Én likning, men to ukjente", font_size=28, color=MUTED)
        fake = MathTex(r"p = 1,\ q = 2\text{:}\quad (x + 2)(x + 1) = x^2 + ", r"3x", r" + 2", font_size=44, color=MUTED)
        fake[1].set_color(RED)
        right = MathTex(r"\text{Sammenlign alle koeffisientene: én likning per ledd}", font_size=42, color=GREEN)
        rows = VGroup(task, wrong, one, fake, right).arrange(DOWN, buff=0.5).shift(DOWN * 0.3)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            f"Den vanligste feilen er å sette inn bare én verdi for x. {mark('wrong')}Setter du inn x lik null i "
            f"eksempelet, får du at to p er lik q. {mark('one')}Det er én likning med to ukjente, så den "
            f"bestemmer ikke p og q. {mark('fake')}p lik én og q lik to passer også, men da blir venstre side "
            f"x i andre pluss tre x pluss to. {mark('x')}Der står det tre x, ikke fem x, så det er ingen identitet. "
            f"{mark('right')}Sammenlign heller alle koeffisientene. Hvert ledd gir én likning."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.wait_until_bookmark("one")
            self.play(FadeIn(one))
            self.wait_until_bookmark("fake")
            self.play(Write(fake), run_time=2)
            self.wait_until_bookmark("x")
            self.play(Circumscribe(fake[1], color=RED, fade_out=True), Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        wrong2 = MathTex(r"(x + 2)(x + p) = x^2 + ", r"2px", r" + 2p", font_size=50, color=RED)
        p_wrong = MathTex(r"2p = 5 \;\Rightarrow\; p = 2{,}5,\quad q = 5", font_size=44, color=MUTED)
        check = MathTex(r"x = 1\text{:}\quad 3 \cdot 3{,}5 = 10{,}5", r"\;\neq\;", r"1 + 5 + 5 = 11",
                        font_size=44, color=MUTED)
        check[1].set_color(RED)
        right2 = MathTex(r"px + 2x = (p + 2)x", font_size=50, color=GREEN)
        tip = Text("Legg sammen tallene foran x, ikke gang dem", font_size=28, color=MUTED)
        rows = VGroup(wrong2, p_wrong, check, right2, tip).arrange(DOWN, buff=0.55).shift(DOWN * 0.3)
        with self.voiceover(
            f"Den andre feilen skjer når du ganger ut. {mark('wrong')}Mange slår sammen p x og to x til to p x. "
            f"{mark('p')}Da blir to p lik fem, og p blir to komma fem. {mark('chk')}En prøve med x lik én avslører "
            f"feilen: venstre side gir ti komma fem, men høyre side gir elleve. {mark('right')}Riktig er at p x "
            f"pluss to x er p pluss to, ganger x. {mark('tip')}Du legger sammen tallene foran x, du ganger dem ikke."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.play(Indicate(wrong2[1], color=RED, scale_factor=1.3))
            self.wait_until_bookmark("p")
            self.play(Write(p_wrong))
            self.wait_until_bookmark("chk")
            self.play(Write(check), run_time=1.5)
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2023 · Del 1 · Oppgave 3", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Gitt likningen", font_size=32),
            MathTex(r"x^3 - 5x^2 - 8x + 12 = (x - 1)(x + a)(x - b)", font_size=50),
            MathTex(r"\text{Bestem } a \text{ og } b \text{ slik at likningen blir en identitet.}", font_size=40),
        ).arrange(DOWN, buff=0.4)
        task[0].align_to(task[2], LEFT)
        frame = SurroundingRectangle(task, color=LINE, buff=0.45, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én, uten hjelpemidler, i 1T våren 2023. "
            f"{mark('task')}Gitt likningen x i tredje minus fem x i andre minus åtte x pluss tolv er lik x minus én, "
            "ganger x pluss a, ganger x minus b. Bestem a og b slik at likningen blir en identitet. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        # Step 1: multiply out the right side, two brackets at a time.
        self.heading(5)
        e1 = MathTex(r"(x + a)(x - b)", r"= x^2 - bx + ax - ab", r"= x^2 + (a - b)x - ab", font_size=42)
        e2 = MathTex(r"(x - 1)\big(x^2 + (a - b)x - ab\big)", font_size=42)
        e3 = MathTex(r"= x^3 + (a - b)x^2 - abx", r"\, - x^2 - (a - b)x + ab", font_size=42)
        e4 = MathTex(r"= x^3 + (a - b - 1)x^2 + (b - a - ab)x + ab", font_size=42)
        stack = VGroup(e1, e2, e3, e4).arrange(DOWN, buff=0.5)
        for e in (e3, e4):
            e.align_to(e2, LEFT).shift(RIGHT * 0.6)
        fit(stack, 12.4).move_to(DOWN * 0.3)
        e4_box = SurroundingRectangle(e4, color=ACCENT, buff=0.15, corner_radius=0.06)
        with self.voiceover(
            f"Vi ganger ut høyre side, to parenteser om gangen. {mark('r1')}x pluss a, ganger x minus b, er "
            f"x i andre minus b x pluss a x minus a ganger b. {mark('r1b')}De to leddene med x blir a minus b, ganger x. "
            f"{mark('r2')}Så ganger vi med x minus én. {mark('r3')}x ganger hvert ledd gir x i tredje, a minus b "
            f"ganger x i andre, og minus a ganger b ganger x. {mark('r3b')}Minus én ganger hvert ledd gir minus x i andre, "
            f"minus parentesen a minus b ganger x, og pluss a ganger b. {mark('r4')}Til slutt samler vi leddene etter potenser av x."
        ):
            self.play(Write(e1[0]))
            self.wait_until_bookmark("r1")
            self.play(Write(e1[1]), run_time=1.5)
            self.wait_until_bookmark("r1b")
            self.play(Write(e1[2]), run_time=1.5)
            self.wait_until_bookmark("r2")
            self.play(Write(e2), run_time=1.5)
            self.wait_until_bookmark("r3")
            self.play(Write(e3[0]), run_time=1.5)
            self.wait_until_bookmark("r3b")
            self.play(Write(e3[1]), run_time=1.5)
            self.wait_until_bookmark("r4")
            self.play(Write(e4), run_time=2)
            self.play(Create(e4_box))
        self.clear()

        # Step 2: compare the coefficients, one power of x at a time.
        self.heading(5)
        left = MathTex("x^3", "+", "(-5)", "x^2", "+", "(-8)", "x", "+", "12", font_size=44)
        right = MathTex("x^3", "+", "(a - b - 1)", "x^2", "+", "(b - a - ab)", "x", "+", "ab", font_size=44)
        grid = table(left, right, gap=0.7)
        tags = VGroup(
            Text("venstre side", font_size=24, color=MUTED).next_to(left, LEFT, 0.5),
            Text("høyre side", font_size=24, color=MUTED).next_to(right, LEFT, 0.5),
        )
        for t in tags:
            t.align_to(tags[0], RIGHT)
        top = fit(VGroup(tags, grid), 12.4).move_to(ORIGIN).to_edge(UP, buff=1.4)
        eqs = VGroup(
            MathTex(r"\text{foran } x^2\text{:}\quad", r"a - b - 1 = -5", r"\;\Rightarrow\;", r"a - b = -4", font_size=44),
            MathTex(r"\text{konstantledd:}\quad", r"ab = 12", font_size=44),
            MathTex(r"\text{foran } x\text{:}\quad", r"b - a - ab = -8", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).next_to(top, DOWN, 0.7)
        for e in eqs:
            e[0].set_color(MUTED)
        cols = {i: SurroundingRectangle(VGroup(left[i], right[i]), color=ACCENT, buff=0.1, corner_radius=0.06)
                for i in (0, 2, 5, 8)}
        with self.voiceover(
            f"{mark('cmp')}Nå sammenligner vi med venstre side. Skriver vi den med plusstegn, ser du koeffisientene "
            f"tydelig: minus fem og minus åtte. {mark('c3')}Foran x i tredje står det én på begge sider. "
            f"{mark('c2')}Foran x i andre får vi a minus b minus én lik minus fem, {mark('c2b')}altså a minus b lik "
            f"minus fire. {mark('c0')}Konstantleddene gir a ganger b lik tolv. {mark('c1')}Leddene med x gir en tredje "
            "likning. Den bruker vi til å sjekke svaret til slutt."
        ):
            self.wait_until_bookmark("cmp")
            self.play(FadeIn(tags), Write(left), Write(right), run_time=2)
            self.wait_until_bookmark("c3")
            self.play(Create(cols[0]))
            self.wait_until_bookmark("c2")
            self.play(ReplacementTransform(cols[0], cols[2]), FadeIn(eqs[0][0]), Write(eqs[0][1]))
            self.wait_until_bookmark("c2b")
            self.play(Write(eqs[0][2:]))
            self.wait_until_bookmark("c0")
            self.play(ReplacementTransform(cols[2], cols[8]), FadeIn(eqs[1][0]), Write(eqs[1][1]))
            self.wait_until_bookmark("c1")
            self.play(ReplacementTransform(cols[8], cols[5]), FadeIn(eqs[2][0]), Write(eqs[2][1]))
        self.clear()

        # Step 3: solve the two equations, then check with the third.
        self.heading(5)
        solve = VGroup(
            MathTex(r"a - b = -4 \;\Rightarrow\; a = b - 4", font_size=42),
            MathTex(r"(b - 4) \cdot b = 12", font_size=42),
            MathTex(r"b^2 - 4b - 12 = 0", font_size=42),
            MathTex(r"(b - 6)(b + 2) = 0", font_size=42),
            MathTex(r"b = 6 \;\Rightarrow\; a = 6 - 4 = 2", font_size=42, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        fit(solve, 6.0).move_to(LEFT * 3.5 + DOWN * 0.3)
        chk = MathTex(r"b - a - ab = 6 - 2 - 12 = -8", r"\;\checkmark", font_size=38)
        chk[1].set_color(GREEN)
        answer = MathTex(r"a = 2,\quad b = 6", font_size=50)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        product = MathTex(r"x^3 - 5x^2 - 8x + 12", r"= (x - 1)(x + 2)(x - 6)", font_size=38)
        product.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        product[1].shift(RIGHT * 0.5)
        alt = MathTex(r"b = -2,\ a = -6\text{: samme faktorer}", font_size=34, color=MUTED)
        column = VGroup(chk, VGroup(answer, answer_box), product, alt).arrange(DOWN, buff=0.5)
        fit(column, 6.2).move_to(RIGHT * 3.4 + DOWN * 0.3)
        with self.voiceover(
            f"{mark('s1')}Fra den første likningen er a lik b minus fire. {mark('s2')}Det setter vi inn i a ganger b lik "
            f"tolv: b minus fire, ganger b, er tolv. {mark('s3')}Det gir andregradslikningen b i andre minus fire b "
            f"minus tolv lik null. {mark('s4')}Minus seks og to har produkt minus tolv og sum minus fire, så den "
            f"kan skrives som b minus seks, ganger b pluss to. {mark('s5')}Vi tar b lik seks. Da blir a lik seks "
            "minus fire, altså to."
        ):
            for i in range(5):
                self.wait_until_bookmark(f"s{i + 1}")
                self.play(Write(solve[i]), run_time=1.2)
        with self.voiceover(
            f"{mark('chk')}Nå sjekker vi leddet med x: b minus a minus a ganger b blir seks minus to minus tolv, altså "
            f"minus åtte. Det stemmer. {mark('ans')}Svaret er a lik to og b lik seks, {mark('prod')}og polynomet er "
            f"x minus én, ganger x pluss to, ganger x minus seks. {mark('alt')}Den andre løsningen, b lik minus "
            "to, gir a lik minus seks. Det gir de samme tre faktorene, bare i en annen rekkefølge."
        ):
            self.wait_until_bookmark("chk")
            self.play(Write(chk), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("prod")
            self.play(Write(product), run_time=2)
            self.wait_until_bookmark("alt")
            self.play(FadeIn(alt))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = fit(rule_tex(46), 11.5).shift(UP * 1.6)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Gang ut siden med konstantene", font_size=28),
            Text("2. Samle leddene etter potenser av x", font_size=28),
            Text("3. Sett koeffisientene like, ett ledd om gangen", font_size=28),
            Text("4. Én verdi for x er ikke nok", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: to polynomer er like for alle x nøyaktig når koeffisientene er like, ledd for ledd. "
            "Skal du bestemme konstanter, ganger du ut, samler leddene etter potenser av x og setter koeffisientene "
            "like. Hvert ledd gir én likning, og én verdi for x er ikke nok. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
