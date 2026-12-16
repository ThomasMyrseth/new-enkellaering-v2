"""Kjerneregelen · Matematikk R1 · Derivasjon · Derivasjonsregler.

Content: server/knowledge_base/r1/derivasjon/derivasjonsregler.md, rule «Kjerneregelen».
Exam task: Eksamen R1 vår 2025 (REA3056, LK20), del 1, oppgave 1, Utdanningsdirektoratet, PDF page 11
(bokmål).
The solutions are our own. Every derivative on screen was checked with sympy:
(2x + 1)³ gives 6(2x + 1)², and the slopes 6 (right) and 3 (wrong) at x = 0; (2x + 1)³ expanded is
8x³ + 12x² + 6x + 1, whose derivative 24x² + 24x + 6 = 6(2x + 1)²; e^(3x) gives 3e^(3x);
ln(x² + 1) gives 2x/(x² + 1); √(4x + 1) gives 2/√(4x + 1); the exam's e^(−2x) + x⁵/5 − 2π gives
−2e^(−2x) + x⁴.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/r1/derivasjonsregler/kjerneregelen.py Kjerneregelen
With voice:            uv run manim -ql scenes/r1/derivasjonsregler/kjerneregelen.py Kjerneregelen
Final:                 uv run manim -qh scenes/r1/derivasjonsregler/kjerneregelen.py Kjerneregelen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it, split so the two factors can be marked.
RULE = [r"\big(g(u(x))\big)'", "=", r"g'(u)", r"\cdot", r"u'(x)"]
OUTER, INNER = 2, 4
TOPIC_URL = "enkellaering.no/pensum/r1/derivasjon/derivasjonsregler"
AGENDA = [
    "Hva er kjerneregelen?",
    "Et eksempel",
    "Kjerner i e, ln og røtter",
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


def cube(font_size: float) -> tuple[MathTex, Mobject]:
    """f(x) = (2x + 1)³ with the kjerne on a yellow card behind it. Index 1 is the kjerne."""
    eq = MathTex(r"f(x) = (\,", r"2x + 1", r"\,)^3", font_size=font_size)  # \, keeps the card off the parens
    card = SurroundingRectangle(eq[1], color=ACCENT, buff=0.08, corner_radius=0.06, fill_color=FILL, fill_opacity=0.7)
    return eq, card


class Kjerneregelen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.more_kernels()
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

    # --- intro: a function with a kjerne, then the agenda ----------------------------------

    def intro(self):
        eq, card = cube(70)
        outer = SurroundingRectangle(VGroup(eq[0][-1], eq[1], eq[2]), color=MUTED, buff=0.22, corner_radius=0.12)
        outer_label = Text("ytre funksjon", font_size=26, color=MUTED).next_to(outer, UP, 0.15)
        inner_label = Text("kjerne", font_size=26, color=ACCENT).next_to(outer, DOWN, 0.15).match_x(card)
        left = VGroup(outer_label, outer, card, eq, inner_label).move_to(LEFT * 3.7 + UP * 0.4)

        title = fit(Text("Kjerneregelen", font_size=80, weight=BOLD), 6.2)
        sub = Text("Matematikk R1 · Derivasjon", font_size=26, color=MUTED)
        rule = MathTex(*RULE, font_size=46)
        rule_card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                         fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(rule_card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(outer, card, eq, outer_label, inner_label, right, brand)

        expanded = MathTex(r"= 8x^3 + 12x^2 + 6x + 1", font_size=40, color=MUTED).next_to(left, DOWN, 0.6)
        with self.voiceover(
            "Hvordan deriverer du f av x lik to x pluss én, i tredje? "
            f"{mark('expand')}Du kan gange ut parentesen først, men da blir det mye regning. "
            f"{mark('kjerne')}Se heller på det som står inni parentesen: to x pluss én. Det er kjernen. "
            f"{mark('rule')}Med kjerneregelen deriverer du hele uttrykket på én linje, uten å gange ut noe."
        ):
            self.play(Indicate(eq, color=ACCENT, scale_factor=1.04), run_time=1.2)
            self.wait_until_bookmark("expand")
            self.play(Write(expanded), run_time=1.5)
            self.wait_until_bookmark("kjerne")
            self.play(FadeOut(expanded), Indicate(VGroup(card, eq[1]), color=ACCENT, scale_factor=1.15), run_time=1.2)
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(rule_card, color=ACCENT, fade_out=True), run_time=1.5)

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
            f"I denne videoen ser vi først {mark('r1')}hva kjerneregelen sier. {mark('r2')}Så deriverer vi denne "
            f"funksjonen sammen, {mark('r3')}og bruker regelen på e opphøyd i, logaritmer og kvadratrøtter. "
            f"{mark('r4')}Vi ser på feilene som koster flest poeng, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(left, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er det ----------------------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        eq, card = cube(72)
        eq.move_to(UP * 1.6)
        card.move_to(eq[1])
        g_eq = MathTex(r"g(u) = u^3", font_size=52)
        g_eq[0][2].set_color(ACCENT)
        g_eq[0][5].set_color(ACCENT)
        u_eq = MathTex(r"u = 2x + 1", font_size=52, color=ACCENT)
        g_row = VGroup(Text("ytre funksjon", font_size=28, color=MUTED), g_eq)
        u_row = VGroup(Text("kjerne", font_size=28, color=ACCENT), u_eq)
        for label, m in (g_row, u_row):
            label.move_to(LEFT * 1.6, aligned_edge=RIGHT)
            m.next_to(label, RIGHT, 0.5)
        g_row.move_to(DOWN * 0.4, coor_mask=UP)
        u_row.move_to(DOWN * 1.6, coor_mask=UP)
        with self.voiceover(
            "En sammensatt funksjon er en funksjon inni en annen funksjon. "
            f"{mark('outer')}Ytterst i f av x står det noe i tredje. Det er den ytre funksjonen. "
            "Vi kaller den g, og skriver g av u lik u i tredje. "
            f"{mark('inner')}Det som står inni, to x pluss én, er kjernen. Den kaller vi u."
        ):
            self.play(Write(eq))
            self.wait_until_bookmark("outer")
            self.play(Indicate(VGroup(eq[0][-1], eq[2]), color=ACCENT), FadeIn(g_row, shift=UP * 0.15))
            self.wait_until_bookmark("inner")
            self.add(card, eq)  # the card goes behind the formula
            self.play(FadeIn(card), FadeIn(u_row, shift=UP * 0.15))
        self.clear()

        self.heading(1)
        rule = MathTex(*RULE, font_size=76).shift(UP * 0.9)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.35, corner_radius=0.1)
        b_out = Brace(rule[OUTER], DOWN, buff=0.5, color=MUTED)
        b_in = Brace(rule[INNER], DOWN, buff=0.5, color=ACCENT)
        t_out = Text("deriver den ytre,\nla kjernen stå", font_size=26, color=MUTED, line_spacing=0.8)
        t_in = Text("gang med den\nindre deriverte", font_size=26, color=ACCENT, line_spacing=0.8)
        t_out.next_to(b_out, DOWN, 0.2).align_to(b_out, RIGHT)
        t_in.next_to(b_in, DOWN, 0.2).align_to(b_in, LEFT)
        with self.voiceover(
            "Kjerneregelen sier hvordan du deriverer en slik funksjon. "
            f"{mark('f')}Den deriverte er g derivert av u, ganger u derivert av x. "
            f"{mark('outer')}Med ord: deriver den ytre funksjonen, og la kjernen stå urørt inni. "
            f"{mark('inner')}Gang så med den deriverte av kjernen. Den kalles den indre deriverte, "
            "og det er den som er lett å glemme."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(rule), run_time=2.5)
            self.play(Create(box))
            self.wait_until_bookmark("outer")
            self.play(GrowFromCenter(b_out), FadeIn(t_out, shift=UP * 0.1))
            self.wait_until_bookmark("inner")
            self.play(rule[INNER].animate.set_color(ACCENT), GrowFromCenter(b_in), FadeIn(t_in, shift=UP * 0.1))
        self.clear()

        self.heading(1)
        nodes = VGroup()
        for name, x in (("x", -4.5), ("u", 0), ("g", 4.5)):
            circle = Circle(radius=0.6, color=ACCENT, fill_color=FILL, fill_opacity=0.5)
            nodes.add(VGroup(circle, MathTex(name, font_size=60)).move_to(RIGHT * x + UP * 0.6))
        a1 = Arrow(nodes[0].get_right(), nodes[1].get_left(), color=AXIS, buff=0.15)
        a2 = Arrow(nodes[1].get_right(), nodes[2].get_left(), color=AXIS, buff=0.15)
        l1 = Text("3 ganger så fort", font_size=26).next_to(a1, UP, 0.15)
        l2 = Text("2 ganger så fort", font_size=26).next_to(a2, UP, 0.15)
        arc = CurvedArrow(nodes[0].get_bottom() + DOWN * 0.1, nodes[2].get_bottom() + DOWN * 0.1, angle=TAU / 6,
                          color=ACCENT)
        total = MathTex(r"2 \cdot 3 = 6", r"\text{ ganger så fort}", font_size=44, color=ACCENT)
        total.next_to(arc, DOWN, 0.2)
        with self.voiceover(
            "Hvorfor skal du gange? Tenk på det som farter. "
            f"{mark('u')}Hvis u endrer seg tre ganger så fort som x, {mark('g')}og g endrer seg to ganger så fort "
            f"som u, {mark('tot')}da endrer g seg to ganger tre, altså seks ganger så fort som x. "
            "Endringene ganges sammen, lag for lag. Det er akkurat det kjerneregelen gjør."
        ):
            self.play(LaggedStart(*(FadeIn(n, scale=0.8) for n in nodes), lag_ratio=0.3))
            self.wait_until_bookmark("u")
            self.play(GrowArrow(a1), FadeIn(l1))
            self.wait_until_bookmark("g")
            self.play(GrowArrow(a2), FadeIn(l2))
            self.wait_until_bookmark("tot")
            self.play(Create(arc), Write(total))
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        task, card = cube(56)
        VGroup(task, card).to_edge(UP, buff=1.3)
        card.move_to(task[1])
        u_part = MathTex(r"u = 2x + 1", r"\qquad u' = 2", font_size=44, color=ACCENT)
        g_part = MathTex(r"g(u) = u^3", r"\qquad g'(u) = 3u^2", font_size=44)
        VGroup(u_part, g_part).arrange(RIGHT, buff=1.2).next_to(task, DOWN, 0.6)
        with self.voiceover(
            "La oss derivere f av x lik to x pluss én, i tredje, steg for steg. "
            f"{mark('u')}Kjernen er u lik to x pluss én, {mark('du')}og den deriverte av kjernen er to. "
            f"{mark('g')}Den ytre funksjonen er u i tredje. {mark('dg')}Med potensregelen blir den deriverte "
            "tre u i andre."
        ):
            self.add(card, task)
            self.play(FadeIn(card), Write(task))
            for key, part in (("u", u_part[0]), ("du", u_part[1]), ("g", g_part[0]), ("dg", g_part[1])):
                self.wait_until_bookmark(key)
                self.play(FadeIn(part, shift=DOWN * 0.15), run_time=0.5)

        step = MathTex(r"f'(x) = 3(\,", r"2x + 1", r"\,)^2", r"\cdot", r"2", font_size=60)
        step.next_to(VGroup(u_part, g_part), DOWN, 0.8)
        step[4].set_color(ACCENT)
        step_card = SurroundingRectangle(step[1], color=ACCENT, buff=0.07, corner_radius=0.06,
                                         fill_color=FILL, fill_opacity=0.7)
        b_out = Brace(VGroup(step[0][-2:], step[1], step[2]), DOWN, color=MUTED)
        b_in = Brace(step[4], DOWN, color=ACCENT)
        t_out = Text("ytre derivert", font_size=24, color=MUTED).next_to(b_out, DOWN, 0.12)
        t_in = Text("indre derivert", font_size=24, color=ACCENT).next_to(b_in, DOWN, 0.12).align_to(b_in, LEFT)
        answer = MathTex(r"f'(x) = 6(2x + 1)^2", font_size=60).next_to(step, DOWN, 1.3)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        with self.voiceover(
            f"{mark('outer')}Nå setter vi sammen. Først den ytre deriverte: tre ganger kjernen i andre. "
            "Se at to x pluss én står helt urørt inni parentesen. "
            f"{mark('inner')}Så ganger vi med den indre deriverte, to. "
            f"{mark('simp')}Tre ganger to er seks. Svaret er f derivert av x lik seks ganger to x pluss én, i andre."
        ):
            self.wait_until_bookmark("outer")
            self.add(step_card)
            self.play(FadeIn(step_card), Write(step[:3]), run_time=1.5)
            self.play(GrowFromCenter(b_out), FadeIn(t_out))
            self.wait_until_bookmark("inner")
            self.play(Write(step[3:]), GrowFromCenter(b_in), FadeIn(t_in))
            self.wait_until_bookmark("simp")
            self.play(Write(answer), Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 3 · e, ln og røtter --------------------------------------------------------------------

    def more_kernels(self):
        self.section(3)
        rows = [
            (r"u = 3x", (r"\left(e^{3x}\right)' = e^{3x}", r"\cdot 3", r"= 3e^{3x}")),
            (r"u = x^2 + 1", (r"\big(\ln(x^2 + 1)\big)' = \frac{1}{x^2 + 1}", r"\cdot 2x", r"= \frac{2x}{x^2 + 1}")),
            (r"u = 4x + 1", (r"\left(\sqrt{4x + 1}\right)' = \frac{1}{2\sqrt{4x + 1}}", r"\cdot 4",
                             r"= \frac{2}{\sqrt{4x + 1}}")),
        ]
        head = Text("kjerne", font_size=26, color=MUTED)
        labels, mains = VGroup(), VGroup()
        for (label, parts), y in zip(rows, (1.7, 0.1, -1.6)):
            lab = MathTex(label, font_size=38, color=ACCENT).move_to(LEFT * 4.9 + UP * y)
            main = MathTex(*parts, font_size=46)
            main[1].set_color(ACCENT)
            main.move_to(UP * y).align_to(LEFT * 2.9, LEFT)
            labels.add(lab)
            mains.add(main)
        head.next_to(labels[0], UP, 0.35)
        general = MathTex(r"\left(e^{kx}\right)' = k\,e^{kx}", font_size=40, color=MUTED)
        general_box = SurroundingRectangle(general, color=LINE, buff=0.2, corner_radius=0.08)
        VGroup(general, general_box).to_edge(DOWN, buff=0.45).align_to(mains[0], LEFT)

        def show(i: int, outer_mark: str, inner_mark: str):
            self.wait_until_bookmark(outer_mark)
            self.play(FadeIn(labels[i], shift=RIGHT * 0.15), Write(mains[i][0]), run_time=1.5)
            self.wait_until_bookmark(inner_mark)
            self.play(Write(mains[i][1:]), run_time=1.2)

        with self.voiceover(
            "Kjerneregelen trenger du hver gang det står noe annet enn bare x inni en funksjon. "
            f"{mark('e')}Ta e opphøyd i tre x. Kjernen er tre x. e opphøyd i u er sin egen deriverte, så eksponenten "
            f"blir stående som den er. {mark('e2')}Så ganger du med den indre deriverte, tre, og får tre e opphøyd "
            f"i tre x. {mark('k')}Det gjelder generelt: e opphøyd i k x har den deriverte k ganger e opphøyd i k x."
        ):
            self.play(FadeIn(head))
            show(0, "e", "e2")
            self.wait_until_bookmark("k")
            self.play(FadeIn(general_box), Write(general))

        with self.voiceover(
            f"{mark('ln')}Neste: den naturlige logaritmen til x i andre pluss én. Kjernen er x i andre pluss én. "
            "Den naturlige logaritmen til u har den deriverte én delt på u, og den indre deriverte er to x. "
            f"{mark('ln2')}Ganger du sammen, får du to x delt på x i andre pluss én."
        ):
            show(1, "ln", "ln2")

        with self.voiceover(
            f"{mark('sq')}Til slutt kvadratroten av fire x pluss én. Den ytre deriverte er én delt på to ganger "
            f"roten, {mark('sq2')}og den indre deriverte er fire. Fire delt på to er to, så svaret er to delt på "
            "kvadratroten av fire x pluss én."
        ):
            show(2, "sq", "sq2")
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"f(x) = (2x + 1)^3", font_size=44, color=MUTED)
        wrong = MathTex(r"f'(x) = 3(2x + 1)^2", font_size=56, color=RED)
        right = MathTex(r"f'(x) = 3(2x + 1)^2 \cdot 2 = 6(2x + 1)^2", font_size=56, color=GREEN)
        VGroup(task, wrong, right).arrange(DOWN, buff=0.7).shift(DOWN * 0.1)
        fit(right, config.frame_width - 1.5)
        note = Text("glemt den indre deriverte", font_size=26, color=RED).next_to(wrong, RIGHT, 0.6)
        with self.voiceover(
            "Den vanligste feilen med kjerneregelen er å glemme den indre deriverte. "
            f"{mark('wrong')}Da deriverer du bare den ytre funksjonen, og svarer tre ganger to x pluss én i andre. "
            f"{mark('right')}Men kjernen, to x pluss én, har den deriverte to, og den må du gange med. "
            "Riktig svar er seks ganger to x pluss én i andre."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeIn(note))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        axes = Axes(
            x_range=[-1, 1, 0.5], y_range=[-2, 6, 2], x_length=6.2, y_length=5.2,
            axis_config={"color": AXIS},
            x_axis_config={"decimal_number_config": {"num_decimal_places": 0}},  # «1», not «1.0»
        ).move_to(LEFT * 3.2 + DOWN * 0.4)
        axes.x_axis.add_numbers([-1, 1], font_size=22)
        axes.y_axis.add_numbers([-2, 2, 4, 6], font_size=22)
        # f leaves the top of the axes (y = 6) at x = (6^(1/3) − 1)/2 ≈ 0,41.
        graph = axes.plot(lambda x: (2 * x + 1) ** 3, x_range=[-1, 0.408], color=FG, stroke_width=5)
        f_label = MathTex(r"y = (2x + 1)^3", font_size=34).next_to(axes.c2p(-1, 4), RIGHT, 0.1)
        point = Dot(axes.c2p(0, 1), radius=0.1, color=ACCENT)
        good = axes.plot(lambda x: 1 + 6 * x, x_range=[-0.45, 0.6], color=GREEN, stroke_width=5)
        bad = axes.plot(lambda x: 1 + 3 * x, x_range=[-0.9, 0.95], color=RED, stroke_width=5)
        legend_head = MathTex(r"\text{Stigningstall i } x = 0", font_size=36, color=MUTED)
        good_row = MathTex(r"6(2 \cdot 0 + 1)^2 = 6", font_size=40, color=GREEN)
        bad_row = MathTex(r"3(2 \cdot 0 + 1)^2 = 3", font_size=40, color=RED)
        good_note = Text("riktig: treffer grafen", font_size=24, color=GREEN)
        bad_note = Text("feil: for slak", font_size=24, color=RED)
        legend = VGroup(
            legend_head,
            VGroup(good_row, good_note).arrange(DOWN, aligned_edge=LEFT, buff=0.12),
            VGroup(bad_row, bad_note).arrange(DOWN, aligned_edge=LEFT, buff=0.12),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(RIGHT * 3.7 + DOWN * 0.2)
        with self.voiceover(
            f"Forskjellen synes på grafen. {mark('pt')}Se på punktet der x er null. "
            f"{mark('good')}Riktig svar gir stigningstall seks, og den linja ligger akkurat langs grafen, "
            f"som en tangent. {mark('bad')}Det feile svaret gir tre. Den linja er altfor slak, "
            "og skjærer rett gjennom grafen."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), run_time=1.5)
            self.wait_until_bookmark("pt")
            self.play(GrowFromCenter(point), FadeIn(legend_head))
            self.wait_until_bookmark("good")
            self.play(Create(good), FadeIn(legend[1], shift=LEFT * 0.2))
            self.wait_until_bookmark("bad")
            self.play(Create(bad), FadeIn(legend[2], shift=LEFT * 0.2))
        self.clear()

        self.heading(4)
        wrong2 = MathTex(r"\left(e^{3x}\right)' = 3x \cdot e^{3x - 1}", font_size=56, color=RED)
        right2 = MathTex(r"\left(e^{3x}\right)' = e^{3x} \cdot 3 = 3e^{3x}", font_size=56, color=GREEN)
        tip = Text("Potensregelen gjelder bare når x står i grunntallet", font_size=28, color=MUTED)
        VGroup(wrong2, right2, tip).arrange(DOWN, buff=0.8).shift(DOWN * 0.2)
        with self.voiceover(
            "Med e er det en egen felle. "
            f"{mark('wrong')}Noen bruker potensregelen, og skriver tre x ganger e opphøyd i tre x minus én. "
            f"{mark('tip')}Men potensregelen gjelder bare når x står i grunntallet. Her står x i eksponenten. "
            f"{mark('right')}Da blir e opphøyd i tre x stående urørt, og bare den indre deriverte, tre, "
            "kommer ned foran."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        long_head = Text("Gange ut først", font_size=28, color=MUTED)
        long = VGroup(
            MathTex(r"(2x + 1)^3 = 8x^3 + 12x^2 + 6x + 1", font_size=42),
            MathTex(r"f'(x) = 24x^2 + 24x + 6", font_size=42),
            MathTex(r"= 6(4x^2 + 4x + 1) = 6(2x + 1)^2", font_size=42),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        short_head = Text("Kjerneregelen", font_size=28, color=ACCENT)
        short = MathTex(r"f'(x) = 3(2x + 1)^2 \cdot 2 = 6(2x + 1)^2", font_size=46)
        short_box = SurroundingRectangle(short, color=ACCENT, buff=0.25, corner_radius=0.08)
        VGroup(
            VGroup(long_head, long).arrange(DOWN, aligned_edge=LEFT, buff=0.3),
            VGroup(short_head, VGroup(short_box, short)).arrange(DOWN, aligned_edge=LEFT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.8).move_to(DOWN * 0.3)
        with self.voiceover(
            "Til slutt: du kan gange ut parentesen før du deriverer. Det er ikke feil, og du får samme svar. "
            f"{mark('long')}Men se hvor mye regning det blir, bare med tredje potens. "
            f"{mark('short')}Med kjerneregelen er du ferdig på én linje. Du sparer tid på del 1, "
            "og du gjør færre slurvefeil."
        ):
            self.play(FadeIn(long_head))
            self.wait_until_bookmark("long")
            self.play(LaggedStart(*(Write(m) for m in long), lag_ratio=0.6), run_time=3.5)
            self.wait_until_bookmark("short")
            self.play(FadeIn(short_head), Write(short), Create(short_box))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2025 · Del 1 · Oppgave 1", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Deriver funksjonen f gitt ved", font_size=32),
            MathTex(r"f(x) = e^{-2x} + \frac{1}{5}x^5 - 2\pi", font_size=52),
        ).arrange(DOWN, buff=0.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2025. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}Deriver funksjonen f gitt ved f av x lik e opphøyd i minus to x, pluss en femtedel "
            "x i femte, minus to pi. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        top = MathTex(r"f(x) = ", r"e^{-2x}", r"+", r"\frac{1}{5}x^5", r"-", r"2\pi", font_size=52)
        top.to_edge(UP, buff=1.25)
        t1 = MathTex(r"\left(e^{-2x}\right)' = e^{-2x}", r"\cdot (-2)", r"= -2e^{-2x}", font_size=46)
        t1[1].set_color(ACCENT)
        t2 = MathTex(r"\left(\tfrac{1}{5}x^5\right)' = \frac{1}{5} \cdot 5x^4 = x^4", font_size=46)
        t3 = MathTex(r"(2\pi)' = 0", font_size=46)
        terms = VGroup(t1, t2, t3).arrange(DOWN, aligned_edge=LEFT, buff=0.45).next_to(top, DOWN, 0.6)
        terms.set_x(-0.8)
        n1 = MathTex(r"u = -2x", font_size=36, color=ACCENT).next_to(t1, RIGHT, 0.7)
        n3 = Text("konstantledd", font_size=26, color=MUTED).next_to(t3, RIGHT, 0.7).align_to(n1, LEFT)
        answer = MathTex(r"f'(x) = -2e^{-2x} + x^4", font_size=56).next_to(terms, DOWN, 0.6).set_x(0)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)

        def focus(i: int):
            self.play(*(top[j].animate.set_color(ACCENT if j == i else FG) for j in (1, 3, 5)), run_time=0.4)

        with self.voiceover(
            f"Vi tar ett ledd om gangen. {mark('t1')}Det første leddet, e opphøyd i minus to x, har kjernen "
            "minus to x. e opphøyd i kjernen blir stående, "
            f"{mark('in')}og vi ganger med den indre deriverte, minus to. Det gir minus to e opphøyd i minus to x."
        ):
            self.play(Write(top))
            self.wait_until_bookmark("t1")
            focus(1)
            self.play(Write(t1[0]), FadeIn(n1))
            self.wait_until_bookmark("in")
            self.play(Write(t1[1:]))

        with self.voiceover(
            f"{mark('t2')}Det andre leddet trenger bare potensregelen. En femtedel ganger fem x i fjerde "
            f"er x i fjerde. {mark('t3')}Og to pi er bare et tall, selv om det ser ut som noe mer. "
            "Et konstantledd blir null når du deriverer."
        ):
            self.wait_until_bookmark("t2")
            focus(3)
            self.play(Write(t2), run_time=1.5)
            self.wait_until_bookmark("t3")
            focus(5)
            self.play(Write(t3), FadeIn(n3))

        with self.voiceover(
            f"{mark('ans')}Svaret er f derivert av x lik minus to e opphøyd i minus to x, pluss x i fjerde. "
            "Glemmer du minus to fra kjernen, mister du poeng, akkurat som i feilen vi så i sted."
        ):
            self.wait_until_bookmark("ans")
            focus(-1)
            self.play(Write(answer), Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = MathTex(*RULE, font_size=68).shift(UP * 1.3)
        rule[INNER].set_color(ACCENT)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Finn kjernen u og den ytre funksjonen", font_size=28),
            Text("2. Deriver den ytre, og la kjernen stå urørt", font_size=28),
            Text("3. Gang med den indre deriverte, u'", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: finn kjernen og den ytre funksjonen. Deriver den ytre, og la kjernen stå urørt. "
            "Gang så med den deriverte av kjernen, den indre deriverte. Den er lett å glemme, så spør deg selv "
            f"hver gang om det står noe annet enn bare x inni. {mark('more')}Vil du øve mer, finner du oppgaver "
            "med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
