"""Vekstfaktor ved nedgang · Matematikk 1P · Prosent og vekstfaktor.

Content: server/knowledge_base/1p/prosent/vekstfaktor.md, rule «Vekstfaktor ved nedgang».
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 1, oppgave 7, Utdanningsdirektoratet, PDF page 15
(bokmål). The KB's eksamen-3 «Verdifall på en bil» is this task rewritten with new numbers; the video
shows the original text (a boat: 850 000 kr, 20 % the first year, then 6 % per year for five years).
The solutions are our own. Every number was checked with sympy: 1 − p/100 gives 0,80, 0,70, 0,85, 0,92
and 0,94 for 20, 30, 15, 8 and 6 %; 500 · 0,80 = 400 (20 % of 500 = 100, 500 − 100 = 400), 500 · 0,20 = 100;
200 000 · 0,85 = 170 000 (15 % of 200 000 = 30 000), 170 000 · 0,85 = 144 500 = 200 000 · 0,85², a loss of
25 500 the second year; 200 000 · 0,92 = 184 000 (a loss of 16 000), 200 000 · 0,8 = 160 000 (a loss of
40 000, i.e. 20 %); 850 000 · 0,80 = 680 000, 850 000 · 0,80 · 0,94⁵ ≈ 499 055 (the bars use each year's
value), and the wrong 0,94 · 5 = 4,7 gives 850 000 · 0,80 · 4,7 = 3 196 000.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1p/vekstfaktor/vekstfaktor_ved_nedgang.py VekstfaktorVedNedgang
With voice:            uv run manim -ql scenes/1p/vekstfaktor/vekstfaktor_ved_nedgang.py VekstfaktorVedNedgang
Final:                 uv run manim -qh scenes/1p/vekstfaktor/vekstfaktor_ved_nedgang.py VekstfaktorVedNedgang
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, BG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"V = 1 - \frac{p}{100}"
TOPIC_URL = "enkellaering.no/pensum/1p/prosent/vekstfaktor"
AGENDA = [
    "Hva er vekstfaktor ved nedgang?",
    "Fra prosent til vekstfaktor",
    "Et eksempel: bilen taper verdi",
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


def block(height: float, width: float, cut: bool = False) -> Rectangle:
    """One piece of a price bar: grey for the value, yellow for the part that disappears."""
    return Rectangle(
        width=width, height=height, stroke_width=3,
        stroke_color=ACCENT if cut else AXIS, fill_color=FILL if cut else LINE, fill_opacity=1,
    )


def gone(height: float, width: float) -> VMobject:
    """The dashed outline of what disappeared."""
    return DashedVMobject(Rectangle(width=width, height=height, stroke_color=AXIS, stroke_width=3), num_dashes=24)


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


class VekstfaktorVedNedgang(VoiceoverScene):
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

    # --- intro: a price on sale, then the agenda ---------------------------------------------

    def intro(self):
        unit, x, base_y = 0.0065, -3.6, -1.9
        ground = Line([x - 1.6, base_y, 0], [x + 1.6, base_y, 0], color=AXIS, stroke_width=3)
        bar = price_bar(500, unit, x, base_y)
        tag = price_tag("500 kr").next_to(bar, UP, 0.3)

        title = VGroup(
            Text("Vekstfaktor", font_size=76, weight=BOLD),
            Text("ved nedgang", font_size=50, weight=BOLD, color=ACCENT),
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

        piece = block(100 * unit, bar.width, cut=True).align_to(bar, UP).set_x(x)
        pct = Text("−20 %", font_size=34, color=ACCENT).next_to(piece, RIGHT, 0.25)
        left = price_bar(400, unit, x, base_y)
        outline = gone(100 * unit, bar.width).next_to(left, UP, 0)
        new_tag = price_tag("400 kr").next_to(left, RIGHT, 0.3).align_to(left, UP)
        long_way = fit(MathTex(r"20\,\% \text{ av } 500 = 100", r"\qquad 500 - 100 = 400", font_size=40), 6.4)
        long_way.next_to(ground, DOWN, 0.5)
        short_way = MathTex(r"500 \cdot 0{,}80 = 400", font_size=52).move_to(long_way)
        factor_box = SurroundingRectangle(short_way[0][4:8], color=ACCENT, buff=0.08, corner_radius=0.05)
        with self.voiceover(
            "En genser koster fem hundre kroner. "
            f"{mark('sale')}Så kommer salget: tjue prosent rabatt. Hva koster genseren nå? "
            f"{mark('long')}Du kan finne tjue prosent av fem hundre, som er hundre, og trekke det fra. "
            f"{mark('short')}Men det går raskere med ett eneste gangestykke: fem hundre ganger null komma åtte null "
            f"er fire hundre. {mark('v')}Tallet null komma åtte null er vekstfaktoren ved nedgang, og i denne videoen "
            "lærer du å finne den."
        ):
            self.play(Indicate(tag, color=ACCENT, scale_factor=1.08), run_time=1.2)
            self.wait_until_bookmark("sale")
            self.play(FadeIn(piece), FadeIn(pct, shift=LEFT * 0.2), run_time=1)
            self.wait_until_bookmark("long")
            self.play(Write(long_way), run_time=2)
            self.play(
                ReplacementTransform(piece, outline), ReplacementTransform(bar, left), FadeOut(pct),
                Transform(tag, new_tag), run_time=1.5,
            )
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
            f"I denne videoen ser vi først {mark('r1')}hva en vekstfaktor ved nedgang er, "
            f"{mark('r2')}og hvordan du gjør om en prosent til en vekstfaktor. {mark('r3')}Så regner vi på en bil "
            f"som taper verdi. {mark('r4')}Vi ser på de vanligste feilene, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(ground, left, outline, tag, short_way, factor_box, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er vekstfaktor ved nedgang ----------------------------------------------------

    def what_it_is(self):
        self.section(1)
        unit, x, base_y = 0.008, -4.2, -2.6
        ground = Line([x - 1.5, base_y, 0], [x + 1.5, base_y, 0], color=AXIS, stroke_width=3)
        bar = price_bar(500, unit, x, base_y, width=1.7)
        inside = VGroup(Text("100 %", font_size=40), Text("500 kr", font_size=26, color=MUTED)).arrange(DOWN, buff=0.15)
        inside.move_to(bar)
        piece = block(100 * unit, bar.width, cut=True).align_to(bar, UP).set_x(x)
        piece_label = Text("20 %", font_size=30).move_to(piece)
        rest = price_bar(400, unit, x, base_y, width=1.7)  # only a reference for the brace
        brace = Brace(rest, RIGHT, buff=0.2, color=AXIS)
        total = VGroup(Text("80 %", font_size=40, color=ACCENT), Text("400 kr", font_size=26, color=MUTED))
        total.arrange(DOWN, buff=0.15).next_to(brace, RIGHT, 0.2)

        with self.voiceover(
            "Vi tar genseren en gang til. "
            f"{mark('old')}Den gamle prisen er hele prisen, altså hundre prosent. "
            f"{mark('cut')}Rabatten tar bort tjue prosent på toppen. "
            f"{mark('rest')}Igjen står åtti prosent av den gamle prisen. Det er det du betaler."
        ):
            self.play(Create(ground), run_time=0.5)
            self.wait_until_bookmark("old")
            self.play(GrowFromEdge(bar, DOWN), run_time=1)
            self.play(FadeIn(inside))
            self.wait_until_bookmark("cut")
            self.play(FadeIn(piece), FadeIn(piece_label), inside.animate.move_to(rest), run_time=1)
            self.wait_until_bookmark("rest")
            self.play(FadeOut(inside), GrowFromCenter(brace), FadeIn(total, shift=LEFT * 0.2))

        frac = MathTex(r"80\,\%", "=", r"\frac{80}{100}", "=", r"0{,}80", font_size=60).move_to(RIGHT * 2.6 + UP * 1.0)
        dec_box = SurroundingRectangle(frac[4], color=ACCENT, buff=0.15, corner_radius=0.08)
        name = Text("vekstfaktoren", font_size=30, color=ACCENT).next_to(dec_box, DOWN, 0.25)
        use = MathTex(r"500 \cdot 0{,}80 = 400", font_size=56).move_to(RIGHT * 2.6 + DOWN * 1.4)
        with self.voiceover(
            f"{mark('frac')}Åtti prosent er åtti hundredeler. "
            f"{mark('dec')}Som desimaltall: null komma åtte null. "
            f"{mark('name')}Det er vekstfaktoren, tallet du ganger den gamle prisen med. "
            f"{mark('use')}Fem hundre ganger null komma åtte null gir fire hundre kroner."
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
        f = MathTex("V", "=", "1", "-", r"\frac{p}{100}", font_size=110).shift(UP * 0.9)
        one_label = Text("den gamle verdien, 100 %", font_size=26, color=ACCENT).next_to(f[2], UP, 0.45)
        p_label = Text("p er prosenten det synker med", font_size=26, color=ACCENT).next_to(f[4], DOWN, 0.3)
        with self.voiceover(
            f"Som formel: {mark('f')}vekstfaktoren er én minus p delt på hundre. I forrige video om økning la vi "
            "prosenten til. Nå trekker vi den fra. "
            f"{mark('one')}Eneren er fortsatt den gamle verdien, alle hundre prosentene. "
            f"{mark('p')}p er prosenten det synker med. Delt på hundre blir den et desimaltall, "
            "som du trekker fra eneren."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(f), run_time=2)
            self.wait_until_bookmark("one")
            self.play(f[2].animate.set_color(ACCENT), FadeIn(one_label, shift=DOWN * 0.15), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(f[4].animate.set_color(ACCENT), FadeIn(p_label, shift=UP * 0.15), run_time=0.6)

        ex = MathTex(r"p = 20: \quad V = 1 - \frac{20}{100} = 1 - 0{,}20 = 0{,}80", font_size=48)
        ex.next_to(p_label, DOWN, 0.5).set_x(0)
        between = Text("Ved nedgang ligger V mellom 0 og 1", font_size=30).next_to(ex, DOWN, 0.5)
        uses = Text("rabatt  ·  verdifall  ·  nedgang i folketall", font_size=26, color=MUTED).next_to(between, DOWN, 0.3)
        with self.voiceover(
            f"{mark('ex')}Med tjue prosent får du én minus null komma to null, altså null komma åtte null. "
            f"{mark('between')}Ved nedgang ligger vekstfaktoren alltid mellom null og én, for den nye verdien skal "
            f"jo bli mindre. {mark('use')}Du bruker den ved rabatt, når en bil eller en mobil taper verdi, og når "
            "folketallet går ned."
        ):
            self.wait_until_bookmark("ex")
            self.play(Write(ex), run_time=2)
            self.wait_until_bookmark("between")
            self.play(FadeIn(between, shift=UP * 0.15))
            self.wait_until_bookmark("use")
            self.play(FadeIn(uses))
        self.clear()

    # --- 2 · fra prosent til vekstfaktor ---------------------------------------------------------

    def percent_to_factor(self):
        self.section(2)
        head = VGroup(
            Text("Nedgang", font_size=28, color=MUTED).move_to([-2.4, 2.2, 0]),
            Text("Vekstfaktor", font_size=28, color=MUTED),
        )
        head[1].move_to([0.2, 2.2, 0]).align_to([0.0, 0, 0], LEFT)
        data = (
            (r"20\,\%", r"1 - 0{,}20 = ", r"0{,}80"),
            (r"30\,\%", r"1 - 0{,}30 = ", r"0{,}70"),
            (r"15\,\%", r"1 - 0{,}15 = ", r"0{,}85"),
            (r"8\,\%", r"1 - 0{,}08 = ", r"0{,}92"),
        )
        rows = []
        for i, (pct, diff, v) in enumerate(data):
            y = 1.2 - 1.05 * i
            p = MathTex(pct, font_size=52).move_to([-2.4, y, 0])
            arrow = MathTex(r"\longrightarrow", font_size=52, color=AXIS).move_to([-1.0, y, 0])
            result = MathTex(diff, v, font_size=52)
            result.next_to([0.0, y, 0], RIGHT, 0)
            rows.append(VGroup(p, arrow, result))
        tip = MathTex(r"\text{Hvor mye er igjen?} \quad 100\,\% - 8\,\% = 92\,\%", font_size=40, color=MUTED)
        tip.next_to(rows[3], DOWN, 0.6).set_x(0)

        with self.voiceover(
            f"La oss øve på å gjøre om. {mark('r1')}Tjue prosent ned gir null komma åtte null. "
            f"{mark('r2')}Tretti prosent rabatt gir null komma sju null. Da betaler du sytti prosent. "
            f"{mark('r3')}Femten prosent ned gir null komma åtte fem."
        ):
            self.play(FadeIn(head))
            for key, row in zip(("r1", "r2", "r3"), rows):
                self.wait_until_bookmark(key)
                self.play(FadeIn(row[0], shift=RIGHT * 0.15), GrowFromEdge(row[1], LEFT), run_time=0.5)
                self.play(Write(row[2]), run_time=1)

        with self.voiceover(
            f"{mark('r4')}Åtte prosent er lurere. Åtte hundredeler er null komma null åtte, med en null foran "
            "åttetallet. Én minus null komma null åtte er null komma ni to. "
            f"{mark('left')}Et triks er å tenke på hvor mye som er igjen. Hundre minus åtte er nittito, så det er "
            f"nittito prosent igjen. {mark('dec')}Vekstfaktoren er de prosentene som er igjen, skrevet som "
            "desimaltall."
        ):
            self.wait_until_bookmark("r4")
            self.play(FadeIn(rows[3][0], shift=RIGHT * 0.15), GrowFromEdge(rows[3][1], LEFT), run_time=0.5)
            self.play(Write(rows[3][2]), run_time=1)
            self.play(Circumscribe(rows[3][2][0][2:6], color=ACCENT), run_time=1)
            self.wait_until_bookmark("left")
            self.play(FadeIn(tip))
            self.wait_until_bookmark("dec")
            self.play(*(row[2][1].animate.set_color(ACCENT) for row in rows), run_time=1)
        self.clear()

    # --- 3 · eksempel: bilen taper verdi ----------------------------------------------------------

    def example(self):
        self.section(3)
        task = VGroup(
            Text("Du kjøper en brukt bil til 200 000 kr.", font_size=32),
            Text("Bilen taper 15 % av verdien det første året.", font_size=32),
            Text("Hva er bilen verdt etter ett år?", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(UP, buff=1.3).set_x(0)
        step1 = MathTex(r"V = 1 - \frac{15}{100} = 0{,}85", font_size=52)
        step2 = MathTex(r"\text{verdi} = 200\,000 \cdot 0{,}85 = 170\,000", font_size=52)
        steps = VGroup(step1, step2).arrange(DOWN, buff=0.55, aligned_edge=LEFT).next_to(task, DOWN, 0.6).set_x(0)
        answer_box = SurroundingRectangle(step2, color=ACCENT, buff=0.2, corner_radius=0.08)
        check = VGroup(
            MathTex(r"\text{Sjekk: } 15\,\% \text{ av } 200\,000 = 30\,000", font_size=40, color=MUTED),
            MathTex(r"200\,000 - 30\,000 = 170\,000", font_size=40, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(steps, DOWN, 0.7).align_to(steps, LEFT)
        with self.voiceover(
            "Nå et eksempel. Du kjøper en brukt bil til to hundre tusen kroner, og det første året taper den "
            f"femten prosent av verdien. {mark('v')}Vekstfaktoren er én minus femten hundredeler, altså null komma "
            f"åtte fem. {mark('calc')}Så ganger vi verdien med den. To hundre tusen ganger null komma åtte fem er "
            f"hundre og sytti tusen kroner. {mark('check')}Vil du sjekke: femten prosent av to hundre tusen er tretti "
            "tusen, og to hundre tusen minus tretti tusen er hundre og sytti tusen. Samme svar."
        ):
            self.play(FadeIn(task), run_time=1)
            self.wait_until_bookmark("v")
            self.play(Write(step1), run_time=1.6)
            self.wait_until_bookmark("calc")
            self.play(Write(step2), run_time=1.8)
            self.play(Create(answer_box))
            self.wait_until_bookmark("check")
            self.play(FadeIn(check), run_time=1)
        self.clear()

        self.heading(3)
        unit, base_y, w = 3.2 / 200_000, -2.0, 1.2
        xs = (-5.2, -3.4, -1.6)
        values = (200_000, 170_000, 144_500)
        ground = Line([-6.1, base_y, 0], [-0.7, base_y, 0], color=AXIS, stroke_width=3)
        bars = [price_bar(v, unit, x, base_y, w) for v, x in zip(values, xs)]
        lost = [gone((a - b) * unit, w).next_to(bar, UP, 0) for a, b, bar in zip(values, values[1:], bars[1:])]
        loss = VGroup(*(Text(t, font_size=22, color=MUTED).next_to(o, UP, 0.12) for o, t in zip(lost, ("−30 000", "−25 500"))))
        prices = VGroup(*(Text(t, font_size=24).next_to([x, base_y, 0], DOWN, 0.2) for x, t in zip(xs, ("200 000", "170 000", "144 500"))))
        years = VGroup(*(Text(t, font_size=22, color=MUTED).next_to(p, DOWN, 0.12) for p, t in zip(prices, ("start", "1 år", "2 år"))))

        calc = VGroup(
            MathTex(r"200\,000 \cdot 0{,}85 = 170\,000", font_size=44),
            MathTex(r"170\,000 \cdot 0{,}85 = 144\,500", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 3.4 + UP * 1.4)
        power = MathTex(r"200\,000 \cdot 0{,}85 \cdot 0{,}85", r"= 200\,000 \cdot 0{,}85^2", font_size=44)
        power.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        fit(power, 6.0).next_to(calc, DOWN, 0.7).align_to(calc, LEFT)
        power_box = SurroundingRectangle(power[1], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"Hva om bilen taper femten prosent også det neste året? {mark('y1')}Etter ett år er den verdt hundre "
            f"og sytti tusen. {mark('y2')}Da starter du derfra, og ganger med null komma åtte fem en gang til. Det "
            f"gir hundre og førtifire tusen fem hundre kroner. {mark('pow')}Du har ganget med null komma åtte fem "
            "to ganger. Det kan du skrive som null komma åtte fem i andre."
        ):
            self.play(Create(ground), GrowFromEdge(bars[0], DOWN), FadeIn(prices[0], years[0]), run_time=1)
            self.wait_until_bookmark("y1")
            self.play(GrowFromEdge(bars[1], DOWN), Create(lost[0]), FadeIn(prices[1], years[1], loss[0]),
                      Write(calc[0]), run_time=1.5)
            self.wait_until_bookmark("y2")
            self.play(GrowFromEdge(bars[2], DOWN), Create(lost[1]), FadeIn(prices[2], years[2], loss[1]),
                      Write(calc[1]), run_time=1.5)
            self.wait_until_bookmark("pow")
            self.play(Write(power[0]), run_time=1.2)
            self.play(Write(power[1]), run_time=1.2)
            self.play(Create(power_box))

        with self.voiceover(
            f"{mark('less')}Legg merke til at bilen taper mindre i kroner det andre året: tjuefem tusen fem hundre "
            "mot tretti tusen. Prosenten er den samme, men den regnes av en lavere verdi."
        ):
            self.wait_until_bookmark("less")
            self.play(Indicate(loss[1], color=ACCENT, scale_factor=1.2), run_time=1.2)
            self.play(Indicate(loss[0], color=ACCENT, scale_factor=1.2), run_time=1.2)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        given = Text("Genseren på 500 kr får 20 % rabatt", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        wrong = MathTex(r"500 \cdot 0{,}20 = 100", font_size=64, color=RED)
        right = MathTex(r"500 \cdot 0{,}80 = 400", font_size=64, color=GREEN)
        VGroup(wrong, right).arrange(DOWN, buff=1.0).shift(DOWN * 0.1)
        only = Text("bare rabatten", font_size=28, color=RED).next_to(wrong, RIGHT, 0.5)
        tip = Text("0,20 er det du sparer. 0,80 er det du betaler.", font_size=30, color=MUTED).next_to(right, DOWN, 0.7)
        with self.voiceover(
            "Den vanligste feilen er å gange med null komma to null, fordi det er tjue prosent som står i "
            f"oppgaven. {mark('wrong')}Da får du hundre kroner, men det er bare rabatten, det du sparer. "
            f"{mark('right')}Du betaler åtti prosent: fem hundre ganger null komma åtte null er fire hundre. "
            f"{mark('tip')}Spør deg selv: hvor mye er igjen etter nedgangen? Det er vekstfaktoren."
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
            MathTex(r"8\,\% \;\longrightarrow\; 0{,}8", font_size=56, color=RED),
            MathTex(r"200\,000 \cdot 0{,}8 = 160\,000", font_size=46, color=RED),
        ).arrange(DOWN, buff=0.3)
        means = Text("0,8 betyr en nedgang på 20 %", font_size=28, color=RED)
        right = VGroup(
            MathTex(r"8\,\% \;\longrightarrow\; 0{,}92", font_size=56, color=GREEN),
            MathTex(r"200\,000 \cdot 0{,}92 = 184\,000", font_size=46, color=GREEN),
        ).arrange(DOWN, buff=0.3)
        VGroup(wrong, right).arrange(RIGHT, buff=1.6).shift(UP * 0.3)
        means.next_to(wrong, DOWN, 0.5)
        zero = MathTex(r"1 - 0{,}08 = 0{,}92", font_size=40, color=MUTED).next_to(right, DOWN, 0.5)
        given = Text("En bil til 200 000 kr taper 8 % i verdi", font_size=30, color=MUTED).to_edge(UP, buff=1.3)
        with self.voiceover(
            f"Den andre feilen kommer med små prosenter. {mark('wrong')}Åtte prosent ned er ikke null komma åtte. "
            f"{mark('means')}Null komma åtte betyr tjue prosent nedgang, som for genseren. Bilen ville tapt førti "
            "tusen kroner, og ikke seksten tusen. "
            f"{mark('right')}Åtte prosent er null komma null åtte. Én minus null komma null åtte er null komma ni to, "
            "og bilen er verdt hundre og åttifire tusen."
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

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 1 · Oppgave 7", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Christoffer har kjøpt ny båt. Båtens verdi er 850 000 kroner. Anta at verdien vil falle",
                 font_size=32),
            Text("med 20 % det første året og så med 6 % per år de neste fem årene.", font_size=32),
            Text("Sett opp et uttrykk som kan brukes for å regne ut båtens verdi etter seks år.", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        task[2].shift(DOWN * 0.3)
        fit(task, config.frame_width - 2.4)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. Den er fra del 1, der du ikke har kalkulator. "
            f"{mark('task')}Christoffer har kjøpt ny båt. Båtens verdi er åtte hundre og femti tusen kroner. Anta at "
            "verdien vil falle med tjue prosent det første året og så med seks prosent per år de neste fem årene. "
            f"Sett opp et uttrykk som kan brukes for å regne ut båtens verdi etter seks år. {mark('pause')}Sett "
            "gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
        self.wait(1)
        self.clear()

        self.heading(5)
        factors = VGroup(
            MathTex(r"20\,\% \text{ ned:}\quad V = 1 - 0{,}20 = 0{,}80", font_size=40),
            MathTex(r"6\,\% \text{ ned:}\quad V = 1 - 0{,}06 = 0{,}94", font_size=40),
        ).arrange(RIGHT, buff=1.2).move_to(UP * 2.2)
        fit(factors, config.frame_width - 1.2)
        values = [850_000]
        for v in (0.80, 0.94, 0.94, 0.94, 0.94, 0.94):
            values.append(values[-1] * v)
        unit, base_y, w = 2.9 / 850_000, -1.7, 0.9
        xs = [-4.5 + 1.5 * i for i in range(7)]
        ground = Line([-5.3, base_y, 0], [5.3, base_y, 0], color=AXIS, stroke_width=3)
        bars = [price_bar(v, unit, x, base_y, w) for v, x in zip(values, xs)]
        years = VGroup(*(Text("start" if i == 0 else f"{i} år", font_size=24, color=MUTED).next_to([x, base_y, 0], DOWN, 0.2)
                         for i, x in enumerate(xs)))
        steps = VGroup(*(
            MathTex(r"\cdot\, 0{,}80" if i == 0 else r"\cdot\, 0{,}94", font_size=34, color=ACCENT)
            .move_to([(xs[i] + xs[i + 1]) / 2, base_y - 0.95, 0])
            for i in range(6)
        ))
        start = Text("850 000", font_size=24).next_to(bars[0], UP, 0.12)
        first = Text("680 000", font_size=24).next_to(bars[1], UP, 0.12)
        last = Text("?", font_size=40, color=ACCENT).next_to(bars[6], UP, 0.15)
        with self.voiceover(
            f"{mark('v1')}Først vekstfaktorene. Tjue prosent ned gir én minus null komma to null, altså null komma "
            f"åtte null. {mark('v2')}Seks prosent ned gir én minus null komma null seks, altså null komma ni fire. "
            "Husk nullen foran sekstallet."
        ):
            self.wait_until_bookmark("v1")
            self.play(Write(factors[0]), run_time=1.6)
            self.wait_until_bookmark("v2")
            self.play(Write(factors[1]), run_time=1.6)

        with self.voiceover(
            f"{mark('start')}Så en tidslinje. Båten starter på åtte hundre og femti tusen. {mark('y1')}Det første "
            "året ganger vi med null komma åtte null. Det gir seks hundre og åtti tusen. "
            f"{mark('y26')}Så kommer fem år med seks prosent nedgang. Hvert år ganger vi med null komma ni fire, fem "
            f"ganger på rad. {mark('q')}Det er verdien etter seks år vi skal finne."
        ):
            self.wait_until_bookmark("start")
            self.play(Create(ground), GrowFromEdge(bars[0], DOWN), FadeIn(years[0], start), run_time=1.2)
            self.wait_until_bookmark("y1")
            self.play(FadeIn(steps[0]), GrowFromEdge(bars[1], DOWN), FadeIn(years[1], first), run_time=1.2)
            self.wait_until_bookmark("y26")
            for i in range(2, 7):
                self.play(FadeIn(steps[i - 1]), GrowFromEdge(bars[i], DOWN), FadeIn(years[i]), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(last, scale=1.4))
        self.clear()

        self.heading(5)
        long = MathTex(r"850\,000", r"\cdot 0{,}80", r"\cdot 0{,}94 \cdot 0{,}94 \cdot 0{,}94 \cdot 0{,}94 \cdot 0{,}94",
                       font_size=46).move_to(UP * 1.9)
        fit(long, config.frame_width - 1.2)
        brace = Brace(long[2], DOWN, buff=0.15, color=AXIS)
        five = Text("fem ganger", font_size=26, color=MUTED).next_to(brace, DOWN, 0.1)
        expr = MathTex(r"850\,000", r"\cdot 0{,}80", r"\cdot 0{,}94^5", font_size=64).next_to(five, DOWN, 0.6)
        expr_box = SurroundingRectangle(expr, color=ACCENT, buff=0.25, corner_radius=0.1, fill_color=FILL,
                                        fill_opacity=0.25)
        with self.voiceover(
            f"{mark('all')}Hele uttrykket blir åtte hundre og femti tusen, ganger null komma åtte null, og så ganger "
            f"null komma ni fire fem ganger. {mark('pow')}Fem like faktorer kan du skrive som en potens: null komma "
            f"ni fire i femte. {mark('ans')}Svaret er altså åtte hundre og femti tusen ganger null komma åtte null "
            "ganger null komma ni fire i femte."
        ):
            self.wait_until_bookmark("all")
            self.play(Write(long[0:2]), run_time=1.2)
            self.play(Write(long[2]), run_time=1.6)
            self.wait_until_bookmark("pow")
            self.play(GrowFromCenter(brace), FadeIn(five))
            self.play(TransformFromCopy(long[0], expr[0]), TransformFromCopy(long[1], expr[1]),
                      FadeTransform(long[2].copy(), expr[2]), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(FadeIn(expr_box), run_time=1)

        wrong = VGroup(
            MathTex(r"0{,}94 \cdot 5 = 4{,}7", font_size=46, color=RED),
            Text("ganger med 4,7", font_size=26, color=RED),
        ).arrange(DOWN, buff=0.2)
        right = VGroup(
            MathTex(r"0{,}94^5", font_size=46, color=GREEN),
            Text("0,94 brukt fem ganger", font_size=26, color=GREEN),
        ).arrange(DOWN, buff=0.2)
        VGroup(wrong, right).arrange(RIGHT, buff=2.0).next_to(expr_box, DOWN, 0.6)
        calc = Text("Med kalkulator: omtrent 499 055 kr", font_size=28, color=MUTED).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            f"{mark('wrong')}Pass på at du ikke skriver null komma ni fire ganger fem. Det er fire komma sju, og da "
            "blir båten verdt over tre millioner kroner. Den skulle jo falle i verdi. "
            f"{mark('right')}Eksponenten fem betyr at null komma ni fire brukes fem ganger. "
            f"{mark('calc')}Oppgaven ber bare om et uttrykk, så du trenger ikke regne det ut. Med kalkulator blir "
            "det omtrent fire hundre og nittini tusen kroner."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.4)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.2)
            self.wait_until_bookmark("calc")
            self.play(FadeIn(calc))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(RULE, font_size=72).shift(UP * 1.4)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Gjør om prosenten: 20 % ned gir 0,80, og 8 % ned gir 0,92", font_size=28),
            Text("2. Ny verdi = gammel verdi · vekstfaktor", font_size=28),
            Text("3. Ved nedgang ligger vekstfaktoren mellom 0 og 1", font_size=28),
            Text("4. Samme nedgang flere år på rad: skriv vekstfaktoren som en potens", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: synker noe med p prosent, er vekstfaktoren én minus p delt på hundre. "
            "Tjue prosent ned gir null komma åtte null, og åtte prosent ned gir null komma ni to. "
            "Gang den gamle verdien med vekstfaktoren, så får du den nye. Ved nedgang ligger vekstfaktoren mellom "
            "null og én. Og kommer den samme nedgangen flere år på rad, skriver du den som en potens. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
