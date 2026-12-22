"""Produktregelen · Matematikk R1 · Derivasjon · Derivasjonsregler.

Content: server/knowledge_base/r1/derivasjon/derivasjonsregler.md, rule «Produktregelen».
Exam task: Eksamen R1 vår 2024 (REA3056, LK20), del 1, oppgave 1, Utdanningsdirektoratet, PDF page 11
(bokmål).
The solutions are our own. Every derivative on screen was checked with sympy: x²·eˣ gives
2x·eˣ + x²·eˣ = x·eˣ(x + 2), which is 0 only at x = 0 and x = −2, and differs from u'·v' = 2x·eˣ;
x·ln x gives 1·ln x + x·1/x = ln x + 1; x·x = x² gives 2x = 1·x + x·1, while u'·v' = 1; the tangent
to y = x² at x = 1 is y = 2x − 1 and touches once, while y = x (slope 1) cuts the graph at x = 0 and
x = 1; the exam's 4x²·ln(3x) has u' = 8x, v' = 1/(3x)·3 = 1/x, and gives
8x·ln(3x) + 4x²·1/x = 8x·ln(3x) + 4x.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/r1/derivasjonsregler/produktregelen.py Produktregelen
With voice:            uv run manim -ql scenes/r1/derivasjonsregler/produktregelen.py Produktregelen
Final:                 uv run manim -qh scenes/r1/derivasjonsregler/produktregelen.py Produktregelen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it, split so each term and its derived factor can be marked.
RULE = [r"(u \cdot v)'", "=", r"u'", r"\cdot v", "+", r"u \cdot", r"v'"]
U_D, V_D = 2, 6  # the derived factor in each term: always drawn in ACCENT
TOPIC_URL = "enkellaering.no/pensum/r1/derivasjon/derivasjonsregler"
AGENDA = [
    "Hva er produktregelen?",
    "Et eksempel",
    "Produkt med ln x",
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


def rule_tex(font_size: float) -> MathTex:
    rule = MathTex(*RULE, font_size=font_size)
    rule[U_D].set_color(ACCENT)
    rule[V_D].set_color(ACCENT)
    return rule


def product(font_size: float) -> MathTex:
    """f(x) = x² · eˣ. Index 1 is u, index 3 is v."""
    return MathTex(r"f(x) =", r"x^2", r"\cdot", r"e^x", font_size=font_size)


class Produktregelen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.with_ln()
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

    def factors(self, u: str, du: str, v: str, dv: str, font_size: float = 44) -> VGroup:
        """The two rows «u = …  u' = …» and «v = …  v' = …», the derivatives in ACCENT."""
        u_row = MathTex(u, r"\qquad " + du, font_size=font_size)
        v_row = MathTex(v, r"\qquad " + dv, font_size=font_size)
        u_row[1].set_color(ACCENT)
        v_row[1].set_color(ACCENT)
        return VGroup(u_row, v_row)

    # --- intro: a product, then the agenda --------------------------------------------------

    def intro(self):
        eq = product(76)
        b_u = Brace(eq[1], DOWN, buff=0.15, color=MUTED)
        b_v = Brace(eq[3], DOWN, buff=0.15, color=MUTED)
        l_u = MathTex("u", font_size=44, color=MUTED).next_to(b_u, DOWN, 0.1)
        l_v = MathTex("v", font_size=44, color=MUTED).next_to(b_v, DOWN, 0.1)
        top = Text("to funksjoner, ganget sammen", font_size=26, color=MUTED).next_to(eq, UP, 0.5)
        left = VGroup(top, eq, b_u, b_v, l_u, l_v).move_to(LEFT * 3.7 + UP * 0.3)

        title = fit(Text("Produktregelen", font_size=80, weight=BOLD), 6.2)
        sub = Text("Matematikk R1 · Derivasjon", font_size=26, color=MUTED)
        rule = rule_tex(46)
        rule_card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                         fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(rule_card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(eq, right, brand)

        with self.voiceover(
            "Hvordan deriverer du f av x lik x i andre ganger e opphøyd i x? "
            f"{mark('two')}Her er to funksjoner av x ganget sammen: x i andre, og e opphøyd i x. "
            f"{mark('tempt')}Det er fristende å derivere hver av dem og gange svarene sammen. Men det blir feil. "
            f"{mark('rule')}Når to funksjoner er ganget sammen, trenger du produktregelen."
        ):
            self.play(Indicate(eq, color=ACCENT, scale_factor=1.04), run_time=1.2)
            self.wait_until_bookmark("two")
            self.play(FadeIn(top), GrowFromCenter(b_u), GrowFromCenter(b_v), FadeIn(l_u), FadeIn(l_v))
            self.wait_until_bookmark("tempt")
            self.play(Indicate(eq[1], color=ACCENT), Indicate(eq[3], color=ACCENT), run_time=1.2)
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
            f"I denne videoen ser vi først {mark('r1')}hva produktregelen sier, og hvorfor den har to ledd. "
            f"{mark('r2')}Så deriverer vi denne funksjonen sammen, {mark('r3')}og et produkt med l-n av x. "
            f"{mark('r4')}Vi ser på feilen som koster flest poeng, {mark('r5')}løser en ekte eksamensoppgave, "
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
        rule = MathTex(*RULE, font_size=76).shift(UP * 1.0)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.35, corner_radius=0.1)
        b1 = Brace(VGroup(rule[2], rule[3]), DOWN, buff=0.5, color=MUTED)
        b2 = Brace(VGroup(rule[5], rule[6]), DOWN, buff=0.5, color=MUTED)
        t1 = Text("deriver u,\nla v stå", font_size=26, color=MUTED, line_spacing=0.8).next_to(b1, DOWN, 0.2)
        t2 = Text("la u stå,\nderiver v", font_size=26, color=MUTED, line_spacing=0.8).next_to(b2, DOWN, 0.2)
        warn = Text("Den deriverte av et produkt er ikke produktet av de deriverte", font_size=28)
        fit(warn, config.frame_width - 1.5).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            "Produktregelen sier hvordan du deriverer to funksjoner, u og v, som er ganget sammen. "
            f"{mark('f')}u ganger v, derivert, er lik u derivert ganger v, pluss u ganger v derivert. "
            f"{mark('first')}I det første leddet deriverer du u, og lar v stå. "
            f"{mark('second')}I det andre leddet lar du u stå, og deriverer v. "
            f"{mark('not')}Så den deriverte av et produkt er ikke produktet av de deriverte. "
            "Du får to ledd, og i hvert ledd er bare én av faktorene derivert."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(rule), run_time=2.5)
            self.play(Create(box))
            self.wait_until_bookmark("first")
            self.play(rule[U_D].animate.set_color(ACCENT), GrowFromCenter(b1), FadeIn(t1, shift=UP * 0.1))
            self.wait_until_bookmark("second")
            self.play(rule[V_D].animate.set_color(ACCENT), GrowFromCenter(b2), FadeIn(t2, shift=UP * 0.1))
            self.wait_until_bookmark("not")
            self.play(FadeIn(warn, shift=UP * 0.1))
        self.clear()

        # Why two terms: u·v is the area of a rectangle, and both sides grow.
        self.heading(1)
        small = rule_tex(48).to_edge(UP, buff=1.2)
        w, h, dw, dh = 4.2, 2.3, 0.75, 0.6
        base = Rectangle(width=w, height=h, color=FG, stroke_width=3, fill_color=LINE, fill_opacity=0.7)
        uv = MathTex(r"u \cdot v", font_size=48).move_to(base)
        u_lab = MathTex("u", font_size=44).next_to(base, DOWN, 0.2)
        v_lab = MathTex("v", font_size=44).next_to(base, LEFT, 0.25)
        strip_style = dict(stroke_color=ACCENT, stroke_width=3, fill_color=FILL, fill_opacity=0.9)
        side = Rectangle(width=dw, height=h, **strip_style).next_to(base, RIGHT, buff=0)
        top = Rectangle(width=w, height=dh, **strip_style).next_to(base, UP, buff=0)
        corner = Rectangle(width=dw, height=dh, stroke_color=AXIS, stroke_width=2, fill_color=LINE,
                           fill_opacity=0.5).next_to(side, UP, buff=0)
        side_lab = MathTex(r"u'", r"\cdot v", font_size=40).next_to(side, RIGHT, 0.25)
        top_lab = MathTex(r"u \cdot", r"v'", font_size=40).next_to(top, UP, 0.2)
        side_lab[0].set_color(ACCENT)
        top_lab[1].set_color(ACCENT)
        VGroup(base, uv, u_lab, v_lab, side, top, corner, side_lab, top_lab).move_to(DOWN * 0.95)
        # fill only, like the strips: an outline would touch the = and + beside each term
        hl1, hl2 = (
            SurroundingRectangle(small[i:i + 2], buff=0.06, corner_radius=0.06, stroke_width=0,
                                 fill_color=FILL, fill_opacity=0.9)
            for i in (2, 5)
        )
        with self.voiceover(
            "Hvorfor blir det to ledd? Tenk på u ganger v som arealet av et rektangel med sidene u og v. "
            f"{mark('grow')}Når x øker litt, vokser begge sidene. "
            f"{mark('side')}Langs den ene siden får arealet en stripe som er v høy, og like bred som økningen i u. "
            "Den gir leddet u derivert ganger v. "
            f"{mark('top')}Langs den andre siden får du en stripe som er u bred, og like høy som økningen i v. "
            "Den gir u ganger v derivert. "
            f"{mark('corner')}Det lille hjørnet er så lite at det forsvinner. Derfor har produktregelen nøyaktig "
            "to ledd."
        ):
            self.play(FadeIn(small), FadeIn(base), Write(uv), FadeIn(u_lab), FadeIn(v_lab))
            self.wait_until_bookmark("grow")
            self.play(Indicate(u_lab, color=ACCENT), Indicate(v_lab, color=ACCENT))
            self.wait_until_bookmark("side")
            self.add(hl1, small)  # the highlight goes behind the formula
            self.play(GrowFromEdge(side, LEFT), FadeIn(side_lab, shift=LEFT * 0.1), FadeIn(hl1))
            self.wait_until_bookmark("top")
            self.add(hl2, small)
            self.play(GrowFromEdge(top, DOWN), FadeIn(top_lab, shift=DOWN * 0.1), FadeIn(hl2))
            self.wait_until_bookmark("corner")
            self.play(FadeIn(corner))
            self.play(Indicate(corner, color=AXIS, scale_factor=1.3))
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        task = product(56).to_edge(UP, buff=1.3)
        u_row, v_row = parts = self.factors(r"u = x^2", r"u' = 2x", r"v = e^x", r"v' = e^x")
        parts.arrange(RIGHT, buff=1.2).next_to(task, DOWN, 0.55)
        with self.voiceover(
            "La oss derivere f av x lik x i andre ganger e opphøyd i x, steg for steg. "
            f"{mark('u')}Den første faktoren er u lik x i andre. {mark('du')}Med potensregelen er u derivert to x. "
            f"{mark('v')}Den andre faktoren er v lik e opphøyd i x, {mark('dv')}og den er sin egen deriverte: "
            "v derivert er også e opphøyd i x."
        ):
            self.play(Write(task))
            for key, part in (("u", u_row[0]), ("du", u_row[1]), ("v", v_row[0]), ("dv", v_row[1])):
                self.wait_until_bookmark(key)
                self.play(FadeIn(part, shift=DOWN * 0.15), run_time=0.5)

        step = MathTex(r"f'(x) =", r"2x", r"\cdot e^x", r"+", r"x^2 \cdot", r"e^x", font_size=60)
        step.next_to(parts, DOWN, 0.75)
        step[1].set_color(ACCENT)
        step[5].set_color(ACCENT)
        b1 = Brace(step[1:3], DOWN, color=MUTED)
        b2 = Brace(step[4:6], DOWN, color=MUTED)
        l1 = MathTex(r"u' \cdot v", font_size=34, color=MUTED).next_to(b1, DOWN, 0.1)
        l2 = MathTex(r"u \cdot v'", font_size=34, color=MUTED).next_to(b2, DOWN, 0.1)
        answer = MathTex(r"f'(x) = x e^x (x + 2)", font_size=60).next_to(step, DOWN, 1.25)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        zeros = MathTex(r"f'(x) = 0 \text{ for } x = 0 \text{ og } x = -2", font_size=36, color=MUTED)
        zeros.next_to(answer_box, DOWN, 0.35)
        with self.voiceover(
            f"{mark('t1')}Nå setter vi inn i regelen. Første ledd er u derivert ganger v: to x ganger e opphøyd i x. "
            f"{mark('t2')}Andre ledd er u ganger v derivert: x i andre ganger e opphøyd i x. "
            f"{mark('fac')}Begge leddene har x og e opphøyd i x felles. Setter du dem utenfor en parentes, får du "
            "f derivert av x lik x e opphøyd i x, ganger x pluss to. "
            f"{mark('zero')}Den formen er nyttig. e opphøyd i x er aldri null, så du ser med en gang at den "
            "deriverte er null når x er null, og når x er minus to."
        ):
            self.wait_until_bookmark("t1")
            self.play(Write(step[:3]), GrowFromCenter(b1), FadeIn(l1), run_time=1.5)
            self.wait_until_bookmark("t2")
            self.play(Write(step[3:]), GrowFromCenter(b2), FadeIn(l2), run_time=1.5)
            self.wait_until_bookmark("fac")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("zero")
            self.play(FadeIn(zeros, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 3 · produkt med ln x ----------------------------------------------------------------------

    def with_ln(self):
        self.section(3)
        task = MathTex(r"f(x) = x \cdot \ln x", font_size=56).to_edge(UP, buff=1.3)
        u_row, v_row = parts = self.factors(r"u = x", r"u' = 1", r"v = \ln x", r"v' = \frac{1}{x}")
        parts.arrange(RIGHT, buff=1.2).next_to(task, DOWN, 0.55)
        step = MathTex(r"f'(x) =", r"1", r"\cdot \ln x", r"+", r"x \cdot", r"\frac{1}{x}", font_size=60)
        step.next_to(parts, DOWN, 0.7)
        step[1].set_color(ACCENT)
        step[5].set_color(ACCENT)
        cancel = SurroundingRectangle(step[4:6], color=ACCENT, buff=0.1, corner_radius=0.06)
        cancel_lab = MathTex(r"= 1", font_size=40, color=ACCENT).next_to(cancel, DOWN, 0.15)
        answer = MathTex(r"f'(x) = \ln x + 1", font_size=60).next_to(step, DOWN, 1.2)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        with self.voiceover(
            "Produktregelen dukker ofte opp sammen med logaritmer. Ta f av x lik x ganger l-n av x. "
            f"{mark('u')}Her er u lik x, og u derivert er én. "
            f"{mark('v')}v er l-n av x, og den har den deriverte én delt på x."
        ):
            self.play(Write(task))
            self.wait_until_bookmark("u")
            self.play(FadeIn(u_row, shift=DOWN * 0.15))
            self.wait_until_bookmark("v")
            self.play(FadeIn(v_row, shift=DOWN * 0.15))

        with self.voiceover(
            f"{mark('t')}Inn i regelen: én ganger l-n av x, pluss x ganger én delt på x. "
            f"{mark('cancel')}Se på det siste leddet. x ganger én delt på x er bare én. "
            "Den forkortingen får du bruk for på eksamen. "
            f"{mark('ans')}Svaret er f derivert av x lik l-n av x, pluss én."
        ):
            self.wait_until_bookmark("t")
            self.play(Write(step), run_time=2)
            self.wait_until_bookmark("cancel")
            self.play(Create(cancel), FadeIn(cancel_lab))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"f(x) = x^2 \cdot e^x", font_size=44, color=MUTED)
        wrong = MathTex(r"f'(x) = 2x \cdot e^x", font_size=56, color=RED)
        right = MathTex(r"f'(x) = 2x e^x + x^2 e^x = x e^x (x + 2)", font_size=56, color=GREEN)
        VGroup(task, wrong, right).arrange(DOWN, buff=0.7).shift(DOWN * 0.1)
        fit(right, config.frame_width - 1.5)
        note = Text("derivert hver faktor for seg", font_size=26, color=RED).next_to(wrong, RIGHT, 0.6)
        with self.voiceover(
            "Den vanligste feilen er å derivere hver faktor for seg, og gange svarene sammen. "
            f"{mark('wrong')}For x i andre ganger e opphøyd i x gir det to x ganger e opphøyd i x. "
            f"{mark('right')}Da mangler et helt ledd. Riktig svar har to ledd: to x e opphøyd i x, "
            "pluss x i andre e opphøyd i x."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeIn(note))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        # Test both rules on x · x = x², where you know the answer.
        self.heading(4)
        rows = VGroup(
            MathTex(r"f(x) = x \cdot x = x^2", font_size=42),
            MathTex(r"f'(x) = 2x", font_size=42),
            MathTex(r"u' \cdot v' = 1 \cdot 1 = 1", font_size=42, color=RED),
            MathTex(r"u' v + u v' = 1 \cdot x + x \cdot 1 = 2x", font_size=42, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        rows[2:].shift(DOWN * 0.35)  # the two rules apart from what we know
        fit(rows, 6.2).move_to(LEFT * 3.5 + DOWN * 0.3)
        known = Text("potensregelen", font_size=24, color=MUTED).next_to(rows[1], RIGHT, 0.4)
        axes = Axes(
            x_range=[-1, 2.3, 1], y_range=[-1, 4.5, 1], x_length=5.0, y_length=5.2,  # ticks clear of the tips
            axis_config={"color": AXIS},
            x_axis_config={"decimal_number_config": {"num_decimal_places": 0}},  # «1», not «1.0»
            y_axis_config={"decimal_number_config": {"num_decimal_places": 0}},
        ).move_to(RIGHT * 3.6 + DOWN * 0.45)
        axes.x_axis.add_numbers([1, 2], font_size=22)
        axes.y_axis.add_numbers([1, 2, 3, 4], font_size=22)
        graph = axes.plot(lambda x: x**2, x_range=[-1, 2.1], color=FG, stroke_width=5)
        f_label = MathTex(r"y = x^2", font_size=34).next_to(axes.c2p(0.2, 3.6), RIGHT, 0.1)
        point = Dot(axes.c2p(1, 1), radius=0.1, color=ACCENT)
        good = axes.plot(lambda x: 2 * x - 1, x_range=[0, 2.2], color=GREEN, stroke_width=5)
        bad = axes.plot(lambda x: x, x_range=[-1, 2.2], color=RED, stroke_width=5)
        with self.voiceover(
            "Er du usikker på en regel, kan du teste den på noe du vet svaret på. "
            f"{mark('f')}Ta x ganger x, som er x i andre. {mark('d')}Den deriverte vet du fra potensregelen: to x. "
            f"{mark('bad')}Deriverer du hver faktor for seg, får du én ganger én, altså én. Det stemmer ikke. "
            f"{mark('good')}Produktregelen gir én ganger x, pluss x ganger én. Det er to x, akkurat riktig."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(rows[0]))
            self.wait_until_bookmark("d")
            self.play(Write(rows[1]), FadeIn(known))
            self.wait_until_bookmark("bad")
            self.play(Write(rows[2]))
            self.wait_until_bookmark("good")
            self.play(Write(rows[3]))

        with self.voiceover(
            f"Du ser det på grafen også. {mark('pt')}Se på punktet der x er én. "
            f"{mark('good')}Stigningstallet to gir en linje som ligger langs grafen, som en tangent. "
            f"{mark('bad')}Stigningstallet én gir en linje som er for slak, og som skjærer rett gjennom grafen."
        ):
            self.play(Create(axes), Create(graph), FadeIn(f_label), run_time=1.5)
            self.wait_until_bookmark("pt")
            self.play(GrowFromCenter(point))
            self.wait_until_bookmark("good")
            self.play(Create(good), Indicate(rows[3], color=GREEN, scale_factor=1.05))
            self.wait_until_bookmark("bad")
            self.play(Create(bad), Indicate(rows[2], color=RED, scale_factor=1.05))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2024 · Del 1 · Oppgave 1", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Deriver funksjonen.", font_size=32),
            MathTex(r"f(x) = 4x^2 \cdot \ln(3x)", font_size=52),
        ).arrange(DOWN, buff=0.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2024. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}Deriver funksjonen f av x lik fire x i andre ganger l-n av tre x. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        top = MathTex(r"f(x) =", r"4x^2", r"\cdot", r"\ln(3x)", font_size=52).to_edge(UP, buff=1.25)
        u_row, v_row = rows = self.factors(
            r"u = 4x^2", r"u' = 8x", r"v = \ln(3x)", r"v' = \frac{1}{3x} \cdot 3 = \frac{1}{x}", font_size=42
        )
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(top, DOWN, 0.5)
        kernel = MathTex(r"\text{kjerne } 3x", font_size=32, color=MUTED).next_to(v_row, RIGHT, 0.6)
        step = MathTex(r"f'(x) =", r"8x", r"\cdot \ln(3x)", r"+", r"4x^2 \cdot", r"\frac{1}{x}", font_size=52)
        step.next_to(rows, DOWN, 0.5)
        step[1].set_color(ACCENT)
        step[5].set_color(ACCENT)
        answer = MathTex(r"f'(x) = 8x \ln(3x) + 4x", font_size=56).next_to(step, DOWN, 0.55)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        with self.voiceover(
            "To funksjoner av x er ganget sammen, så vi bruker produktregelen. "
            f"{mark('u')}Den første faktoren er u lik fire x i andre. Firetallet er bare en konstant som blir "
            "stående, så u derivert er åtte x. "
            f"{mark('v')}Den andre faktoren er v lik l-n av tre x. Her står det en kjerne, tre x. "
            f"{mark('dv')}Kjerneregelen gir én delt på tre x, ganger den indre deriverte, tre. Tretallene forkorter "
            "hverandre, så v derivert er én delt på x."
        ):
            self.play(Write(top))
            self.wait_until_bookmark("u")
            self.play(FadeIn(u_row, shift=DOWN * 0.15))
            self.wait_until_bookmark("v")
            self.play(FadeIn(v_row[0], shift=DOWN * 0.15), FadeIn(kernel))
            self.wait_until_bookmark("dv")
            self.play(Write(v_row[1]), run_time=2)

        with self.voiceover(
            f"{mark('t1')}Nå setter vi inn. u derivert ganger v er åtte x ganger l-n av tre x. "
            f"{mark('t2')}Pluss u ganger v derivert: fire x i andre ganger én delt på x. "
            f"{mark('ans')}Fire x i andre delt på x er fire x. Svaret er f derivert av x lik åtte x l-n av tre x, "
            "pluss fire x. "
            f"{mark('warn')}Pass på den deriverte av l-n av tre x. Skriver du én delt på tre x, har du glemt den "
            "indre deriverte, og da mister du poeng."
        ):
            self.wait_until_bookmark("t1")
            self.play(Write(step[:3]), run_time=1.5)
            self.wait_until_bookmark("t2")
            self.play(Write(step[3:]), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("warn")
            self.play(Circumscribe(v_row[1], color=ACCENT, fade_out=True), run_time=1.5)
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = rule_tex(68).shift(UP * 1.3)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Finn de to faktorene u og v, og deriver hver av dem", font_size=28),
            Text("2. Sett inn: to ledd, med én derivert faktor i hvert", font_size=28),
            Text("3. Forkort, og faktoriser hvis du skal bruke svaret videre", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: når to funksjoner av x er ganget sammen, finner du u og v, og deriverer hver av dem. "
            "Sett inn i regelen: u derivert ganger v, pluss u ganger v derivert. Det blir alltid to ledd, aldri ett. "
            "Forkort til slutt, og faktoriser hvis du skal bruke svaret videre. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
