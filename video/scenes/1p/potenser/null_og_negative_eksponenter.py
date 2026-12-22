"""Null og negative eksponenter · Matematikk 1P · Tall, potenser og standardform.

Content: server/knowledge_base/1p/tall-og-potenser/potenser.md, rule «Null og negative eksponenter»,
plus the key points «En negativ eksponent gir ikke et negativt tall» and «Skal du sortere tall».
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 1, oppgave 5, Utdanningsdirektoratet, PDF page 14
(bokmål). The KB's «eksamen-1: Sorter potenser og røtter» is this task with new numbers; the original
needs 3⁻² and 10⁻¹, and 1/2³ (= 2⁻³) sits between them.
The solutions are our own. Checked with sympy: 2³ … 2⁻² is 8, 4, 2, 1, 1/2, 1/4 and each step divides
by 2; 10³ … 10⁻² is 1000, 100, 10, 1, 0,1, 0,01 and each step divides by 10; 2⁻² = 1/2² = 1/4;
5⁰ = 1; 5¹ = 5 and 5 : 5 = 1; 5⁻² = 1/5² = 1/25 = 4/100 = 0,04 and −5² = −25; 10⁻³ = 1/10³ = 1/1000 = 0,001;
10⁻² = 0,01 < 2⁻² = 0,25; exam: 10⁻¹ = 1/10 = 0,1, 3⁻² = 1/3² = 1/9 ≈ 0,111, 1/2³ = 1/8 = 0,125, √81 = 9,
2 · 2⁴ = 2 · 16 = 32, 10² = 100, √10⁶ = √1 000 000 = 1000 (1000 · 1000 = 10⁶), so
10⁻¹ < 3⁻² < 1/2³ < √81 < 2 · 2⁴ < 10² < √10⁶, and 1/10 < 1/9 < 1/8.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1p/potenser/null_og_negative_eksponenter.py NullOgNegativeEksponenter
With voice:            uv run manim -ql scenes/1p/potenser/null_og_negative_eksponenter.py NullOgNegativeEksponenter
Final:                 uv run manim -qh scenes/1p/potenser/null_og_negative_eksponenter.py NullOgNegativeEksponenter
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"a^0 = 1 \qquad a^{-n} = \frac{1}{a^n}"
TITLE = "Hva betyr null og negative eksponenter? | 1P matematikk"
TOPIC_URL = "enkellaering.no/pensum/1p/tall-og-potenser/potenser"
AGENDA = [
    "Mønsteret bak reglene",
    "Reglene",
    "Tre eksempler",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
COLUMNS = (-5.0, -3.0, -1.0, 1.0, 3.0, 5.0)  # x of the six columns in the pattern tables


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def block(height: float, width: float, new: bool = False) -> Rectangle:
    """One bar in the halving pattern: grey for powers you know, yellow for 2⁰ and below."""
    return Rectangle(
        width=width, height=height, stroke_width=3,
        stroke_color=ACCENT if new else AXIS, fill_color=FILL if new else LINE, fill_opacity=1,
    )


def power_column(base: str, exp: str, value: str, x: float, top: float, size: int = 60) -> VGroup:
    """A power over its value, joined by a standing «=»: one column of a pattern table."""
    power = MathTex(f"{base}^{{{exp}}}", font_size=size).move_to([x, top, 0])
    eq = MathTex("=", font_size=44, color=MUTED).rotate(PI / 2).next_to(power, DOWN, 0.2)
    val = MathTex(value, font_size=size - 6).next_to(eq, DOWN, 0.2)
    return VGroup(power, eq, val)


def step_arrows(values: list[Mobject], y: float, label: str) -> list[VGroup]:
    """Arrows from each value to the next, labelled with what you divide by."""
    out = []
    for a, b in zip(values, values[1:]):
        arrow = Arrow([a.get_right()[0] + 0.15, y, 0], [b.get_left()[0] - 0.15, y, 0], buff=0, color=ACCENT,
                      stroke_width=4, max_tip_length_to_length_ratio=0.25)
        out.append(VGroup(arrow, MathTex(label, font_size=34, color=ACCENT).next_to(arrow, DOWN, 0.12)))
    return out


class NullOgNegativeEksponenter(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.pattern()
        self.rules()
        self.examples()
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

    # --- intro: two questions, then the agenda ---------------------------------------------

    def intro(self):
        q0 = MathTex("2^{0}", "=", "?", font_size=110)
        q1 = MathTex("2^{-1}", "=", "?", font_size=110).next_to(q0, DOWN, 0.9)
        q1.shift(RIGHT * (q0[1].get_x() - q1[1].get_x()))  # the «=» signs line up
        questions = VGroup(q0, q1).move_to(LEFT * 3.6)
        for q in (q0, q1):
            q[2].set_color(ACCENT)

        title = VGroup(
            Text("Null og negative", font_size=62, weight=BOLD),
            Text("eksponenter", font_size=62, weight=BOLD, color=ACCENT),
        ).arrange(DOWN, buff=0.2)
        sub = Text("Matematikk 1P · Potenser", font_size=26, color=MUTED)
        formula = MathTex(RULE, font_size=52)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.4 + UP * 0.2)
        fit(right, 6.4)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(questions, right, brand)

        one = MathTex("1", font_size=110, color=ACCENT).move_to(q0[2])
        half = MathTex(r"\frac{1}{2}", font_size=110, color=ACCENT).move_to(q1[2]).align_to(q1[2], LEFT)
        with self.voiceover(
            "Hva er to opphøyd i null? Mange svarer null. "
            f"{mark('q1')}Og to opphøyd i minus én, er det minus to? "
            f"{mark('a0')}Nei. To opphøyd i null er én, {mark('a1')}og to opphøyd i minus én er en halv. "
            f"{mark('why')}I denne videoen ser du hvorfor, og etterpå kan du regne med null og negative eksponenter "
            "selv."
        ):
            self.play(Indicate(q0, color=ACCENT, scale_factor=1.08), run_time=1.2)
            self.wait_until_bookmark("q1")
            self.play(Indicate(q1, color=ACCENT, scale_factor=1.08), run_time=1.2)
            self.wait_until_bookmark("a0")
            self.play(ReplacementTransform(q0[2], one), run_time=0.8)
            self.wait_until_bookmark("a1")
            self.play(ReplacementTransform(q1[2], half), run_time=0.8)
            self.wait_until_bookmark("why")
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
            f"Først ser vi på {mark('r1')}et mønster som forklarer reglene. {mark('r2')}Så skriver vi opp "
            f"reglene, {mark('r3')}og regner tre eksempler. {mark('r4')}Vi ser på de vanligste feilene, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(q0[:2], q1[:2], one, half, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · mønsteret: del på 2 for hvert steg ----------------------------------------------

    def pattern(self):
        self.section(1)
        exps = ("3", "2", "1", "0", "-1", "-2")
        values = ("8", "4", "2", "1", r"\frac{1}{2}", r"\frac{1}{4}")
        sizes = (8, 4, 2, 1, 0.5, 0.25)
        base_y, unit = -3.1, 0.42
        ground = Line([-6.3, base_y, 0], [6.3, base_y, 0], color=AXIS, stroke_width=3)
        cols = [power_column("2", e, v, x, 2.2) for e, v, x in zip(exps, values, COLUMNS)]
        bars = [block(s * unit, 1.1, new=i >= 3).move_to([x, base_y + s * unit / 2, 0])
                for i, (s, x) in enumerate(zip(sizes, COLUMNS))]
        arrows = step_arrows([c[2] for c in cols], cols[0][2].get_y(), ":2")
        note = Text("Ett steg mot høyre: eksponenten blir 1 mindre, og tallet deles på 2", font_size=26,
                    color=MUTED).next_to(ground, DOWN, 0.25)

        def show(i: int):
            self.play(Write(cols[i][0]), FadeIn(cols[i][1]), run_time=0.6)
            self.play(Write(cols[i][2]), GrowFromEdge(bars[i], DOWN), run_time=0.8)

        with self.voiceover(
            "Vi starter med noe du kjenner. "
            f"{mark('c0')}To i tredje er to ganger to ganger to, altså åtte. {mark('c1')}To i andre er fire, "
            f"{mark('c2')}og to i første er bare to."
        ):
            self.play(Create(ground), run_time=0.5)
            for i in range(3):
                self.wait_until_bookmark(f"c{i}")
                show(i)

        with self.voiceover(
            f"{mark('exp')}Se på eksponentene. For hvert steg mot høyre går eksponenten ned med én. "
            f"{mark('div')}Og se på tallene: åtte, fire, to. Tallet blir halvert hver gang. Vi deler på to."
        ):
            self.wait_until_bookmark("exp")
            self.play(*(cols[i][0][0][1:].animate.set_color(ACCENT) for i in range(3)), run_time=0.8)
            self.wait_until_bookmark("div")
            self.play(GrowArrow(arrows[0][0]), FadeIn(arrows[0][1]), run_time=0.6)
            self.play(GrowArrow(arrows[1][0]), FadeIn(arrows[1][1]), run_time=0.6)
            self.play(FadeIn(note), run_time=0.8)

        box = SurroundingRectangle(cols[3][:3], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('c3')}Fortsett mønsteret ett steg til. To delt på to er én. "
            f"{mark('box')}Altså er to opphøyd i null lik én. Ikke null, men én."
        ):
            self.wait_until_bookmark("c3")
            self.play(GrowArrow(arrows[2][0]), FadeIn(arrows[2][1]), run_time=0.6)
            cols[3][0][0][1:].set_color(ACCENT)
            show(3)
            self.wait_until_bookmark("box")
            self.play(Create(box))

        with self.voiceover(
            f"{mark('c4')}Mønsteret stopper ikke her. Én delt på to er en halv, så to opphøyd i minus én er en halv. "
            f"{mark('c5')}En halv delt på to er en fjerdedel, så to opphøyd i minus to er en fjerdedel. "
            f"{mark('never')}Søylene blir mindre og mindre, men de blir aldri null, og de blir aldri negative."
        ):
            for i in (4, 5):
                self.wait_until_bookmark(f"c{i}")
                self.play(GrowArrow(arrows[i - 1][0]), FadeIn(arrows[i - 1][1]), run_time=0.6)
                cols[i][0][0][1:].set_color(ACCENT)
                show(i)
            self.wait_until_bookmark("never")
            self.play(Indicate(VGroup(*bars[3:]), color=ACCENT, scale_factor=1.15), run_time=1.5)
        self.clear()

        self.heading(1)
        tens = ("1000", "100", "10", "1", r"0{,}1", r"0{,}01")
        cols = [power_column("10", e, v, x, 1.4, size=56) for e, v, x in zip(exps, tens, COLUMNS)]
        arrows = step_arrows([c[2] for c in cols], cols[0][2].get_y(), ":10")
        box = SurroundingRectangle(cols[3], color=ACCENT, buff=0.15, corner_radius=0.08)
        place = Text("Minus 2 i eksponenten: ett-tallet står på andre plass etter kommaet", font_size=28,
                     color=MUTED).to_edge(DOWN, buff=1.2)
        for col in cols:
            col[0][0][2:].set_color(ACCENT)  # the exponent, after the two digits of 10
        with self.voiceover(
            f"{mark('t')}Det samme skjer med tierpotenser, men nå deler du på ti for hvert steg. "
            f"{mark('zero')}Ti opphøyd i null er også én. {mark('neg')}Ti opphøyd i minus én er null komma én, "
            f"og ti opphøyd i minus to er null komma null én. {mark('place')}Legg merke til at minus to i "
            "eksponenten setter ett-tallet på andre plass etter kommaet."
        ):
            self.wait_until_bookmark("t")
            self.play(LaggedStart(*(FadeIn(c) for c in cols[:3]), lag_ratio=0.4), run_time=1.5)
            self.play(LaggedStart(*(GrowArrow(a[0]) for a in arrows[:2]), lag_ratio=0.5),
                      FadeIn(arrows[0][1], arrows[1][1]), run_time=1)
            self.wait_until_bookmark("zero")
            self.play(GrowArrow(arrows[2][0]), FadeIn(arrows[2][1], cols[3]), run_time=0.8)
            self.play(Create(box))
            self.wait_until_bookmark("neg")
            for i in (4, 5):
                self.play(GrowArrow(arrows[i - 1][0]), FadeIn(arrows[i - 1][1], cols[i]), run_time=0.8)
            self.wait_until_bookmark("place")
            self.play(FadeIn(place), Circumscribe(cols[5][2], color=ACCENT), run_time=1.2)
        self.clear()

    # --- 2 · reglene ----------------------------------------------------------------------------

    def rules(self):
        self.section(2)
        zero = MathTex("a^0", "=", "1", font_size=100)
        neg = MathTex("a^{-n}", "=", r"\frac{1}{a^n}", font_size=100)
        VGroup(zero, neg).arrange(RIGHT, buff=2.6).shift(UP * 1.1)
        zero_label = VGroup(
            Text("alle tall opphøyd i null", font_size=26, color=ACCENT),
            Text("blir 1", font_size=26, color=ACCENT),
        ).arrange(DOWN, buff=0.12)
        neg_label = VGroup(
            Text("minus i eksponenten:", font_size=26, color=ACCENT),
            Text("1 delt på potensen", font_size=26, color=ACCENT),
        ).arrange(DOWN, buff=0.12)
        neg_label.next_to(neg, DOWN, 0.4)
        zero_label.move_to(neg_label).set_x(zero.get_x())  # both labels on one line, under the taller formula
        cond = VGroup(
            MathTex(r"a \neq 0", font_size=40, color=MUTED),
            Text("du kan ikke dele på null", font_size=28, color=MUTED),
        ).arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=1.0)
        with self.voiceover(
            f"Nå kan vi skrive reglene. {mark('zero')}a opphøyd i null er én, uansett hvilket tall a er. "
            f"{mark('neg')}Og a opphøyd i minus n er én delt på a opphøyd i n. {mark('recipe')}Med andre ord: "
            "ta bort minustegnet i eksponenten, og sett potensen under en brøkstrek med én over. "
            f"{mark('cond')}Det eneste kravet er at a ikke er null, for du kan ikke dele på null."
        ):
            self.wait_until_bookmark("zero")
            self.play(Write(zero), run_time=1.2)
            self.play(FadeIn(zero_label, shift=UP * 0.15))
            self.wait_until_bookmark("neg")
            self.play(Write(neg), run_time=1.5)
            self.play(FadeIn(neg_label, shift=UP * 0.15))
            self.wait_until_bookmark("recipe")
            self.play(Indicate(neg[0], color=ACCENT), run_time=1)
            self.play(Indicate(neg[2], color=ACCENT), run_time=1)
            self.wait_until_bookmark("cond")
            self.play(FadeIn(cond))
        self.clear()

        self.heading(2)
        check = MathTex("2^{-2}", "=", r"\frac{1}{2^2}", "=", r"\frac{1}{4}", font_size=90).shift(UP * 0.8)
        answer_box = SurroundingRectangle(check[4], color=ACCENT, buff=0.15, corner_radius=0.08)
        recall = MathTex(r"2^0 = 1", r"\qquad 2^{-1} = \frac{1}{2}", r"\qquad 2^{-2} = \frac{1}{4}",
                         font_size=48, color=MUTED).shift(DOWN * 2.1)
        recall_box = SurroundingRectangle(recall[2], color=ACCENT, buff=0.12, corner_radius=0.06)
        recall_head = Text("Fra mønsteret:", font_size=26, color=MUTED).next_to(recall, UP, 0.35)
        with self.voiceover(
            f"{mark('check')}Vi sjekker med mønsteret. To opphøyd i minus to blir én delt på to i andre. "
            f"{mark('calc')}To i andre er fire, så svaret er en fjerdedel. "
            f"{mark('same')}Det er akkurat det mønsteret ga oss."
        ):
            self.wait_until_bookmark("check")
            self.play(Write(check[:3]), run_time=1.5)
            self.wait_until_bookmark("calc")
            self.play(Write(check[3:]), run_time=1)
            self.play(Create(answer_box))
            self.wait_until_bookmark("same")
            self.play(FadeIn(recall_head), FadeIn(recall), run_time=0.8)
            self.play(Create(recall_box))
        self.clear()

    # --- 3 · tre eksempler -------------------------------------------------------------------------

    def examples(self):
        self.section(3)
        e1 = MathTex("5^0", "=", "1", font_size=60)
        e2 = MathTex("5^{-2}", "=", r"\frac{1}{5^2}", "=", r"\frac{1}{25}", "=", r"0{,}04", font_size=60)
        e3 = MathTex("10^{-3}", "=", r"\frac{1}{10^3}", "=", r"\frac{1}{1000}", "=", r"0{,}001", font_size=60)
        rows = VGroup(e1, e2, e3).arrange(DOWN, buff=0.55)
        for row in (e2, e3):
            row.shift(RIGHT * (e1[1].get_x() - row[1].get_x()))  # the first «=» signs line up
        rows.move_to(LEFT * 1.0 + DOWN * 0.1)
        for row, last in ((e1, 2), (e2, 6), (e3, 6)):
            row[last].set_color(ACCENT)
        hundredths = MathTex(r"\frac{1}{25} = \frac{4}{100}", font_size=46, color=MUTED).next_to(e2, RIGHT, 0.7)
        std = Text("Tierpotenser med negativ eksponent bruker du for små tall på standardform", font_size=26,
                   color=MUTED).to_edge(DOWN, buff=0.6)
        fit(std, config.frame_width - 1.5)
        with self.voiceover(
            f"Nå tre eksempler. {mark('e1')}Fem opphøyd i null er én. Du trenger ikke regne noe. "
            f"{mark('e2')}Fem opphøyd i minus to er én delt på fem i andre, altså én delt på tjuefem. "
            f"{mark('dec')}Som desimaltall blir det null komma null fire, for én tjuefemdel er det samme som fire "
            f"hundredeler. {mark('e3')}Ti opphøyd i minus tre er én delt på ti i tredje. "
            f"{mark('e3b')}Det er én delt på tusen, altså null komma null null én."
        ):
            self.wait_until_bookmark("e1")
            self.play(Write(e1), run_time=1)
            self.wait_until_bookmark("e2")
            self.play(Write(e2[:5]), run_time=2)
            self.wait_until_bookmark("dec")
            self.play(Write(e2[5:]), FadeIn(hundredths, shift=LEFT * 0.2), run_time=1)
            self.wait_until_bookmark("e3")
            self.play(Write(e3[:3]), run_time=1.5)
            self.wait_until_bookmark("e3b")
            self.play(Write(e3[3:]), run_time=1.5)

        with self.voiceover(
            f"{mark('std')}Slike tierpotenser møter du igjen når du skriver små tall på standardform. "
            f"{mark('tip')}Og ser du en negativ eksponent, vet du nå at svaret er et lite, positivt tall."
        ):
            self.wait_until_bookmark("std")
            self.play(FadeIn(std))
            self.wait_until_bookmark("tip")
            self.play(Indicate(VGroup(e2[6], e3[6]), color=ACCENT, scale_factor=1.12), run_time=1.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        given = VGroup(Text("Regn ut", font_size=30, color=MUTED), MathTex("5^0", font_size=44, color=MUTED))
        given.arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.3)
        wrong = MathTex("5^0 = 0", font_size=80, color=RED)
        right = MathTex("5^0 = 1", font_size=80, color=GREEN)
        VGroup(wrong, right).arrange(DOWN, buff=1.0).shift(UP * 0.5 + LEFT * 2.0)
        only = Text("null i eksponenten gir ikke null", font_size=28, color=RED).next_to(wrong, RIGHT, 0.6)
        why = MathTex(r"5^1 = 5 \qquad 5^0 = 5 : 5 = 1", font_size=44, color=MUTED).next_to(right, DOWN, 0.7)
        why.set_x(0)
        with self.voiceover(
            "Den første feilen er å tro at et tall opphøyd i null blir null. "
            f"{mark('wrong')}Fem opphøyd i null er ikke null. {mark('right')}Det er én. "
            f"{mark('why')}Tenk på mønsteret: fem i første er fem. Går du ett steg ned, deler du på fem, og fem "
            "delt på fem er én."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(FadeIn(only, shift=LEFT * 0.2), Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("why")
            self.play(Write(why), run_time=1.5)
        self.clear()

        self.heading(4)
        given = VGroup(Text("Regn ut", font_size=30, color=MUTED), MathTex("5^{-2}", font_size=44, color=MUTED))
        given.arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.3)
        wrong = MathTex(r"5^{-2} = -25", font_size=72, color=RED).shift(UP * 1.2)
        means = VGroup(
            MathTex(r"-25 = -5^2", font_size=44, color=RED),
            Text("er noe helt annet", font_size=28, color=RED),
        ).arrange(RIGHT, buff=0.35).next_to(wrong, DOWN, 0.45)
        right = MathTex(r"5^{-2} = \frac{1}{25} = 0{,}04", font_size=72, color=GREEN).next_to(means, DOWN, 0.8)
        tip = Text("Minus i eksponenten gjør ikke svaret negativt", font_size=30, color=MUTED)
        tip.next_to(right, DOWN, 0.7)
        with self.voiceover(
            "Den andre feilen er å tro at minus i eksponenten gir et negativt svar. "
            f"{mark('wrong')}Fem opphøyd i minus to er ikke minus tjuefem. {mark('means')}Minus tjuefem er minus "
            f"fem i andre, og det er noe helt annet. {mark('right')}Fem opphøyd i minus to er én tjuefemdel, "
            f"null komma null fire. {mark('tip')}Minustegnet i eksponenten betyr én delt på. Det gjør ikke svaret "
            "negativt."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("means")
            self.play(FadeIn(means, shift=UP * 0.15))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.5)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        question = VGroup(
            Text("Hvilket tall er minst?", font_size=30, color=MUTED),
            MathTex(r"10^{-2} \quad \text{eller} \quad 2^{-2}", font_size=52),
        ).arrange(DOWN, buff=0.25).to_edge(UP, buff=1.2)
        wrong = VGroup(
            Text("Feil", font_size=30, color=RED),
            MathTex(r"10^{-2} > 2^{-2}", font_size=52, color=RED),
            Text("«10 er jo større enn 2»", font_size=26, color=RED),
        ).arrange(DOWN, buff=0.4).move_to(LEFT * 3.6 + DOWN * 0.8)
        right = VGroup(
            Text("Riktig", font_size=30, color=GREEN),
            MathTex(r"10^{-2} = \frac{1}{100} = 0{,}01", font_size=46),
            MathTex(r"2^{-2} = \frac{1}{4} = 0{,}25", font_size=46),
            MathTex(r"10^{-2} < 2^{-2}", font_size=52, color=GREEN),
        ).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.2 + DOWN * 0.8)
        tip = Text("Jo større tall du deler 1 på, jo mindre blir svaret", font_size=28, color=MUTED)
        tip.to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Den tredje feilen handler om store grunntall. "
            f"{mark('q')}Hvilket tall er minst, ti opphøyd i minus to eller to opphøyd i minus to? "
            f"{mark('wrong')}Mange tenker at ti er større enn to, så ti opphøyd i minus to må være størst. "
            f"{mark('ten')}Men regn ut. Ti opphøyd i minus to er én hundredel, null komma null én. "
            f"{mark('two')}To opphøyd i minus to er en fjerdedel, null komma to fem. "
            f"{mark('why')}Med negativ eksponent deler du én på potensen. Jo større tall du deler på, jo mindre "
            "blir svaret."
        ):
            self.wait_until_bookmark("q")
            self.play(FadeIn(question))
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong[0]), Write(wrong[1]), run_time=1.2)
            self.play(FadeIn(wrong[2]))
            self.play(Create(Cross(wrong[1], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("ten")
            self.play(FadeIn(right[0]), Write(right[1]), run_time=1.5)
            self.wait_until_bookmark("two")
            self.play(Write(right[2]), run_time=1.5)
            self.wait_until_bookmark("why")
            self.play(Write(right[3]), FadeIn(tip))
            self.play(Create(SurroundingRectangle(right[3], color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 1 · Oppgave 5", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = Text("Gjør beregninger og sorter tallene i stigende rekkefølge.", font_size=32)
        # Same seven numbers as the exam, roughly in its reading order, each in an oval like on the paper.
        exprs = (r"\sqrt{81}", r"\sqrt{10^6}", r"3^{-2}", r"10^{-1}", r"\frac{1}{2^3}", r"10^2", r"2 \cdot 2^4")
        ovals = [VGroup(Ellipse(width=2.1, height=1.25, color=ACCENT, stroke_width=3), MathTex(e, font_size=48))
                 for e in exprs]
        grid = VGroup(VGroup(*ovals[:4]).arrange(RIGHT, buff=0.35), VGroup(*ovals[4:]).arrange(RIGHT, buff=0.35))
        grid.arrange(DOWN, buff=0.3)
        content = VGroup(task, grid).arrange(DOWN, buff=0.5)
        frame = SurroundingRectangle(content, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL,
                                     fill_opacity=0.25)
        VGroup(frame, content).next_to(source, DOWN, 0.4)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. "
            f"{mark('task')}Gjør beregninger og sorter tallene i stigende rekkefølge. "
            f"{mark('nums')}Tallene er kvadratroten av åttien, kvadratroten av ti i sjette, tre opphøyd i minus to, "
            "ti opphøyd i minus én, én delt på to i tredje, ti i andre og to ganger to i fjerde. "
            f"{mark('pause')}Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2)
            self.wait_until_bookmark("nums")
            self.play(LaggedStart(*(FadeIn(o, scale=0.8) for o in ovals), lag_ratio=0.6), run_time=4)
        self.wait(1)
        self.clear()

        self.heading(5)
        small = VGroup(
            Text("Små tall", font_size=28, color=MUTED),
            MathTex(r"10^{-1}", "=", r"\frac{1}{10}", "=", r"0{,}1", font_size=44),
            MathTex(r"3^{-2}", "=", r"\frac{1}{3^2}", "=", r"\frac{1}{9}", r"\approx", r"0{,}111", font_size=44),
            MathTex(r"\frac{1}{2^3}", "=", r"\frac{1}{8}", "=", r"0{,}125", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        big = VGroup(
            Text("Store tall", font_size=28, color=MUTED),
            MathTex(r"\sqrt{81}", "=", "9", font_size=44),
            MathTex(r"2 \cdot 2^4", "=", r"2 \cdot 16", "=", "32", font_size=44),
            MathTex(r"10^2", "=", "100", font_size=44),
            MathTex(r"\sqrt{10^6}", "=", r"\sqrt{1\,000\,000}", "=", "1000", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        small.move_to(LEFT * 3.4).to_edge(UP, buff=1.5)
        big.move_to(RIGHT * 3.4).to_edge(UP, buff=1.5)
        for row in (*small[1:], *big[1:]):
            row[-1].set_color(ACCENT)
        with self.voiceover(
            f"Vi regner ut hvert tall, og starter med de små. {mark('a')}Ti opphøyd i minus én er én tidel, "
            f"null komma én. {mark('b')}Tre opphøyd i minus to er én delt på tre i andre, altså én niendedel. "
            f"Det er omtrent null komma én én én. {mark('c')}Én delt på to i tredje er én åttendedel, null komma "
            "én to fem."
        ):
            self.play(FadeIn(small[0]))
            for key, row in zip("abc", small[1:]):
                self.wait_until_bookmark(key)
                self.play(Write(row), run_time=1.8)

        with self.voiceover(
            f"{mark('d')}Så de store. Kvadratroten av åttien er ni. {mark('e')}To ganger to i fjerde er to ganger "
            f"seksten, altså trettito. {mark('f')}Ti i andre er hundre. {mark('g')}Og ti i sjette er en million. "
            "Kvadratroten av en million er tusen, fordi tusen ganger tusen er en million."
        ):
            self.wait_until_bookmark("d")
            self.play(FadeIn(big[0]))
            for key, row in zip("defg", big[1:]):
                self.wait_until_bookmark(key)
                self.play(Write(row), run_time=1.5)
        self.clear()

        self.heading(5)
        compare = MathTex(r"\frac{1}{10}", "<", r"\frac{1}{9}", "<", r"\frac{1}{8}", font_size=68).to_edge(UP, buff=1.4)
        decimals = MathTex(r"0{,}1", "<", r"0{,}111", "<", r"0{,}125", font_size=44, color=MUTED)
        decimals.next_to(compare, DOWN, 0.35)
        same = Text("Samme teller: jo større nevner, jo mindre tall", font_size=28, color=MUTED)
        same.next_to(decimals, DOWN, 0.35)
        answer = MathTex(r"10^{-1}", "<", r"3^{-2}", "<", r"\frac{1}{2^3}", "<", r"\sqrt{81}", "<", r"2 \cdot 2^4",
                         "<", r"10^2", "<", r"\sqrt{10^6}", font_size=54)
        fit(answer, config.frame_width - 2.0).next_to(same, DOWN, 0.9)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL,
                                          fill_opacity=0.25)
        show = Text("Vis utregningen for hvert tall, ikke bare rekkefølgen", font_size=28, color=MUTED)
        show.next_to(answer_box, DOWN, 0.5)
        with self.voiceover(
            f"{mark('small')}De tre små tallene ligger tett, så se nøye på dem. Én tidel, én niendedel og én "
            f"åttendedel har alle én i telleren. {mark('rule')}Jo større nevner, jo mindre tall. Det ser du også "
            "på desimaltallene: null komma én, null komma én én én og null komma én to fem."
        ):
            self.wait_until_bookmark("small")
            self.play(Write(compare), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(FadeIn(same))
            self.play(Write(decimals), run_time=1.5)

        with self.voiceover(
            f"{mark('order')}Da får vi rekkefølgen: ti opphøyd i minus én, tre opphøyd i minus to, én delt på to i "
            "tredje, kvadratroten av åttien, to ganger to i fjerde, ti i andre og kvadratroten av ti i sjette. "
            f"{mark('show')}Oppgaven gir to poeng, så vis utregningen for hvert tall, ikke bare rekkefølgen."
        ):
            self.wait_until_bookmark("order")
            self.play(FadeIn(answer_box), Write(answer), run_time=4)
            self.wait_until_bookmark("show")
            self.play(FadeIn(show))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(RULE, font_size=72).shift(UP * 1.5)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Alle tall unntatt 0 blir 1 når du opphøyer dem i null", font_size=28),
            Text("2. Minus i eksponenten betyr «1 delt på» potensen", font_size=28),
            Text("3. Minustegnet i eksponenten gjør ikke svaret negativt", font_size=28),
            Text("4. Skal du sortere: regn om til desimaltall først, og vis utregningen", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: alle tall unntatt null blir én når du opphøyer dem i null. En negativ eksponent "
            "betyr én delt på potensen, så fem opphøyd i minus to er én tjuefemdel. Minustegnet gjør ikke svaret "
            "negativt. Og skal du sortere tall, regner du dem om til desimaltall først, og viser utregningen. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
