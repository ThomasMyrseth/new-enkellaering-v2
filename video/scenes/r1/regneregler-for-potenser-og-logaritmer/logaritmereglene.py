"""Logaritmereglene · Matematikk R1 · Potenser og logaritmer · Regneregler for potenser og logaritmer.

Content: server/knowledge_base/r1/potenser-og-logaritmer/regneregler-for-potenser-og-logaritmer.md, rule
«Logaritmereglene», with the topic's key points on ln and the common mistakes.
Exam task: Eksamen R1 vår 2026 (REA3056, LK20), del 1, oppgave 3b, Utdanningsdirektoratet, PDF page 13
(bokmål).
The solutions are our own. Every step on screen was checked with sympy: lg 100 = 2, lg 1000 = 3,
lg 10 = 1, lg 1 = 0; 100 · 1000 = 10² · 10³ = 10⁵ and lg(100 · 1000) = 5 = lg 100 + lg 1000; the three
rules for a, b > 0; lg 20 + lg 5 = lg 100 = 2; lg 3000 − lg 3 = lg 1000 = 3; lg 8 = 3 lg 2;
2 lg 5 + lg 4 = lg 25 + lg 4 = lg 100 = 2; ln 8 = 3 ln 2; ln 12 − ln 3 = ln 4 = 2 ln 2; ln e⁵ = 5;
lg(10 · 100) = 1 + 2 = 3 while lg 10 · lg 100 = 2; lg 20 ≈ 1,30 while lg 10 + lg 10 = 2 = lg 100;
lg 10² = 2 while (lg 10)² = 1; the exam's lg(ab) − lg(a/b) + lg(100b³) line by line to 5 lg b + 2
(and 3 lg b + 2 when the sign is not flipped).

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

S=scenes/r1/regneregler-for-potenser-og-logaritmer/logaritmereglene.py
Draft (silent, free):  DRAFT=1 uv run manim -ql $S Logaritmereglene
With voice:            ./render.sh $S Logaritmereglene
Final:                 ./render.sh $S Logaritmereglene final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The three rules, each split as left side, «=», right side.
RULES = [
    (r"\lg(a \cdot b)", r"\lg a + \lg b"),
    (r"\lg \frac{a}{b}", r"\lg a - \lg b"),
    (r"\lg a^p", r"p \lg a"),
]
RULE_NAMES = ["produkt blir sum", "brøk blir differanse", "eksponent blir faktor"]
TOPIC_URL = "enkellaering.no/pensum/r1/potenser-og-logaritmer/regneregler-for-potenser-og-logaritmer"
AGENDA = [
    "Hva sier reglene?",
    "Eksempler med lg",
    "Samme regler for ln",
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


def align_eq(rows: VGroup, index: int = 1) -> VGroup:
    """Line the rows up on their «=» (part `index` of each MathTex)."""
    for row in rows[1:]:
        row.shift(RIGHT * (rows[0][index].get_x() - row[index].get_x()))
    return rows


def rules(font_size: float, buff: float) -> VGroup:
    rows = VGroup(*(MathTex(lhs, "=", rhs, font_size=font_size) for lhs, rhs in RULES))
    return align_eq(rows.arrange(DOWN, buff=buff))


class Logaritmereglene(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.lg_examples()
        self.ln_examples()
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

    # --- intro: lg 20 + lg 5 without a calculator, then the agenda --------------------------

    def intro(self):
        hook = MathTex(r"\lg 20 + \lg 5", font_size=68)
        step = MathTex(r"= \lg(20 \cdot 5)", font_size=56, color=MUTED)
        done = MathTex(r"= \lg 100 =", r"\;2", font_size=56)
        left = VGroup(hook, step, done).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(LEFT * 3.8 + DOWN * 0.2)
        question = Text("uten kalkulator?", font_size=28, color=MUTED).next_to(hook, UP, 0.45, LEFT)
        box = SurroundingRectangle(done[1], color=ACCENT, buff=0.12, corner_radius=0.08)

        title = fit(Text("Logaritmereglene", font_size=72, weight=BOLD), 6.2)
        sub = fit(Text("Matematikk R1 · Potenser og logaritmer", font_size=26, color=MUTED), 6.2)
        card_rules = rules(40, 0.3)
        card = SurroundingRectangle(card_rules, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, card_rules)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.5 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(hook, question, right, brand)

        with self.voiceover(
            "Hva er logaritmen til tjue pluss logaritmen til fem? Uten kalkulator ser det vanskelig ut, "
            "for ingen av dem er et pent tall. "
            f"{mark('rule')}Men med logaritmereglene kan du slå dem sammen til én logaritme: logaritmen til "
            f"tjue ganger fem. {mark('ans')}Det er logaritmen til hundre, og den er bare to."
        ):
            self.play(Indicate(hook, color=ACCENT, scale_factor=1.05), run_time=1.2)
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), Write(step), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(Write(done), run_time=1.2)
            self.play(Create(box))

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
            f"I denne videoen ser vi først {mark('r1')}hva de tre reglene sier. "
            f"{mark('r2')}Så regner vi eksempler med logaritmen med grunntall ti, {mark('r3')}og ser at reglene "
            f"også gjelder for den naturlige logaritmen. {mark('r4')}Vi ser på feilene som koster flest poeng, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(left, question, box, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier reglene ---------------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        top = Text("En logaritme er en eksponent", font_size=32).move_to(UP * 2.2)
        facts = [
            (r"\lg 100 = 2", r"10^2 = 100"),
            (r"\lg 1000 = 3", r"10^3 = 1000"),
            (r"\lg 10 = 1", r"10^1 = 10"),
            (r"\lg 1 = 0", r"10^0 = 1"),
        ]
        rows = VGroup()
        for (lhs, rhs), y in zip(facts, (1.1, 0.0, -1.1, -2.2)):
            l_tex = MathTex(lhs, font_size=52).move_to(LEFT * 1.0 + UP * y, aligned_edge=RIGHT)
            l_tex[0][-1].set_color(ACCENT)  # the logarithm ...
            r_tex = MathTex(rhs, font_size=52, color=MUTED).move_to(RIGHT * 1.0 + UP * y, aligned_edge=LEFT)
            r_tex[0][2].set_color(ACCENT)  # ... is the exponent
            word = Text("fordi", font_size=28, color=MUTED).move_to(UP * y)
            rows.add(VGroup(l_tex, word, r_tex))
        with self.voiceover(
            "Først en rask repetisjon. "
            f"{mark('r1')}Logaritmen til hundre er to, fordi ti i andre er hundre. Logaritmen er altså "
            f"eksponenten du må opphøye ti i for å få tallet. {mark('r2')}Logaritmen til tusen er tre, "
            f"fordi ti i tredje er tusen. {mark('r3')}Logaritmen til ti er én, {mark('r4')}og logaritmen til én "
            "er null, fordi ti opphøyd i null er én."
        ):
            self.play(FadeIn(top))
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=UP * 0.15), run_time=0.6)
        self.clear()

        self.heading(1)
        powers = MathTex(r"100 \cdot 1000", "=", r"10^2 \cdot 10^3", "=", r"10^{2+3}", "=", r"10^5", font_size=54)
        logs = MathTex(r"\lg(100 \cdot 1000)", "=", "5", "=", "2 + 3", "=", r"\lg 100 + \lg 1000", font_size=54)
        VGroup(powers, logs).arrange(DOWN, buff=0.8).move_to(UP * 1.1)
        logs[6].set_color(ACCENT)
        product = MathTex(r"\lg(a \cdot b) = \lg a + \lg b", font_size=64)
        product_card = SurroundingRectangle(product, color=ACCENT, buff=0.3, corner_radius=0.1,
                                            fill_color=FILL, fill_opacity=0.35)
        VGroup(product_card, product).move_to(DOWN * 2.0)
        with self.voiceover(
            "Hvorfor blir et produkt til en sum? Se på hundre ganger tusen. "
            f"{mark('pow')}Det er ti i andre ganger ti i tredje. Når du ganger potenser, legger du sammen "
            f"eksponentene, {mark('five')}og får ti i femte. "
            f"{mark('lg')}Logaritmen til produktet er derfor fem. {mark('sum')}Og fem er to pluss tre, "
            "altså logaritmen til hundre pluss logaritmen til tusen. "
            f"{mark('rule')}Det er produktregelen: logaritmen til a ganger b er logaritmen til a pluss "
            "logaritmen til b."
        ):
            self.play(Write(powers[0]))
            self.wait_until_bookmark("pow")
            self.play(Write(powers[1:3]))
            self.wait_until_bookmark("five")
            self.play(Write(powers[3:]))
            self.wait_until_bookmark("lg")
            self.play(Write(logs[:3]))
            self.wait_until_bookmark("sum")
            self.play(Write(logs[3:5]))
            self.play(Write(logs[5:]))
            self.wait_until_bookmark("rule")
            self.play(FadeIn(product_card), Write(product))
        self.clear()

        self.heading(1)
        big = rules(60, 0.6).move_to(LEFT * 1.8 + UP * 0.3)
        names = VGroup(*(Text(n, font_size=28, color=ACCENT) for n in RULE_NAMES))
        for name, row in zip(names, big):
            name.next_to(big, RIGHT, 0.9).match_y(row)
        positive = Text("a og b må være positive", font_size=26, color=MUTED).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "De andre potensreglene gir to regler til. "
            f"{mark('p')}Logaritmen til a ganger b er logaritmen til a pluss logaritmen til b. "
            "Et produkt inni blir en sum utenfor. "
            f"{mark('q')}Logaritmen til a delt på b er logaritmen til a minus logaritmen til b. "
            "En brøk blir en differanse. "
            f"{mark('e')}Og logaritmen til a opphøyd i p er p ganger logaritmen til a. "
            "Eksponenten flyttes ned som en faktor. "
            f"{mark('pos')}Reglene gjelder bare når a og b er positive."
        ):
            for key, row, name in zip(("p", "q", "e"), big, names):
                self.wait_until_bookmark(key)
                self.play(Write(row), FadeIn(name, shift=LEFT * 0.15), run_time=1.5)
            self.wait_until_bookmark("pos")
            self.play(FadeIn(positive))
        self.clear()

    # --- 2 · eksempler med lg ---------------------------------------------------------------

    def lg_examples(self):
        self.section(2)
        prod = MathTex(r"\lg 20 + \lg 5", "=", r"\lg(20 \cdot 5)", "=", r"\lg 100", "=", "2", font_size=54)
        quot = MathTex(r"\lg 3000 - \lg 3", "=", r"\lg \frac{3000}{3}", "=", r"\lg 1000", "=", "3", font_size=54)
        prod[6].set_color(ACCENT)
        quot[6].set_color(ACCENT)
        prod_name = Text("produktregelen baklengs", font_size=26, color=MUTED)
        quot_name = Text("brøkregelen baklengs", font_size=26, color=MUTED)
        block = VGroup(prod_name, prod, quot_name, quot).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        block[2].shift(DOWN * 0.5)
        block[3].shift(DOWN * 0.5)
        block.move_to(DOWN * 0.3)
        with self.voiceover(
            f"Nå tilbake til spørsmålet fra starten. {mark('a')}Logaritmen til tjue pluss logaritmen til fem. "
            "Produktregelen baklengs slår dem sammen til logaritmen til tjue ganger fem. "
            f"{mark('a2')}Det er logaritmen til hundre, altså to. "
            f"{mark('b')}Brøkregelen virker på samme måte med minus. Logaritmen til tre tusen minus logaritmen "
            f"til tre blir logaritmen til tre tusen delt på tre, {mark('b2')}altså logaritmen til tusen, "
            "som er tre. På del 1 er tallene valgt slik at du ender på en pen tierpotens."
        ):
            self.wait_until_bookmark("a")
            self.play(FadeIn(prod_name), Write(prod[:3]), run_time=1.5)
            self.wait_until_bookmark("a2")
            self.play(Write(prod[3:]))
            self.wait_until_bookmark("b")
            self.play(FadeIn(quot_name), Write(quot[:3]), run_time=1.5)
            self.wait_until_bookmark("b2")
            self.play(Write(quot[3:]))
        self.clear()

        self.heading(2)
        fwd = MathTex(r"\lg 8", "=", r"\lg 2^3", "=", r"3 \lg 2", font_size=54)
        fwd[2][3].set_color(ACCENT)  # the exponent 3 ...
        fwd[4][0].set_color(ACCENT)  # ... comes down as a factor
        back = MathTex(r"2 \lg 5 + \lg 4", "=", r"\lg 5^2 + \lg 4", "=", r"\lg 25 + \lg 4", font_size=54)
        back[0][0].set_color(ACCENT)  # the factor 2 ...
        back[2][3].set_color(ACCENT)  # ... goes up as an exponent
        back2 = MathTex("=", r"\lg(25 \cdot 4)", "=", r"\lg 100", "=", "2", font_size=54)
        back2[5].set_color(ACCENT)
        back2.next_to(back, DOWN, 0.45).shift(RIGHT * (back[1].get_x() - back2[0].get_x()))
        fwd_name = Text("eksponentregelen forlengs", font_size=26, color=MUTED)
        back_name = Text("eksponentregelen baklengs", font_size=26, color=MUTED)
        block = VGroup(fwd_name, fwd, back_name, VGroup(back, back2)).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        block[2:].shift(DOWN * 0.5)
        block.move_to(DOWN * 0.3)
        with self.voiceover(
            "Eksponentregelen bruker du begge veier. "
            f"{mark('f')}Forlengs flytter du eksponenten ned: logaritmen til åtte er logaritmen til to i tredje, "
            f"{mark('f2')}altså tre ganger logaritmen til to. "
            f"{mark('b')}Baklengs flytter du en faktor opp som eksponent. Se på to ganger logaritmen til fem, "
            f"pluss logaritmen til fire. {mark('b2')}Toeren flyttes opp, og du får logaritmen til tjuefem. "
            f"{mark('b3')}Nå slår produktregelen sammen: tjuefem ganger fire er hundre, og svaret er to."
        ):
            self.play(FadeIn(fwd_name))
            self.wait_until_bookmark("f")
            self.play(Write(fwd[:3]), run_time=1.5)
            self.wait_until_bookmark("f2")
            self.play(Write(fwd[3:]))
            self.wait_until_bookmark("b")
            self.play(FadeIn(back_name), Write(back[0]))
            self.wait_until_bookmark("b2")
            self.play(Write(back[1:]), run_time=1.5)
            self.wait_until_bookmark("b3")
            self.play(Write(back2), run_time=1.5)
        self.clear()

    # --- 3 · samme regler for ln ------------------------------------------------------------

    def ln_examples(self):
        self.section(3)
        base = VGroup(
            Text("Grunntall e:", font_size=28, color=MUTED),
            MathTex(r"\ln e = 1", r"\qquad", r"\ln 1 = 0", font_size=46),
        ).arrange(RIGHT, buff=0.4).move_to(UP * 2.1)
        e1 = MathTex(r"\ln 8", "=", r"\ln 2^3", "=", r"3 \ln 2", font_size=52)
        e2 = MathTex(r"\ln 12 - \ln 3", "=", r"\ln \frac{12}{3}", "=", r"\ln 4", "=", r"2 \ln 2", font_size=52)
        e3 = MathTex(r"\ln e^5", "=", r"5 \ln e", "=", "5", font_size=52)
        rows = align_eq(VGroup(e1, e2, e3).arrange(DOWN, buff=0.55)).move_to(DOWN * 0.4)
        rows.set_x(0)
        mix = VGroup(
            MathTex(r"\ln a + \lg b", font_size=40, color=RED),
            Text("kan ikke slås sammen: ulike grunntall", font_size=26, color=RED),
        ).arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Den naturlige logaritmen har grunntall e i stedet for ti. "
            f"{mark('base')}Derfor er den naturlige logaritmen til e lik én, og den naturlige logaritmen til én "
            "er null. Reglene er de samme. "
            f"{mark('e1')}Den naturlige logaritmen til åtte er den naturlige logaritmen til to i tredje, "
            "altså tre ganger den naturlige logaritmen til to."
        ):
            self.play(FadeIn(base[0]))
            self.wait_until_bookmark("base")
            self.play(FadeIn(base[1]))
            self.wait_until_bookmark("e1")
            self.play(Write(e1), run_time=2)

        with self.voiceover(
            f"{mark('e2')}Den naturlige logaritmen til tolv minus den naturlige logaritmen til tre blir den "
            f"naturlige logaritmen til fire, {mark('e2b')}og det er to ganger den naturlige logaritmen til to. "
            f"{mark('e3')}Den naturlige logaritmen til e i femte er fem ganger den naturlige logaritmen til e, "
            f"altså fem. {mark('mix')}Men pass på: reglene slår bare sammen logaritmer med samme grunntall. "
            "En vanlig og en naturlig logaritme kan ikke slås sammen."
        ):
            self.wait_until_bookmark("e2")
            self.play(Write(e2[:5]), run_time=1.5)
            self.wait_until_bookmark("e2b")
            self.play(Write(e2[5:]))
            self.wait_until_bookmark("e3")
            self.play(Write(e3), run_time=1.5)
            self.wait_until_bookmark("mix")
            self.play(FadeIn(mix, shift=UP * 0.15))
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil -------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong = MathTex(r"\lg(10 \cdot 100) = \lg 10 \cdot \lg 100 = 1 \cdot 2 = 2", font_size=52, color=RED)
        right = MathTex(r"\lg(10 \cdot 100) = \lg 10 + \lg 100 = 1 + 2 = 3", font_size=52, color=GREEN)
        check = MathTex(r"\text{Kontroll: } 10 \cdot 100 = 1000 \text{ og } \lg 1000 = 3", font_size=40, color=MUTED)
        VGroup(wrong, right, check).arrange(DOWN, buff=0.9).shift(DOWN * 0.1)
        note = Text("logaritmene ble ganget", font_size=26, color=RED).next_to(wrong, DOWN, 0.2)
        with self.voiceover(
            "Den vanligste feilen er å gange logaritmene. "
            f"{mark('wrong')}Noen skriver at logaritmen til ti ganger hundre er logaritmen til ti ganger "
            "logaritmen til hundre. Det gir én ganger to, altså to. "
            f"{mark('right')}Men et produkt inni logaritmen blir en sum utenfor. Én pluss to er tre. "
            f"{mark('check')}Sjekk selv: ti ganger hundre er tusen, og logaritmen til tusen er tre."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=2)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeIn(note))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=2)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("check")
            self.play(FadeIn(check))
        self.clear()

        self.heading(4)
        claim = MathTex(r"\lg(10 + 10) = \lg 10 + \lg 10", font_size=56, color=RED)
        sum_in = MathTex(r"\lg(10 + 10) = \lg 20 \approx 1{,}30", font_size=48)
        sum_out = MathTex(r"\lg 10 + \lg 10 = 2 = \lg 100", font_size=48)
        tip = Text("Ingen regel for en sum inni logaritmen", font_size=30, color=ACCENT)
        VGroup(claim, sum_in, sum_out, tip).arrange(DOWN, buff=0.6).shift(DOWN * 0.2)
        tip.shift(DOWN * 0.3)
        with self.voiceover(
            "Den andre feilen er å dele opp en sum. "
            f"{mark('wrong')}Logaritmen til ti pluss ti er ikke logaritmen til ti pluss logaritmen til ti. "
            f"{mark('in')}Ti pluss ti er tjue, og logaritmen til tjue er omtrent én komma tre. "
            f"{mark('out')}Men logaritmen til ti pluss logaritmen til ti er to, altså logaritmen til hundre. "
            f"{mark('tip')}Det finnes ingen regel for en sum inni logaritmen."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(claim), run_time=1.5)
            self.play(Create(Cross(claim, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("in")
            self.play(Write(sum_in), run_time=1.5)
            self.wait_until_bookmark("out")
            self.play(Write(sum_out), run_time=1.5)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        inside = MathTex(r"\lg x^2 = 2 \lg x", font_size=56)
        inside_note = Text("bare x er i andre", font_size=26, color=MUTED)
        outside = MathTex(r"(\lg x)^2", r"\neq", r"2 \lg x", font_size=56)
        outside[1].set_color(RED)
        outside_note = Text("hele logaritmen er i andre", font_size=26, color=MUTED)
        VGroup(
            VGroup(inside, inside_note).arrange(DOWN, buff=0.2),
            VGroup(outside, outside_note).arrange(DOWN, buff=0.2),
        ).arrange(DOWN, buff=1.0).move_to(LEFT * 3.4 + DOWN * 0.3)
        with_ten = Text("Med x = 10:", font_size=28, color=MUTED)
        ten_in = MathTex(r"\lg 10^2 = \lg 100 = 2", font_size=48)
        ten_out = MathTex(r"(\lg 10)^2 = 1^2 = 1", font_size=48)
        ten_in.move_to(RIGHT * 3.4).match_y(inside)
        ten_out.move_to(RIGHT * 3.4).match_y(outside)
        with_ten.next_to(ten_in, UP, 0.5)
        with self.voiceover(
            "Den siste feilen handler om hvor eksponenten står. "
            f"{mark('a')}I logaritmen til x i andre er bare x opphøyd i andre, så toeren kan flyttes ned. "
            f"{mark('b')}Men står logaritmen i en parentes som er opphøyd i andre, ganges hele logaritmen med "
            "seg selv. Den eksponenten kan du ikke flytte ned. "
            f"{mark('c')}Med x lik ti ser du forskjellen: logaritmen til ti i andre er logaritmen til hundre, "
            f"altså to. {mark('d')}Men parentesen med logaritmen til ti, i andre, er én i andre, altså én."
        ):
            self.wait_until_bookmark("a")
            self.play(Write(inside), FadeIn(inside_note))
            self.wait_until_bookmark("b")
            self.play(Write(outside), FadeIn(outside_note))
            self.wait_until_bookmark("c")
            self.play(FadeIn(with_ten), Write(ten_in), run_time=1.5)
            self.wait_until_bookmark("d")
            self.play(Write(ten_out), run_time=1.5)
        self.clear()

    # --- 5 · eksamensoppgave ----------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2026 · Del 1 · Oppgave 3b", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Skriv så enkelt som mulig", font_size=32),
            MathTex(r"\lg(ab) - \lg\frac{a}{b} + \lg(100b^3)", font_size=56),
        ).arrange(DOWN, buff=0.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2026. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}Skriv så enkelt som mulig: logaritmen til a ganger b, minus logaritmen til a delt "
            "på b, pluss logaritmen til hundre b i tredje. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        top = MathTex(r"\lg(ab)", "-", r"\lg\frac{a}{b}", "+", r"\lg(100b^3)", font_size=52).to_edge(UP, buff=1.25)
        t1 = MathTex(r"\lg(ab)", "=", r"\lg a + \lg b", font_size=46)
        t2 = MathTex(r"\lg\frac{a}{b}", "=", r"\lg a - \lg b", font_size=46)
        t3 = MathTex(r"\lg(100b^3)", "=", r"\lg 100 + \lg b^3", "=", r"2 + 3\lg b", font_size=46)
        terms = align_eq(VGroup(t1, t2, t3).arrange(DOWN, buff=0.5)).next_to(top, DOWN, 0.7).set_x(-0.6)
        notes = VGroup(*(Text(n, font_size=24, color=ACCENT) for n in ("produkt", "brøk", "produkt og potens")))
        for n, t in zip(notes, terms):
            n.next_to(terms, RIGHT, 0.7).match_y(t)

        def focus(i: int):
            self.play(*(top[j].animate.set_color(ACCENT if j == i else FG) for j in (0, 2, 4)), run_time=0.4)

        with self.voiceover(
            f"Del opp ett ledd om gangen. {mark('t1')}Det første leddet er logaritmen til et produkt, så det "
            f"blir logaritmen til a pluss logaritmen til b. {mark('t2')}Det andre er logaritmen til en brøk. "
            "Den blir logaritmen til a minus logaritmen til b."
        ):
            self.play(Write(top))
            self.wait_until_bookmark("t1")
            focus(0)
            self.play(Write(t1), FadeIn(notes[0]))
            self.wait_until_bookmark("t2")
            focus(2)
            self.play(Write(t2), FadeIn(notes[1]))

        with self.voiceover(
            f"{mark('t3')}I det tredje leddet er hundre ganger b i tredje også et produkt. Det gir logaritmen "
            f"til hundre pluss logaritmen til b i tredje. {mark('t3b')}Logaritmen til hundre er to, og "
            "eksponenten tre flyttes ned. Da står det to pluss tre ganger logaritmen til b."
        ):
            self.wait_until_bookmark("t3")
            focus(4)
            self.play(Write(t3[:3]), FadeIn(notes[2]), run_time=1.5)
            self.wait_until_bookmark("t3b")
            self.play(Write(t3[3:]))
        self.wait(0.5)
        self.clear()

        self.heading(5)
        top = MathTex(r"\lg(ab) - \lg\frac{a}{b} + \lg(100b^3)", font_size=46).to_edge(UP, buff=1.25)
        c1 = MathTex("=", r"(\lg a + \lg b)", "-", r"(\lg a - \lg b)", "+", r"(2 + 3\lg b)", font_size=46)
        c2 = MathTex("=", r"\lg a", r"+ \lg b", r"- \lg a", r"+ \lg b", "+ 2", r"+ 3\lg b", font_size=46)
        c3 = MathTex("=", r"\;5\lg b + 2", font_size=56)
        lines = VGroup(c1, c2, c3).arrange(DOWN, aligned_edge=LEFT, buff=0.75)
        lines.next_to(top, DOWN, 0.6).align_to(top, LEFT).shift(RIGHT * 0.3)
        flip = Text("minus foran parentesen snur begge fortegn", font_size=24, color=ACCENT)
        flip.next_to(c1[3], DOWN, 0.12)
        strikes = VGroup(*(Line(c2[i].get_corner(DL), c2[i].get_corner(UR), color=MUTED, stroke_width=4)
                           for i in (1, 3)))
        box = SurroundingRectangle(c3[1], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('c1')}Sett inn de tre delene, og pass på minustegnet foran det andre leddet. "
            f"{mark('flip')}Det står foran hele parentesen, så det snur begge fortegnene inni. "
            f"{mark('c2')}Når du løser opp parentesene, {mark('cancel')}ser du "
            "at logaritmen til a forsvinner: pluss og minus logaritmen til a blir null. "
            f"{mark('ans')}Av logaritmen til b har du én pluss én pluss tre, altså fem. Svaret er fem ganger "
            "logaritmen til b, pluss to. Glemmer du å snu fortegnet, får du tre i stedet for fem."
        ):
            self.play(FadeIn(top))
            self.wait_until_bookmark("c1")
            self.play(Write(c1), run_time=2)
            self.wait_until_bookmark("flip")
            self.play(c1[2:4].animate.set_color(ACCENT), FadeIn(flip, shift=UP * 0.1))
            self.wait_until_bookmark("c2")
            self.play(Write(c2), run_time=2)
            self.play(c2[3:5].animate.set_color(ACCENT), run_time=0.5)
            self.wait_until_bookmark("cancel")
            self.play(Create(strikes))
            self.wait_until_bookmark("ans")
            self.play(Write(c3), Create(box))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card_rules = rules(50, 0.35)
        names = VGroup(*(Text(n, font_size=26, color=ACCENT) for n in RULE_NAMES))
        for name, row in zip(names, card_rules):
            name.next_to(card_rules, RIGHT, 0.8).match_y(row)
        inner = VGroup(card_rules, names)
        box = SurroundingRectangle(inner, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(box, inner).move_to(UP * 1.1)
        recap = VGroup(
            Text("1. Samme regler for lg og ln, men bare med samme grunntall", font_size=28),
            Text("2. Ingen regel for en sum inni logaritmen", font_size=28),
            Text("3. Minus foran en logaritme snur fortegnene når du deler opp", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.5)
        fit(recap, config.frame_width - 1.5)
        more = fit(VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(DOWN, buff=0.12), config.frame_width - 1.0).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Kort oppsummert: et produkt inni logaritmen blir en sum, en brøk blir en differanse, og en "
            "eksponent flyttes ned som en faktor. Reglene gjelder for både logaritmen med grunntall ti og den "
            "naturlige logaritmen, men bare med samme grunntall. Det finnes ingen regel for en sum inni. "
            "Og et minus foran en logaritme snur fortegnene når du deler den opp. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(card_rules), FadeIn(names))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
