"""Vekstfaktor ved økning · Matematikk 1P · Prosent og vekstfaktor.

Content: server/knowledge_base/1p/prosent/vekstfaktor.md, rule «Vekstfaktor ved økning».
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 1, oppgave 6, Utdanningsdirektoratet, PDF page 14
(bokmål). The KB cites oppgave 7 (page 15), but that one is a pure decrease (20 % and 6 % verdifall);
oppgave 6 starts with a 10 % increase and tests the «don't add the percentages» mistake.
The solutions are our own. Every number was checked: 200 kr up 25 % is 250 (V = 1,25); 200 · 0,25 = 50;
4 % gives 1,04 and 30 000 · 1,04 = 31 200 (4 % of 30 000 = 1 200), while 30 000 · 1,4 = 42 000;
200 · 1,25 · 1,20 = 300, not 200 · 1,45 = 290; 100 · 1,10 = 110, 10 % of 110 = 11, 110 − 11 = 99,
1,10 · 0,90 = 0,99; 150 % gives 2,5.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1p/vekstfaktor/vekstfaktor_ved_okning.py VekstfaktorVedOkning
With voice:            uv run manim -ql scenes/1p/vekstfaktor/vekstfaktor_ved_okning.py VekstfaktorVedOkning
Final:                 uv run manim -qh scenes/1p/vekstfaktor/vekstfaktor_ved_okning.py VekstfaktorVedOkning
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"V = 1 + \frac{p}{100}"
TOPIC_URL = "enkellaering.no/pensum/1p/prosent/vekstfaktor"
AGENDA = [
    "Hva er vekstfaktor?",
    "Fra prosent til vekstfaktor",
    "Et eksempel med lønn",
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


def block(height: float, width: float, increase: bool = False) -> Rectangle:
    """One piece of a price bar: grey for the old value, yellow for an increase."""
    return Rectangle(
        width=width, height=height, stroke_width=3,
        stroke_color=ACCENT if increase else AXIS, fill_color=FILL if increase else LINE, fill_opacity=1,
    )


def price_bar(kr: float, unit: float, x: float, base_y: float, width: float = 1.5) -> Rectangle:
    """A bar standing on y = base_y, kr · unit tall."""
    return block(kr * unit, width).move_to([x, base_y + kr * unit / 2, 0])


def price_tag(text: str) -> VGroup:
    """A price label that looks like a shop tag: a rounded card with a hole."""
    label = Text(text, font_size=40)
    card = RoundedRectangle(width=label.width + 0.66, height=label.height + 0.36, corner_radius=0.12,
                            color=ACCENT, fill_color=BG, fill_opacity=1)
    card.move_to(label).shift(LEFT * 0.15)  # room on the left for the hole
    hole = Circle(radius=0.07, color=ACCENT, stroke_width=3).move_to(card.get_left() + RIGHT * 0.2)
    return VGroup(card, hole, label)


class VekstfaktorVedOkning(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.percent_to_factor()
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

    # --- intro: a price that goes up, then the agenda ----------------------------------------

    def intro(self):
        unit, x, base_y = 0.013, -3.6, -1.9
        ground = Line([x - 1.6, base_y, 0], [x + 1.6, base_y, 0], color=AXIS, stroke_width=3)
        bar = price_bar(200, unit, x, base_y)
        tag = price_tag("200 kr").next_to(bar, UP, 0.3)

        title = VGroup(
            Text("Vekstfaktor", font_size=76, weight=BOLD),
            Text("ved økning", font_size=50, weight=BOLD, color=ACCENT),
        ).arrange(DOWN, buff=0.2)
        sub = Text("Matematikk 1P · Prosent og vekstfaktor", font_size=26, color=MUTED)
        formula = MathTex(RULE, font_size=56)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        fit(right, 6.4)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(ground, bar, tag, right, brand)

        piece = block(50 * unit, bar.width, increase=True).next_to(bar, UP, 0)
        pct = Text("+25 %", font_size=34, color=ACCENT).next_to(piece, RIGHT, 0.25)
        new_tag = price_tag("250 kr").next_to(piece, UP, 0.3)
        long_way = fit(MathTex(r"25\,\% \text{ av } 200 = 50", r"\qquad 200 + 50 = 250", font_size=40), 6.4)
        long_way.next_to(ground, DOWN, 0.5)
        short_way = MathTex(r"200 \cdot 1{,}25 = 250", font_size=52).move_to(long_way)
        factor_box = SurroundingRectangle(short_way[0][4:8], color=ACCENT, buff=0.08, corner_radius=0.05)
        with self.voiceover(
            "En jakke koster to hundre kroner. "
            f"{mark('up')}Så går prisen opp tjuefem prosent. Hva koster den nå? "
            f"{mark('long')}Du kan finne tjuefem prosent av to hundre, som er femti, og legge det til. "
            f"{mark('short')}Men det går raskere med ett eneste gangestykke: to hundre ganger én komma to fem er "
            f"to hundre og femti. {mark('v')}Tallet én komma to fem heter vekstfaktoren, og i denne videoen "
            "lærer du å finne den."
        ):
            self.play(Indicate(tag, color=ACCENT, scale_factor=1.08), run_time=1.2)
            self.wait_until_bookmark("up")
            self.play(GrowFromEdge(piece, DOWN), Transform(tag, new_tag), run_time=1.5)
            self.play(FadeIn(pct, shift=LEFT * 0.2), run_time=0.6)
            self.wait_until_bookmark("long")
            self.play(Write(long_way), run_time=2)
            self.wait_until_bookmark("short")
            self.play(ReplacementTransform(long_way, short_way), run_time=1.2)
            self.wait_until_bookmark("v")
            self.play(Create(factor_box), Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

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
            f"I denne videoen ser vi først {mark('r1')}hva en vekstfaktor er, "
            f"{mark('r2')}og hvordan du gjør om en prosent til en vekstfaktor. {mark('r3')}Så regner vi et eksempel "
            f"med lønn. {mark('r4')}Vi ser på de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(ground, bar, piece, tag, pct, short_way, factor_box, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er vekstfaktor --------------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        unit, x, base_y = 0.016, -4.2, -2.6
        ground = Line([x - 1.5, base_y, 0], [x + 1.5, base_y, 0], color=AXIS, stroke_width=3)
        bar = price_bar(200, unit, x, base_y, width=1.7)
        inside = VGroup(Text("100 %", font_size=40), Text("200 kr", font_size=26, color=MUTED)).arrange(DOWN, buff=0.15)
        inside.move_to(bar)
        piece = block(50 * unit, bar.width, increase=True).next_to(bar, UP, 0)
        piece_label = Text("25 %", font_size=30).move_to(piece)
        whole = VGroup(bar, piece)
        brace = Brace(whole, RIGHT, buff=0.2, color=AXIS)
        total = Text("125 %", font_size=40, color=ACCENT).next_to(brace, RIGHT, 0.2)

        with self.voiceover(
            "Vi tar jakka en gang til. "
            f"{mark('old')}Den gamle prisen er hele prisen, altså hundre prosent. "
            f"{mark('up')}Så legger vi tjuefem prosent oppå. "
            f"{mark('total')}Da koster jakka hundre og tjuefem prosent av den gamle prisen."
        ):
            self.play(Create(ground), run_time=0.5)
            self.wait_until_bookmark("old")
            self.play(GrowFromEdge(bar, DOWN), run_time=1)
            self.play(FadeIn(inside))
            self.wait_until_bookmark("up")
            self.play(GrowFromEdge(piece, DOWN), FadeIn(piece_label), run_time=1)
            self.wait_until_bookmark("total")
            self.play(GrowFromCenter(brace), FadeIn(total, shift=LEFT * 0.2))

        frac = MathTex(r"125\,\%", "=", r"\frac{125}{100}", "=", r"1{,}25", font_size=60).move_to(RIGHT * 2.6 + UP * 1.0)
        dec_box = SurroundingRectangle(frac[4], color=ACCENT, buff=0.15, corner_radius=0.08)
        name = Text("vekstfaktoren", font_size=30, color=ACCENT).next_to(dec_box, DOWN, 0.25)
        use = MathTex(r"200 \cdot 1{,}25 = 250", font_size=56).move_to(RIGHT * 2.6 + DOWN * 1.4)
        with self.voiceover(
            f"{mark('frac')}Hundre og tjuefem prosent er hundre og tjuefem hundredeler. "
            f"{mark('dec')}Som desimaltall: én komma to fem. "
            f"{mark('name')}Det er vekstfaktoren, tallet du ganger den gamle prisen med. "
            f"{mark('use')}To hundre ganger én komma to fem gir to hundre og femti."
        ):
            self.wait_until_bookmark("frac")
            self.play(Write(frac[0:3]), run_time=1.2)
            self.wait_until_bookmark("dec")
            self.play(Write(frac[3:]), run_time=0.8)
            self.wait_until_bookmark("name")
            self.play(Create(dec_box), FadeIn(name, shift=UP * 0.15))
            self.wait_until_bookmark("use")
            self.play(Write(use))
        self.clear()

        self.heading(1)
        f = MathTex("V", "=", "1", "+", r"\frac{p}{100}", font_size=110).shift(UP * 0.9)
        one_label = Text("den gamle verdien, 100 %", font_size=26, color=ACCENT).next_to(f[2], UP, 0.45)
        p_label = Text("p er prosenten", font_size=26, color=ACCENT).next_to(f[4], DOWN, 0.3)
        with self.voiceover(
            f"Som formel: {mark('f')}vekstfaktoren er én pluss p delt på hundre. "
            f"{mark('one')}Eneren er den gamle verdien, alle hundre prosentene. "
            f"{mark('p')}p er prosenten det øker med. Delt på hundre blir den et desimaltall, "
            "som du legger til eneren."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(f), run_time=2)
            self.wait_until_bookmark("one")
            self.play(f[2].animate.set_color(ACCENT), FadeIn(one_label, shift=DOWN * 0.15), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(f[4].animate.set_color(ACCENT), FadeIn(p_label, shift=UP * 0.15), run_time=0.6)

        ex = MathTex(r"p = 25: \quad V = 1 + \frac{25}{100} = 1 + 0{,}25 = 1{,}25", font_size=48)
        ex.next_to(p_label, DOWN, 0.5).set_x(0)
        bigger = Text("Ved økning er V alltid større enn 1", font_size=30).next_to(ex, DOWN, 0.5)
        uses = Text("prisøkning  ·  lønnsøkning  ·  rente i banken", font_size=26, color=MUTED).next_to(bigger, DOWN, 0.3)
        with self.voiceover(
            f"{mark('ex')}Med tjuefem prosent får du én pluss null komma to fem, altså én komma to fem. "
            f"{mark('gt')}Ved økning er vekstfaktoren alltid større enn én, for den nye verdien skal jo bli større. "
            f"{mark('use')}Du bruker den når prisen stiger, når lønna øker, og når du får rente i banken."
        ):
            self.wait_until_bookmark("ex")
            self.play(Write(ex), run_time=2)
            self.wait_until_bookmark("gt")
            self.play(FadeIn(bigger, shift=UP * 0.15))
            self.wait_until_bookmark("use")
            self.play(FadeIn(uses))
        self.clear()

    # --- 2 · fra prosent til vekstfaktor ---------------------------------------------------------

    def percent_to_factor(self):
        self.section(2)
        head = VGroup(
            Text("Økning", font_size=28, color=MUTED).move_to([-2.4, 2.2, 0]),
            Text("Vekstfaktor", font_size=28, color=MUTED),
        )
        head[1].move_to([0.2, 2.2, 0]).align_to([0.0, 0, 0], LEFT)
        data = (
            (r"25\,\%", r"1 + 0{,}25 = ", r"1{,}", "25"),
            (r"10\,\%", r"1 + 0{,}10 = ", r"1{,}", "10"),
            (r"4\,\%", r"1 + 0{,}04 = ", r"1{,}", "04"),
            (r"150\,\%", r"1 + 1{,}5 = ", r"2{,}5", ""),
        )
        rows = []
        for i, (pct, sum_, whole, digits) in enumerate(data):
            y = 1.2 - 1.05 * i
            p = MathTex(pct, font_size=52).move_to([-2.4, y, 0])
            arrow = MathTex(r"\longrightarrow", font_size=52, color=AXIS).move_to([-1.0, y, 0])
            parts = [sum_, whole] + ([digits] if digits else [])
            v = MathTex(*parts, font_size=52)
            v.next_to([0.0, y, 0], RIGHT, 0)
            rows.append(VGroup(p, arrow, v))
        tip = Text("Under 100 %: prosenten står på de to plassene etter komma", font_size=26, color=MUTED)
        tip.next_to(rows[3], DOWN, 0.6).set_x(0)

        with self.voiceover(
            f"La oss øve på å gjøre om. {mark('r1')}Tjuefem prosent gir én komma to fem. "
            f"{mark('r2')}Ti prosent er null komma én null, så vekstfaktoren blir én komma én null. "
            f"{mark('r3')}Fire prosent er lurere. Fire hundredeler er null komma null fire, med en null "
            "foran firetallet. Vekstfaktoren blir én komma null fire."
        ):
            self.play(FadeIn(head))
            for key, row in zip(("r1", "r2", "r3"), rows):
                self.wait_until_bookmark(key)
                self.play(FadeIn(row[0], shift=RIGHT * 0.15), GrowFromEdge(row[1], LEFT), run_time=0.5)
                self.play(Write(row[2]), run_time=1)
            self.play(Circumscribe(rows[2][2][0][4:6], color=ACCENT), run_time=1)

        with self.voiceover(
            f"{mark('pattern')}Ser du mønsteret? Prosenten står på de to plassene etter kommaet. "
            f"{mark('r4')}Og prosenten kan godt være over hundre. Hundre og femti prosent gir to komma fem. "
            "Da blir den nye verdien to og en halv gang så stor."
        ):
            self.wait_until_bookmark("pattern")
            self.play(
                *(row[0].animate.set_color(ACCENT) for row in rows[:3]),
                *(row[2][2].animate.set_color(ACCENT) for row in rows[:3]),
                FadeIn(tip),
                run_time=1,
            )
            self.wait_until_bookmark("r4")
            self.play(FadeIn(rows[3][0], shift=RIGHT * 0.15), GrowFromEdge(rows[3][1], LEFT), run_time=0.5)
            self.play(Write(rows[3][2]), run_time=1)
        self.clear()

    # --- 3 · eksempel med lønn ------------------------------------------------------------------

    def example(self):
        self.section(3)
        task = VGroup(
            Text("Du tjener 30 000 kr i måneden. Lønna øker med 4 %.", font_size=32),
            Text("Hva blir den nye månedslønna?", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(UP, buff=1.3).set_x(0)
        step1 = MathTex(r"V = 1 + \frac{4}{100} = 1{,}04", font_size=52)
        step2 = MathTex(r"\text{ny lønn} = 30\,000 \cdot 1{,}04 = 31\,200", font_size=52)
        steps = VGroup(step1, step2).arrange(DOWN, buff=0.55, aligned_edge=LEFT).next_to(task, DOWN, 0.6).set_x(0)
        answer_box = SurroundingRectangle(step2, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            "Nå et eksempel med lønn. Du tjener tretti tusen kroner i måneden og får fire prosent lønnsøkning. "
            f"{mark('v')}Vekstfaktoren er én pluss fire hundredeler, altså én komma null fire. "
            f"{mark('calc')}Så ganger vi den gamle lønna med den. Tretti tusen ganger én komma null fire er "
            "trettien tusen to hundre kroner."
        ):
            self.play(FadeIn(task), run_time=1)
            self.wait_until_bookmark("v")
            self.play(Write(step1), run_time=1.6)
            self.wait_until_bookmark("calc")
            self.play(Write(step2), run_time=1.8)
            self.play(Create(answer_box))

        check = VGroup(
            Text("Sjekk, den lange veien:", font_size=28, color=MUTED),
            MathTex(r"4\,\% \text{ av } 30\,000 = 1\,200", font_size=42, color=MUTED),
            MathTex(r"30\,000 + 1\,200 = 31\,200", font_size=42, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(steps, DOWN, 0.7).align_to(steps, LEFT)
        with self.voiceover(
            f"{mark('check')}Vil du sjekke, kan du gå den lange veien. Fire prosent av tretti tusen er tusen "
            "to hundre, og legger du det til, får du trettien tusen to hundre. Samme svar. "
            f"{mark('why')}Men vekstfaktoren gjør alt i ett gangestykke."
        ):
            self.wait_until_bookmark("check")
            self.play(FadeIn(check[0]))
            self.play(Write(check[1]), run_time=1.2)
            self.play(Write(check[2]), run_time=1.2)
            self.wait_until_bookmark("why")
            self.play(Indicate(step2, color=ACCENT, scale_factor=1.05), run_time=1.2)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        given = Text("200 kr øker med 25 %", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        wrong = MathTex(r"200 \cdot 0{,}25 = 50", font_size=64, color=RED)
        right = MathTex(r"200 \cdot 1{,}25 = 250", font_size=64, color=GREEN)
        VGroup(wrong, right).arrange(DOWN, buff=1.0).shift(DOWN * 0.1)
        only = Text("bare økningen", font_size=28, color=RED).next_to(wrong, RIGHT, 0.5)
        tip = Text("Ved økning skal V være større enn 1", font_size=30, color=MUTED).next_to(right, DOWN, 0.7)
        with self.voiceover(
            "Den vanligste feilen er å gange med null komma to fem i stedet for én komma to fem. "
            f"{mark('wrong')}Da får du femti kroner, men det er bare økningen. Jakka kan jo ikke bli billigere "
            f"av at prisen går opp. {mark('right')}Husk eneren: to hundre ganger én komma to fem er to hundre og "
            f"femti. {mark('tip')}En rask sjekk: ved økning er vekstfaktoren alltid større enn én."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(FadeIn(only, shift=LEFT * 0.2), Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        wrong = VGroup(
            MathTex(r"4\,\% \;\longrightarrow\; 1{,}4", font_size=56, color=RED),
            MathTex(r"30\,000 \cdot 1{,}4 = 42\,000", font_size=48, color=RED),
        ).arrange(DOWN, buff=0.3)
        means = Text("1,4 betyr en økning på 40 %", font_size=28, color=RED)
        right = VGroup(
            MathTex(r"4\,\% \;\longrightarrow\; 1{,}04", font_size=56, color=GREEN),
            MathTex(r"30\,000 \cdot 1{,}04 = 31\,200", font_size=48, color=GREEN),
        ).arrange(DOWN, buff=0.3)
        VGroup(wrong, right).arrange(RIGHT, buff=2.0).shift(UP * 0.3)
        means.next_to(wrong, DOWN, 0.5)
        zero = Text("Husk nullen: 4 % = 0,04", font_size=28, color=MUTED).next_to(right, DOWN, 0.5)
        given = Text("Lønna på 30 000 kr øker med 4 %", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        with self.voiceover(
            f"Den andre feilen er å glemme nullen. {mark('wrong')}Fire prosent er ikke én komma fire. "
            f"{mark('means')}Én komma fire betyr førti prosent økning. Med lønna fra eksemplet ville du fått "
            "førtito tusen kroner. Det er nok for godt til å være sant. "
            f"{mark('right')}Fire prosent gir én komma null fire, og trettien tusen to hundre kroner."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.8)
            self.wait_until_bookmark("means")
            self.play(FadeIn(means), Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.8)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.2)), FadeIn(zero))
        self.clear()

        self.heading(4)
        given = Text("200 kr blir først 25 % dyrere, så 20 % dyrere", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        wrong = VGroup(
            Text("Feil", font_size=30, color=RED),
            MathTex(r"25\,\% + 20\,\% = 45\,\%", font_size=46, color=RED),
            MathTex(r"200 \cdot 1{,}45 = 290", font_size=46, color=RED),
        ).arrange(DOWN, buff=0.4).move_to(LEFT * 3.5 + UP * 0.3)
        right = VGroup(
            Text("Riktig", font_size=30, color=GREEN),
            MathTex(r"200 \cdot 1{,}25 = 250", font_size=46),
            MathTex(r"250 \cdot 1{,}20 = 300", font_size=46),
        ).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.5 + UP * 0.3)
        right[1][0][4:8].set_color(ACCENT)
        right[2][0][4:8].set_color(ACCENT)
        both = MathTex(r"200 \cdot 1{,}25 \cdot 1{,}20 = 300", font_size=46, color=GREEN).next_to(right, DOWN, 0.5)
        note = Text("Den andre økningen regnes av 250, ikke av 200", font_size=28, color=MUTED).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Den tredje feilen skjer når det kommer flere endringer. Jakka blir først tjuefem prosent dyrere, "
            f"og så tjue prosent dyrere. {mark('wrong')}Mange legger sammen og får førtifem prosent, altså to hundre "
            f"og nitti kroner. {mark('cross')}Men det er feil."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong[0]), Write(wrong[1]), run_time=1.2)
            self.play(Write(wrong[2]), run_time=1)
            self.wait_until_bookmark("cross")
            self.play(Create(Cross(wrong[1:], stroke_color=RED, stroke_width=5)))

        with self.voiceover(
            f"{mark('s1')}Etter den første økningen koster jakka to hundre og femti. {mark('s2')}Den andre økningen "
            "er tjue prosent av to hundre og femti, ikke av to hundre. Da blir prisen tre hundre. "
            f"{mark('all')}Så gang vekstfaktorene etter hverandre, og ikke legg sammen prosentene."
        ):
            self.wait_until_bookmark("s1")
            self.play(FadeIn(right[0]), Write(right[1]), run_time=1.2)
            self.wait_until_bookmark("s2")
            self.play(Write(right[2]), FadeIn(note))
            self.wait_until_bookmark("all")
            self.play(Write(both))
            self.play(Create(SurroundingRectangle(both, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 1 · Oppgave 6", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Prisen for en vare settes opp med 10 %.", font_size=32),
            Text("Litt senere settes prisen ned igjen med 10 %.", font_size=32),
            Text("Koster varen nå mer enn, mindre enn eller det samme som den gjorde", font_size=32),
            Text("før de to prisendringene? Husk å begrunne svaret.", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        task[2].shift(DOWN * 0.3)
        task[3].shift(DOWN * 0.3)
        fit(task, config.frame_width - 2.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. "
            f"{mark('task')}Prisen for en vare settes opp med ti prosent. Litt senere settes prisen ned igjen med "
            "ti prosent. Koster varen nå mer enn, mindre enn eller det samme som den gjorde før de to "
            f"prisendringene? Husk å begrunne svaret. {mark('pause')}Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
        self.wait(1)
        self.clear()

        self.heading(5)
        unit, base_y, w = 0.04, -2.6, 1.25
        xs = (-5.4, -3.6, -1.8)
        ground = Line([-6.3, base_y, 0], [-0.9, base_y, 0], color=AXIS, stroke_width=3)
        before = price_bar(100, unit, xs[0], base_y, w)
        mid = price_bar(100, unit, xs[1], base_y, w)
        ten = block(10 * unit, w, increase=True).next_to(mid, UP, 0)
        after = price_bar(99, unit, xs[2], base_y, w)
        gone = DashedVMobject(
            Rectangle(width=w, height=11 * unit, stroke_color=AXIS, stroke_width=3), num_dashes=24
        ).next_to(after, UP, 0)
        level = DashedLine([-6.2, base_y + 100 * unit, 0], [-1.0, base_y + 100 * unit, 0], color=ACCENT,
                           dash_length=0.12, stroke_width=3)
        prices = VGroup(*(Text(t, font_size=28).next_to([x, base_y, 0], DOWN, 0.2) for x, t in zip(xs, ("100 kr", "110 kr", "99 kr"))))
        steps = VGroup(
            *(Text(t, font_size=22, color=MUTED).next_to(p, DOWN, 0.12) for p, t in zip(prices, ("før", "+10 %", "−10 %")))
        )
        plus = Text("+10 kr", font_size=24, color=ACCENT).next_to(ten, UP, 0.15)
        minus = Text("−11 kr", font_size=24, color=MUTED).next_to(gone, UP, 0.15)

        calc = VGroup(
            MathTex(r"100 \cdot 1{,}10 = 110", font_size=48),
            MathTex(r"10\,\% \text{ av } 110 = 11", font_size=48),
            MathTex(r"110 - 11 = 99", font_size=48),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 3.4 + UP * 0.9)
        answer = Text("99 kr er mindre enn 100 kr", font_size=32).next_to(calc, DOWN, 0.8)
        guess = VGroup(
            MathTex(r"+10\,\% - 10\,\% = 0\,\%", font_size=52, color=RED),
            Text("«det samme»?", font_size=32, color=RED),
        ).arrange(DOWN, buff=0.3).move_to(LEFT * 3.4 + DOWN * 0.2)
        guess_cross = Cross(guess, stroke_color=RED, stroke_width=5)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)

        with self.voiceover(
            f"Mange svarer «det samme», fordi pluss ti og minus ti blir null. {mark('but')}Men husk feilen vi "
            "nettopp så. "
            f"{mark('pick')}Oppgaven gir ingen pris, så vi velger hundre kroner. Det er lett å regne med. "
            f"{mark('up')}Opp ti prosent: hundre ganger én komma én null er hundre og ti."
        ):
            self.play(Write(guess), run_time=1.5)
            self.wait_until_bookmark("but")
            self.play(Create(guess_cross))
            self.wait_until_bookmark("pick")
            self.play(FadeOut(guess, guess_cross), run_time=0.5)
            self.play(Create(ground), GrowFromEdge(before, DOWN), FadeIn(prices[0], steps[0]), run_time=1.2)
            self.play(Create(level))
            self.wait_until_bookmark("up")
            self.play(GrowFromEdge(mid, DOWN), FadeIn(steps[1]), run_time=0.8)
            self.play(GrowFromEdge(ten, DOWN), FadeIn(plus), FadeIn(prices[1]), Write(calc[0]), run_time=1.5)

        with self.voiceover(
            f"{mark('down')}Så ned ti prosent. Men nå er det ti prosent av hundre og ti, og det er elleve kroner. "
            f"{mark('result')}Hundre og ti minus elleve er nittini kroner. {mark('cmp')}Varen koster altså mindre "
            "enn før. Én krone mindre."
        ):
            self.wait_until_bookmark("down")
            self.play(Write(calc[1]), run_time=1.2)
            self.play(GrowFromEdge(after, DOWN), FadeIn(steps[2]), Create(gone), FadeIn(minus), run_time=1.2)
            self.wait_until_bookmark("result")
            self.play(Write(calc[2]), FadeIn(prices[2]), run_time=1.2)
            self.wait_until_bookmark("cmp")
            self.play(Write(answer), Create(answer_box))
            self.play(Indicate(prices[2], color=ACCENT), run_time=1)
        self.clear()

        self.heading(5)
        compare = VGroup(
            MathTex(r"\text{Opp: } 10\,\% \text{ av } 100 = 10", font_size=46),
            MathTex(r"\text{Ned: } 10\,\% \text{ av } 110 = 11", font_size=46),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(UP, buff=1.4)
        product = MathTex(r"1{,}10 \cdot 0{,}90 = 0{,}99", font_size=56).next_to(compare, DOWN, 0.7)
        share = Text("99 % av prisen, uansett startpris", font_size=28, color=MUTED).next_to(product, DOWN, 0.3)
        reason = VGroup(
            Text("Svar: Varen koster mindre enn før.", font_size=32, weight=BOLD),
            Text("Nedgangen regnes av en høyere pris, så den blir", font_size=30),
            Text("større enn økningen: 11 kr mot 10 kr.", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        reason_box = SurroundingRectangle(reason, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL,
                                          fill_opacity=0.25)
        VGroup(reason_box, reason).next_to(share, DOWN, 0.6)
        with self.voiceover(
            f"Hvorfor blir det sånn? {mark('up')}Økningen er ti prosent av hundre. {mark('down')}Nedgangen er ti "
            "prosent av hundre og ti, og det er mer. "
            f"{mark('any')}Det gjelder uansett pris. Ned ti prosent betyr at du betaler nitti prosent, null komma "
            "ni null. Én komma én null ganger null komma ni null er null komma ni ni. "
            f"{mark('share')}Varen koster nittini prosent av prisen den startet med."
        ):
            self.wait_until_bookmark("up")
            self.play(Write(compare[0]), run_time=1.2)
            self.wait_until_bookmark("down")
            self.play(Write(compare[1]), run_time=1.2)
            self.wait_until_bookmark("any")
            self.play(Write(product), run_time=1.8)
            self.wait_until_bookmark("share")
            self.play(FadeIn(share))

        with self.voiceover(
            f"{mark('ans')}Svaret er altså: varen koster mindre enn før, fordi nedgangen regnes av en høyere pris. "
            "Skriv med den begrunnelsen. Det er den som gir poenget."
        ):
            self.wait_until_bookmark("ans")
            self.play(FadeIn(reason_box), Write(reason), run_time=2.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(RULE, font_size=72).shift(UP * 1.4)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Gjør om prosenten: 25 % gir 1,25, og 4 % gir 1,04", font_size=28),
            Text("2. Ny verdi = gammel verdi · vekstfaktor", font_size=28),
            Text("3. Ved økning er vekstfaktoren større enn 1", font_size=28),
            Text("4. Flere endringer: gang vekstfaktorene, ikke legg sammen prosentene", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: øker noe med p prosent, er vekstfaktoren én pluss p delt på hundre. "
            "Tjuefem prosent gir én komma to fem, og fire prosent gir én komma null fire. "
            "Gang den gamle verdien med vekstfaktoren, så får du den nye. Og kommer det flere endringer, ganger du "
            "vekstfaktorene. Du legger ikke sammen prosentene. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
