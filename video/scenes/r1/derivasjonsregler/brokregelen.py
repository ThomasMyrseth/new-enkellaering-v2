"""Brøkregelen · Matematikk R1 · Derivasjon · Derivasjonsregler.

Content: server/knowledge_base/r1/derivasjon/derivasjonsregler.md, rule «Brøkregelen», with the topic's
key point on writing 3/(x − 2) as 3(x − 2)⁻¹.
Exam task: Eksamen R1 vår 2026 (REA3056, LK20), del 1, oppgave 1, Utdanningsdirektoratet, PDF page 13
(bokmål).
The solutions are our own. Every derivative on screen was checked with sympy: x/(x + 1) has u' = v' = 1
and gives (1·(x + 1) − x·1)/(x + 1)² = (x + 1 − x)/(x + 1)² = 1/(x + 1)², which is 1 at x = 0 (tangent
y = x through (0, 0)); the swapped numerator gives −1/(x + 1)² (slope −1 at x = 0), and u'/v' = 1/1 = 1;
the graph's ends f(−0,6) = −1,5 and f(3) = 0,75; ln x / x gives (1/x·x − ln x·1)/x² = (1 − ln x)/x²,
zero only at x = e; x²/x = x has the derivative 1, the rule gives (2x·x − x²·1)/x² = x²/x² = 1, and
u'/v' = 2x; the rule itself against sympy for general u(x), v(x), and the product rule beside it; the
exam's h(x) = 3x² − 5 + 3/(x − 2): (3x²)' = 6x, (−5)' = 0, (0·(x − 2) − 3·1)/(x − 2)² = −3/(x − 2)²,
the same as 3·(−1)(x − 2)⁻²·1, so h'(x) = 6x − 3/(x − 2)².

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

S=scenes/r1/derivasjonsregler/brokregelen.py
Draft (silent, free):  DRAFT=1 uv run manim -ql $S Brokregelen
With voice:            ./render.sh $S Brokregelen
Final:                 ./render.sh $S Brokregelen final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it, split so each term and its derived factor can be marked.
# "\frac{", "}{" and "}" are their own parts: the first and last are empty, "}{" is the fraction bar.
RULE = [r"\left(\frac{u}{v}\right)'", "=",
        r"\frac{", r"u'", r"\cdot v", "-", r"u \cdot", r"v'", "}{", r"v^2", "}"]
U_D, V_D, DEN = 3, 7, 9  # the derived factors, always drawn in ACCENT, and the denominator v²
PRODUCT = [r"(u \cdot v)'", "=", r"u'", r"\cdot v", "+", r"u \cdot", r"v'"]  # Produktregelen's RULE
TOPIC_URL = "enkellaering.no/pensum/r1/derivasjon/derivasjonsregler"
AGENDA = [
    "Hva er brøkregelen?",
    "Et eksempel",
    "Brøk med ln x",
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


def quotient(font_size: float) -> MathTex:
    """f(x) = x / (x + 1). Index 2 is u, index 4 is v."""
    return MathTex(r"f(x) =", r"\frac{", r"x", "}{", r"x + 1", "}", font_size=font_size)


class Brokregelen(VoiceoverScene):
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

    # --- intro: a quotient, then the agenda -------------------------------------------------

    def intro(self):
        eq = quotient(66)
        l_u = MathTex("u", font_size=44, color=MUTED).next_to(eq, RIGHT, 0.5).match_y(eq[2])
        l_v = MathTex("v", font_size=44, color=MUTED).next_to(eq, RIGHT, 0.5).match_y(eq[4])
        t_u = Text("teller", font_size=24, color=MUTED).next_to(l_u, RIGHT, 0.2)
        t_v = Text("nevner", font_size=24, color=MUTED).next_to(l_v, RIGHT, 0.2)
        labels = VGroup(l_u, l_v, t_u, t_v)
        top = Text("én funksjon delt på en annen", font_size=26, color=MUTED).next_to(VGroup(eq, labels), UP, 0.5)
        left = VGroup(top, eq, labels).move_to(LEFT * 3.75 + UP * 0.3)

        title = fit(Text("Brøkregelen", font_size=80, weight=BOLD), 6.2)
        sub = Text("Matematikk R1 · Derivasjon", font_size=26, color=MUTED)
        rule = rule_tex(46)
        rule_card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                         fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(rule_card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(eq, right, brand)

        with self.voiceover(
            "Hvordan deriverer du f av x lik x delt på x pluss én? "
            f"{mark('two')}Her er én funksjon av x delt på en annen: x står i telleren, og x pluss én i nevneren. "
            f"{mark('tempt')}Det er fristende å derivere telleren og nevneren hver for seg. Men det blir feil. "
            f"{mark('rule')}Når én funksjon er delt på en annen, trenger du brøkregelen."
        ):
            self.play(Indicate(eq, color=ACCENT, scale_factor=1.04), run_time=1.2)
            self.wait_until_bookmark("two")
            self.play(FadeIn(top), FadeIn(labels, shift=LEFT * 0.15))
            self.wait_until_bookmark("tempt")
            self.play(Indicate(eq[2], color=ACCENT), Indicate(eq[4], color=ACCENT), run_time=1.2)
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
            f"I denne videoen ser vi først {mark('r1')}hva brøkregelen sier, og hvordan den henger sammen med "
            f"produktregelen. {mark('r2')}Så deriverer vi denne funksjonen sammen, {mark('r3')}og en brøk med "
            f"l-n av x. {mark('r4')}Vi ser på feilene som koster flest poeng, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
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
        rule = MathTex(*RULE, font_size=76).shift(DOWN * 0.25)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.35, corner_radius=0.1)
        # Above the numerator, outside the box: below it sit the fraction bar and v².
        b1 = Brace(rule[U_D:U_D + 2], UP, color=MUTED)
        b2 = Brace(rule[V_D - 1:V_D + 1], UP, color=MUTED)
        for b in (b1, b2):
            b.set_y(box.get_top()[1] + 0.15 + b.height / 2)
        t1 = Text("deriver u,\nla v stå", font_size=26, color=MUTED, line_spacing=0.8).next_to(b1, UP, 0.15)
        t2 = Text("la u stå,\nderiver v", font_size=26, color=MUTED, line_spacing=0.8).next_to(b2, UP, 0.15)
        b3 = Brace(rule[DEN], DOWN, color=MUTED)
        b3.set_y(box.get_bottom()[1] - 0.15 - b3.height / 2)
        t3 = Text("nevneren i andre", font_size=26, color=MUTED).next_to(b3, DOWN, 0.15)
        with self.voiceover(
            "Brøkregelen sier hvordan du deriverer en brøk der både telleren og nevneren er funksjoner av x. "
            "Vi kaller telleren u, og nevneren v. "
            f"{mark('f')}u delt på v, derivert, er lik u derivert ganger v, minus u ganger v derivert, "
            "alt delt på v i andre. "
            f"{mark('first')}Først deriverer du telleren, og ganger med nevneren. "
            f"{mark('second')}Så trekker du fra telleren ganget med den deriverte av nevneren. "
            f"{mark('den')}Under brøkstreken står nevneren i andre. "
            f"{mark('order')}Fordi det står minus i telleren, betyr rekkefølgen noe. Start alltid med u derivert."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(rule), run_time=2.5)
            self.play(Create(box))
            self.wait_until_bookmark("first")
            self.play(rule[U_D].animate.set_color(ACCENT), GrowFromCenter(b1), FadeIn(t1, shift=DOWN * 0.1))
            self.wait_until_bookmark("second")
            self.play(rule[V_D].animate.set_color(ACCENT), GrowFromCenter(b2), FadeIn(t2, shift=DOWN * 0.1))
            self.wait_until_bookmark("den")
            self.play(GrowFromCenter(b3), FadeIn(t3, shift=UP * 0.1))
            self.wait_until_bookmark("order")
            self.play(Circumscribe(VGroup(rule[U_D:U_D + 2]), color=ACCENT, fade_out=True), run_time=1.5)
        self.clear()

        # The sibling: the numerator is the product rule with a minus.
        self.heading(1)
        prod = MathTex(*PRODUCT, font_size=60)
        prod[2].set_color(ACCENT)
        prod[6].set_color(ACCENT)
        quot = rule_tex(60)
        p_name = Text("Produktregelen", font_size=30, color=MUTED)
        q_name = Text("Brøkregelen", font_size=30, color=ACCENT)
        p_row = VGroup(p_name, prod)
        q_row = VGroup(q_name, quot)
        for name, m, y in ((p_name, prod, 1.2), (q_name, quot, -1.0)):
            name.move_to(LEFT * 2.6 + UP * y, aligned_edge=RIGHT)
            m.next_to(name, RIGHT, 0.6).set_y(y)  # names end at one x, so both rules start there
        plus_ring = Circle(radius=0.24, color=ACCENT, stroke_width=3).move_to(prod[4])
        minus_ring = Circle(radius=0.24, color=ACCENT, stroke_width=3).move_to(quot[5])
        den_box = SurroundingRectangle(quot[DEN], color=ACCENT, buff=0.1, corner_radius=0.06)
        why = MathTex(r"\frac{u}{v} = u \cdot \frac{1}{v}", font_size=44, color=MUTED).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Kjenner du produktregelen, er brøkregelen lett å huske. "
            f"{mark('prod')}Produktregelen er u derivert ganger v, pluss u ganger v derivert. "
            f"{mark('quot')}Telleren i brøkregelen har akkurat de samme to leddene. "
            f"{mark('minus')}Forskjellen er at pluss er byttet ut med minus, {mark('den')}og at alt deles på "
            f"v i andre. {mark('why')}Det er ingen tilfeldighet. En brøk er u ganger én delt på v, og bruker du "
            "produktregelen og kjerneregelen på det, kommer brøkregelen ut."
        ):
            self.wait_until_bookmark("prod")
            self.play(FadeIn(p_name), Write(prod), run_time=1.5)
            self.wait_until_bookmark("quot")
            self.play(FadeIn(q_name), Write(quot), run_time=1.5)
            self.wait_until_bookmark("minus")
            self.play(Create(plus_ring), Create(minus_ring))
            self.wait_until_bookmark("den")
            self.play(Create(den_box))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why, shift=UP * 0.1))
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        task = quotient(52).to_edge(UP, buff=1.2)
        u_row, v_row = parts = self.factors(r"u = x", r"u' = 1", r"v = x + 1", r"v' = 1")
        parts.arrange(RIGHT, buff=1.2).next_to(task, DOWN, 0.45)
        with self.voiceover(
            "La oss derivere f av x lik x delt på x pluss én, steg for steg. "
            f"{mark('u')}Telleren er u lik x, {mark('du')}og u derivert er én. "
            f"{mark('v')}Nevneren er v lik x pluss én, {mark('dv')}og v derivert er også én."
        ):
            self.play(Write(task))
            for key, part in (("u", u_row[0]), ("du", u_row[1]), ("v", v_row[0]), ("dv", v_row[1])):
                self.wait_until_bookmark(key)
                self.play(FadeIn(part, shift=DOWN * 0.15), run_time=0.5)

        step = MathTex(r"f'(x) =", r"\frac{", r"1", r"\cdot (x + 1)", "-", r"x \cdot", r"1", "}{", r"(x + 1)^2", "}",
                       font_size=54)
        step[2].set_color(ACCENT)
        step[6].set_color(ACCENT)
        step.next_to(parts, DOWN, 1.05)
        b1 = Brace(step[2:4], UP, buff=0.1, color=MUTED)
        b2 = Brace(step[5:7], UP, buff=0.1, color=MUTED)
        l1 = MathTex(r"u' \cdot v", font_size=32, color=MUTED).next_to(b1, UP, 0.08)
        l2 = MathTex(r"u \cdot v'", font_size=32, color=MUTED).next_to(b2, UP, 0.08)
        simp = MathTex(r"= \frac{x + 1 - x}{(x + 1)^2}", r"= \frac{1}{(x + 1)^2}", font_size=54)
        simp.next_to(step, DOWN, 0.4).align_to(step[0][-1], LEFT)  # under the = of the line above
        answer_box = SurroundingRectangle(simp[1][1:], color=ACCENT, buff=0.18, corner_radius=0.08)
        with self.voiceover(
            f"{mark('t1')}Nå setter vi inn i regelen. Først u derivert ganger v: én ganger x pluss én. "
            f"{mark('t2')}Minus u ganger v derivert: x ganger én. "
            f"{mark('den')}Under brøkstreken: x pluss én, i andre. "
            f"{mark('simp')}I telleren står det x pluss én minus x, og det er bare én. "
            f"{mark('ans')}Svaret er f derivert av x lik én delt på x pluss én i andre. "
            f"{mark('keep')}Legg merke til at nevneren får stå i andre. Ganger du den ut, får du bare mer arbeid. "
            f"{mark('pos')}Og siden et kvadrat aldri er negativt, er den deriverte alltid positiv. "
            "Det får vi bruk for om litt."
        ):
            self.wait_until_bookmark("t1")
            self.play(Write(VGroup(step[0], step[2:4], step[7])), GrowFromCenter(b1), FadeIn(l1), run_time=1.5)
            self.wait_until_bookmark("t2")
            self.play(Write(step[4:7]), GrowFromCenter(b2), FadeIn(l2), run_time=1.5)
            self.wait_until_bookmark("den")
            self.play(Write(step[8]))
            self.wait_until_bookmark("simp")
            self.play(Write(simp[0]), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(Write(simp[1]), Create(answer_box))
            self.wait_until_bookmark("keep")
            self.play(Indicate(step[8], color=ACCENT), Indicate(simp[1][3:], color=ACCENT), run_time=1.5)
            self.wait_until_bookmark("pos")
            self.play(Circumscribe(simp[1][1:], color=ACCENT, fade_out=True), run_time=1.5)
        self.wait(0.5)
        self.clear()

    # --- 3 · brøk med ln x ----------------------------------------------------------------------

    def with_ln(self):
        self.section(3)
        task = MathTex(r"f(x) = \frac{\ln x}{x}", font_size=52).to_edge(UP, buff=1.2)
        u_row, v_row = parts = self.factors(r"u = \ln x", r"u' = \frac{1}{x}", r"v = x", r"v' = 1")
        parts.arrange(RIGHT, buff=1.2).next_to(task, DOWN, 0.45)
        step = MathTex(r"f'(x) =", r"\frac{", r"\frac{1}{x}", r"\cdot x", "-", r"\ln x \cdot", r"1", "}{", r"x^2", "}",
                       font_size=54)
        step[2].set_color(ACCENT)
        step[6].set_color(ACCENT)
        step.next_to(parts, DOWN, 0.95)
        cancel = SurroundingRectangle(step[2:4], color=ACCENT, buff=0.04, corner_radius=0.06)
        cancel_lab = MathTex(r"= 1", font_size=36, color=ACCENT).next_to(cancel, UP, 0.12)
        answer = MathTex(r"f'(x) = \frac{1 - \ln x}{x^2}", font_size=54)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        zero = MathTex(r"f'(x) = 0 \;\text{ når }\; \ln x = 1,\;\text{ altså }\; x = e", font_size=36, color=MUTED)
        bottom = VGroup(VGroup(answer_box, answer), zero).arrange(RIGHT, buff=0.7).next_to(step, DOWN, 0.5)
        fit(bottom, config.frame_width - 1.2)
        with self.voiceover(
            "Brøkregelen dukker ofte opp sammen med logaritmer. Ta f av x lik l-n av x delt på x. "
            f"{mark('u')}Telleren er u lik l-n av x, og u derivert er én delt på x. "
            f"{mark('v')}Nevneren er v lik x, og v derivert er én."
        ):
            self.play(Write(task))
            self.wait_until_bookmark("u")
            self.play(FadeIn(u_row, shift=DOWN * 0.15))
            self.wait_until_bookmark("v")
            self.play(FadeIn(v_row, shift=DOWN * 0.15))

        with self.voiceover(
            f"{mark('t')}Inn i regelen: én delt på x ganger x, minus l-n av x ganger én, alt delt på x i andre. "
            f"{mark('cancel')}Se på det første leddet. Én delt på x ganger x er bare én. "
            f"{mark('ans')}Svaret er f derivert av x lik én minus l-n av x, delt på x i andre. "
            f"{mark('zero')}Nevneren er alltid positiv, så det er telleren som bestemmer fortegnet. "
            "Den deriverte er null når l-n av x er én, altså når x er lik e."
        ):
            self.wait_until_bookmark("t")
            self.play(Write(step), run_time=2)
            self.wait_until_bookmark("cancel")
            self.play(Create(cancel), FadeIn(cancel_lab))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("zero")
            self.play(FadeIn(zero, shift=LEFT * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"f(x) = \frac{x}{x + 1}", font_size=44, color=MUTED)
        wrong = MathTex(r"f'(x) = \frac{1}{1} = 1", font_size=56, color=RED)
        right = MathTex(r"f'(x) = \frac{1 \cdot (x + 1) - x \cdot 1}{(x + 1)^2} = \frac{1}{(x + 1)^2}",
                        font_size=52, color=GREEN)
        VGroup(task, wrong, right).arrange(DOWN, buff=0.6).shift(DOWN * 0.2)
        fit(right, config.frame_width - 1.5)
        note = Text("teller og nevner hver for seg", font_size=26, color=RED).next_to(wrong, RIGHT, 0.6)
        VGroup(wrong, note).set_x(0)
        with self.voiceover(
            "Den første feilen er den fristende: å derivere telleren og nevneren hver for seg. "
            f"{mark('wrong')}For x delt på x pluss én gir det én delt på én, altså én. "
            f"{mark('right')}Det er feil. Med brøkregelen får du én delt på x pluss én i andre."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeIn(note))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        # Test both on x²/x = x, where you know the answer.
        self.heading(4)
        rows = VGroup(
            MathTex(r"f(x) = \frac{x^2}{x} = x", font_size=46),
            MathTex(r"f'(x) = 1", font_size=46),
            MathTex(r"\frac{u'}{v'} = \frac{2x}{1} = 2x", font_size=46, color=RED),
            MathTex(r"\frac{u'v - uv'}{v^2} = \frac{2x \cdot x - x^2 \cdot 1}{x^2} = \frac{x^2}{x^2} = 1",
                    font_size=46, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        rows[2:].shift(DOWN * 0.3)  # the two rules apart from what we know
        rows.move_to(DOWN * 0.35)
        known = Text("det vet du", font_size=24, color=MUTED).next_to(rows[1], RIGHT, 0.5)
        with self.voiceover(
            "Er du usikker på en regel, kan du teste den på noe du vet svaret på. "
            f"{mark('f')}Ta x i andre delt på x. Det er bare x, {mark('d')}og den deriverte av x er én. "
            f"{mark('bad')}Deriverer du telleren og nevneren hver for seg, får du to x delt på én, altså to x. "
            "Det stemmer ikke. "
            f"{mark('good')}Brøkregelen gir to x ganger x, minus x i andre ganger én, alt delt på x i andre. "
            "Det er x i andre delt på x i andre, altså én. Akkurat riktig."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(rows[0]))
            self.wait_until_bookmark("d")
            self.play(Write(rows[1]), FadeIn(known))
            self.wait_until_bookmark("bad")
            self.play(Write(rows[2]))
            self.wait_until_bookmark("good")
            self.play(Write(rows[3]), run_time=2)
        self.clear()

        # Swapped terms: the sign flips, and the graph shows it.
        self.heading(4)
        task2 = MathTex(r"f(x) = \frac{x}{x + 1}", font_size=40, color=MUTED)
        wrong2 = MathTex(r"f'(x) = \frac{x \cdot 1 - 1 \cdot (x + 1)}{(x + 1)^2} = -\frac{1}{(x + 1)^2}",
                         font_size=40, color=RED)
        note2 = Text("byttet om leddene i telleren", font_size=24, color=RED)
        right2 = MathTex(r"f'(x) = \frac{1 \cdot (x + 1) - x \cdot 1}{(x + 1)^2} = \frac{1}{(x + 1)^2}",
                         font_size=40, color=GREEN)
        col = VGroup(task2, VGroup(wrong2, note2).arrange(DOWN, aligned_edge=LEFT, buff=0.15), right2)
        col.arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        fit(col, 6.4).move_to(LEFT * 3.4 + DOWN * 0.3)
        axes = Axes(
            x_range=[-1, 3, 1], y_range=[-2, 1.5, 1], x_length=5.0, y_length=5.0,
            axis_config={"color": AXIS},
            x_axis_config={"decimal_number_config": {"num_decimal_places": 0}},  # «1», not «1.0»
            y_axis_config={"decimal_number_config": {"num_decimal_places": 0}},
        ).move_to(RIGHT * 3.7 + DOWN * 0.4)
        axes.x_axis.add_numbers([1, 2, 3], font_size=22)
        axes.y_axis.add_numbers([-1, 1], font_size=22)
        graph = axes.plot(lambda x: x / (x + 1), x_range=[-0.6, 3], color=FG, stroke_width=5)
        f_label = MathTex(r"y = \frac{x}{x + 1}", font_size=32).move_to(axes.c2p(2.4, 1.2))  # clear of y = x
        point = Dot(axes.c2p(0, 0), radius=0.1, color=ACCENT)
        good = axes.plot(lambda x: x, x_range=[-1, 1.5], color=GREEN, stroke_width=5)
        bad = axes.plot(lambda x: -x, x_range=[-1, 2], color=RED, stroke_width=5)
        with self.voiceover(
            "Den andre feilen er å bytte om leddene i telleren. "
            f"{mark('wrong')}Starter du med u ganger v derivert, får du x ganger én, minus én ganger x pluss én. "
            "Det gir minus én delt på x pluss én i andre. Svaret får feil fortegn. "
            f"{mark('right')}Riktig rekkefølge gir pluss én delt på x pluss én i andre."
        ):
            self.play(FadeIn(task2))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2), run_time=2)
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)), FadeIn(note2))
            self.wait_until_bookmark("right")
            self.play(Write(right2), run_time=2)

        with self.voiceover(
            f"Grafen avslører feilen. {mark('graph')}f er voksende, så den deriverte må være positiv. "
            f"{mark('pt')}Se på punktet der x er null. "
            f"{mark('good')}Riktig svar gir stigningstall én, og den linja ligger langs grafen, som en tangent. "
            f"{mark('bad')}Det feile svaret gir minus én. Den linja heller feil vei."
        ):
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(graph), FadeIn(f_label), run_time=1.5)
            self.wait_until_bookmark("pt")
            self.play(GrowFromCenter(point))
            self.wait_until_bookmark("good")
            self.play(Create(good), Indicate(right2, color=GREEN, scale_factor=1.05))
            self.wait_until_bookmark("bad")
            self.play(Create(bad), Indicate(wrong2, color=RED, scale_factor=1.05))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2026 · Del 1 · Oppgave 1", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Deriver funksjonen h gitt ved", font_size=32),
            MathTex(r"h(x) = 3x^2 - 5 + \frac{3}{x - 2}", font_size=52),
        ).arrange(DOWN, buff=0.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2026. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}Deriver funksjonen h gitt ved h av x lik tre x i andre, minus fem, pluss tre delt på "
            "x minus to. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        top = MathTex(r"h(x) =", r"3x^2", r"-", r"5", r"+", r"\frac{3}{x - 2}", font_size=50)
        top.to_edge(UP, buff=1.05)
        easy = MathTex(r"(3x^2)' = 6x", r"\qquad (-5)' = 0", font_size=40)
        u_row, v_row = parts = self.factors(r"u = 3", r"u' = 0", r"v = x - 2", r"v' = 1", font_size=40)
        parts.arrange(RIGHT, buff=1.2)
        step = MathTex(r"\left(\frac{3}{x - 2}\right)' =", r"\frac{", r"0", r"\cdot (x - 2)", "-", r"3 \cdot", r"1",
                       "}{", r"(x - 2)^2", "}", r"= -\frac{3}{(x - 2)^2}", font_size=46)
        step[2].set_color(ACCENT)
        step[6].set_color(ACCENT)
        answer = MathTex(r"h'(x) = 6x - \frac{3}{(x - 2)^2}", font_size=54)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.22, corner_radius=0.08)
        VGroup(easy, parts, step, VGroup(answer_box, answer)).arrange(DOWN, buff=0.35).next_to(top, DOWN, 0.4)
        fit(step, config.frame_width - 1.5)

        def focus(*idx: int):
            self.play(*(top[j].animate.set_color(ACCENT if j in idx else FG) for j in range(1, 6)), run_time=0.4)

        with self.voiceover(
            f"Vi tar ett ledd om gangen. {mark('t1')}Tre x i andre blir seks x, {mark('t2')}og minus fem er et "
            "konstantledd, så det blir null. "
            f"{mark('t3')}Det siste leddet er en brøk med x i nevneren. Da bruker vi brøkregelen. "
            f"{mark('u')}Telleren er u lik tre. Det er en konstant, så u derivert er null. "
            f"{mark('v')}Nevneren er v lik x minus to, og v derivert er én."
        ):
            self.play(Write(top))
            self.wait_until_bookmark("t1")
            focus(1)
            self.play(Write(easy[0]))
            self.wait_until_bookmark("t2")
            focus(2, 3)
            self.play(Write(easy[1]))
            self.wait_until_bookmark("t3")
            focus(5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(u_row, shift=DOWN * 0.15))
            self.wait_until_bookmark("v")
            self.play(FadeIn(v_row, shift=DOWN * 0.15))

        with self.voiceover(
            f"{mark('s1')}Inn i regelen: null ganger x minus to, minus tre ganger én, alt delt på x minus to "
            f"i andre. {mark('s2')}Det første leddet blir null, så det står igjen minus tre delt på x minus to "
            f"i andre. {mark('ans')}Svaret er h derivert av x lik seks x, minus tre delt på x minus to i andre. "
            f"{mark('warn')}Pass på minustegnet. Det kommer fra minuset i brøkregelen, og det er lett å miste."
        ):
            self.wait_until_bookmark("s1")
            self.play(Write(step[:10]), run_time=2)
            self.wait_until_bookmark("s2")
            self.play(Write(step[10]))
            self.wait_until_bookmark("ans")
            focus()
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("warn")
            self.play(Circumscribe(step[10], color=ACCENT, fade_out=True), run_time=1.5)
        self.clear()

        # The KB's shortcut: a constant numerator can go up as a power.
        self.heading(5)
        head = Text("Når telleren er et tall", font_size=30, color=MUTED)
        rewrite = MathTex(r"\frac{3}{x - 2} = 3(x - 2)^{-1}", font_size=50)
        power = MathTex(r"\left(3(x - 2)^{-1}\right)' = 3 \cdot (-1)(x - 2)^{-2}", r"\cdot 1",
                        r"= \; -\frac{3}{(x - 2)^2}", font_size=50)  # \; keeps the box off =
        power[1].set_color(ACCENT)
        VGroup(head, rewrite, power).arrange(DOWN, buff=0.6).move_to(DOWN * 0.2)
        fit(power, config.frame_width - 1.5)
        same = SurroundingRectangle(power[2][1:], color=ACCENT, buff=0.12, corner_radius=0.08)
        tip = Text("Står det x både i telleren og i nevneren, trenger du brøkregelen", font_size=26, color=MUTED)
        fit(tip, config.frame_width - 1.5).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Et tips til slutt. Når telleren bare er et tall, kan du også skrive brøken som en potens: "
            f"{mark('rw')}tre ganger x minus to, opphøyd i minus én. "
            f"{mark('d')}Potensregelen og kjerneregelen gir tre ganger minus én ganger x minus to opphøyd i "
            f"minus to, ganger den indre deriverte, én. {mark('same')}Det er det samme svaret. "
            f"{mark('tip')}Velg den metoden du er tryggest på. Men står det x både i telleren og i nevneren, "
            "trenger du brøkregelen."
        ):
            self.play(FadeIn(head))
            self.wait_until_bookmark("rw")
            self.play(Write(rewrite))
            self.wait_until_bookmark("d")
            self.play(Write(power), run_time=2.5)
            self.wait_until_bookmark("same")
            self.play(Create(same))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip, shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = rule_tex(64).shift(UP * 1.4)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Finn telleren u og nevneren v, og deriver hver av dem", font_size=28),
            Text("2. Sett inn: u'v minus uv' over streken, v² under", font_size=28),
            Text("3. Start med u', og la nevneren stå i andre", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.5)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: når én funksjon er delt på en annen, finner du telleren u og nevneren v, "
            "og deriverer hver av dem. Sett inn i regelen: u derivert ganger v, minus u ganger v derivert, "
            "delt på v i andre. Start alltid med u derivert, ellers får du feil fortegn. Og la nevneren stå "
            f"i andre. {mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på "
            "Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
