"""Potensreglene · Matematikk 1P · Tall og potenser · Potenser. The first topic-family video: one chapter per rule.

Content: server/knowledge_base/1p/tall-og-potenser/potenser.md, the rules «Produkt med samme grunntall»,
«Brøk med samme grunntall», «Potens av en potens» and «Potens av et produkt» (one chapter each, see RULES),
plus the key point «Reglene gjelder bare når grunntallet er det samme». «Null og negative eksponenter» has its
own video (null_og_negative_eksponenter.py), so the exam chapter only points to it.
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 1, oppgave 3, Utdanningsdirektoratet, PDF page 13
(bokmål): «Regn ut 250 000 000 · 0,000 008».
The solutions are our own. Checked with sympy: hook 2³ · 2⁴ = 2 · 2 · 2 · 2 · 2 · 2 · 2 = 2⁷ (3 + 4 = 7);
2³ · 2² = 2³⁺² = 2⁵ = 32 = 8 · 4; a³ · a² = (a · a · a)(a · a) = a⁵; 10⁴ · 10³ = 10⁷; 3⁵/3² = 3⁵⁻² = 3³ = 27
= 3 · 3 · 3; a⁵/a² = a · a · a = a³; 10⁵/10⁷ = 10⁵⁻⁷ = 10⁻² = 0,01; (2³)² = 2³ · 2³ = 2³˙² = 2⁶ = 64 = 8²;
(a²)³ = a² · a² · a² = (a · a)(a · a)(a · a) = a⁶; 1 km² = (10³)² m² = 10⁶ m²; (2 · 5)³ = 2³ · 5³ = 8 · 125 = 1000
= 10³; (ab)³ = ab · ab · ab = a³b³; (3 · 10⁴)² = 3² · (10⁴)² = 9 · 10⁸;
mistakes: 2⁶ = 64 ≠ 32; 2³ · 3² = 8 · 9 = 72 and 6⁵ = 7776; (2 · 5)² = 2² · 5² = 4 · 25 = 100;
(2 + 5)² = 7² = 49 and 2² + 5² = 4 + 25 = 29; exam: 250 000 000 = 2,5 · 10⁸, 0,000 008 = 8 · 10⁻⁶,
10⁻⁶ = 1/10⁶, 2,5 · 8 = 20, 8 + (−6) = 2, 20 · 10² = 20 · 100 = 2000 = 250 000 000 · 0,000 008.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1p/potenser/potensreglene.py Potensreglene preview
With voice:            ./render.sh scenes/1p/potenser/potensreglene.py Potensreglene
Final:                 ./render.sh scenes/1p/potenser/potensreglene.py Potensreglene final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)

from enkel.chapters import Chapters
from enkel.theme import ACCENT, FG, FILL, GREEN, LINE, MUTED, RED, end_card, logo
from enkel.voice import VIDEO_DIR, VoiceoverScene, speech_service

TITLE = "Potensreglene: regn med potenser | 1P matematikk"
TOPIC_URL = "enkellaering.no/pensum/1p/tall-og-potenser/potenser"
AGENDA = [
    "Produkt med samme grunntall",
    "Brøk med samme grunntall",
    "Potens av en potens",
    "Potens av et produkt",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Agenda title -> KB rule id (slug of the bullet label in potenser.md): each rule's «Se video» links to its chapter.
RULES = {
    "Produkt med samme grunntall": "produkt-med-samme-grunntall",
    "Brøk med samme grunntall": "brok-med-samme-grunntall",
    "Potens av en potens": "potens-av-en-potens",
    "Potens av et produkt": "potens-av-et-produkt",
}
assert list(RULES) == AGENDA[:4], "each RULES key must be the agenda title of the chapter that teaches it"
CARDS = [
    r"a^m \cdot a^n = a^{m+n}",
    r"\frac{a^m}{a^n} = a^{m-n}",
    r"\left(a^m\right)^n = a^{m \cdot n}",
    r"(a \cdot b)^n = a^n \cdot b^n",
]


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def card(i: int, size: int = 56) -> VGroup:
    """Rule i on a yellow card: the box, then the formula."""
    f = MathTex(CARDS[i], font_size=size)
    box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
    return VGroup(box, f)


def strike(glyph: Mobject) -> Line:
    """A slash through one cancelled factor."""
    return Line(glyph.get_corner(DL) + [-0.06, -0.06, 0], glyph.get_corner(UR) + [0.06, 0.06, 0],
                color=ACCENT, stroke_width=5)


class Potensreglene(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.product()
        self.quotient()
        self.power_of_power()
        self.power_of_product()
        self.mistakes()
        self.exam_task()
        self.summary()
        end_card(self)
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

    # --- intro: 2³ · 2⁴ written out, the factors pushed together, then the agenda -------------

    def intro(self):
        # «{?}», not «?»: TeX puts no space between «=» and a bare ?
        top = MathTex("2^3", r"\cdot", "2^4", "=", "{?}", font_size=96).move_to(LEFT * 3.4 + UP * 1.7)
        top[4].set_color(ACCENT)
        title = fit(Text("Potensreglene", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1P · Potenser", font_size=26, color=MUTED)
        right = VGroup(title, sub).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.5 + UP * 1.7)
        brand = logo(1.1).to_corner(DR, buff=0.3)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(top, right, brand)

        together = MathTex(r"2 \cdot 2 \cdot 2", r"\cdot", r"2 \cdot 2 \cdot 2 \cdot 2", font_size=64)
        together.move_to(LEFT * 3.4 + DOWN * 0.5)
        three, dot, four = (m.copy() for m in together)
        three.shift(LEFT * 0.5)
        four.shift(RIGHT * 0.5)
        braces = VGroup(Brace(three, DOWN, buff=0.15, color=MUTED), Brace(four, DOWN, buff=0.15, color=MUTED))
        counts = VGroup(*(Text(f"{n} faktorer", font_size=26, color=MUTED).next_to(b, DOWN, 0.1)
                          for n, b in zip((3, 4), braces)))
        brace7 = Brace(together, DOWN, buff=0.15, color=MUTED)
        count7 = Text("7 faktorer", font_size=26, color=ACCENT).next_to(brace7, DOWN, 0.1)
        seven = MathTex("2^7", font_size=96, color=ACCENT).move_to(top[4]).align_to(top[4], LEFT).align_to(top[4], DOWN)
        question = VGroup(
            Text("Må du gange ut alt,", font_size=36),
            Text("eller finnes det en snarvei?", font_size=36, color=ACCENT),
        ).arrange(DOWN, buff=0.18).next_to(right, DOWN, 1.0)
        with self.voiceover(
            "Hva er to i tredje ganger to i fjerde? "
            f"{mark('out')}Skriv ut faktorene. To i tredje er tre toere ganget sammen, og to i fjerde er fire "
            f"toere. {mark('join')}Skyv dem sammen og tell: sju toere. Svaret er to i sjuende. "
            f"{mark('q')}Men må du gange ut alt hver gang, eller finnes det en snarvei? Det finnes det. Faktisk "
            "fire, én for hver potensregel."
        ):
            self.play(Indicate(top, color=ACCENT, scale_factor=1.06), run_time=1.2)
            self.wait_until_bookmark("out")
            self.play(TransformFromCopy(top[0], three), FadeIn(dot), TransformFromCopy(top[2], four), run_time=1.2)
            self.play(*(GrowFromCenter(b) for b in braces), FadeIn(counts), run_time=0.8)
            self.wait_until_bookmark("join")
            self.play(
                three.animate.move_to(together[0]), dot.animate.move_to(together[1]),
                four.animate.move_to(together[2]), ReplacementTransform(braces, brace7),
                ReplacementTransform(counts, count7), run_time=1.2,
            )
            self.play(ReplacementTransform(top[4], seven), run_time=0.8)
            self.wait_until_bookmark("q")
            self.play(FadeIn(question, shift=UP * 0.2), run_time=0.8)

        # The agenda: times come from the previous render (see enkel/chapters.py). All rows show at once,
        # dimmed; each lights up as it is read.
        names = VGroup(*(Text(t, font_size=30, color=MUTED) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        times = VGroup()
        for name, t in zip(names, AGENDA):
            time = Text(self.chapters.shown(t) or "–:––", font_size=30, color=LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.45), 6.3)
        agenda.move_to(RIGHT * 3.3)
        rows = list(zip(times, names))
        x0, x1 = times.get_left()[0] - 0.2, names.get_right()[0] + 0.2
        pitch = names[0].get_y() - names[1].get_y()
        light = RoundedRectangle(width=x1 - x0, height=pitch * 0.92, corner_radius=0.1, stroke_width=0,
                                 fill_color=FILL, fill_opacity=1).set_z_index(-1)

        def spot(i: int) -> list[float]:
            return [(x0 + x1) / 2, VGroup(*rows[i]).get_y(), 0]

        with self.voiceover(
            f"Vi tar én regel om gangen. {mark('r1')}Først produkt med samme grunntall, {mark('r2')}så brøk med "
            f"samme grunntall. {mark('r3')}Deretter potens av en potens {mark('r4')}og potens av et produkt. "
            f"{mark('r5')}Så ser vi på de vanligste feilene, {mark('r6')}løser en ekte eksamensoppgave "
            f"{mark('r7')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(Group(top[:4], seven, three, dot, four, brace7, count7, question, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2), FadeIn(VGroup(times, names), shift=LEFT * 0.2),
            )
            for i, (tm, nm) in enumerate(rows):
                self.wait_until_bookmark(f"r{i + 1}")
                move = FadeIn(light.move_to(spot(i))) if i == 0 else light.animate.move_to(spot(i))
                self.play(move, tm.animate.set_color(ACCENT), nm.animate.set_color(FG), run_time=0.4)
        self.play(FadeOut(light), run_time=0.4)
        self.wait(0.4)
        self.clear()

    # --- 1 · produkt med samme grunntall --------------------------------------------------------

    def product(self):
        self.section(1)
        rule = card(0).move_to(UP * 2.0)
        ex = MathTex(r"2^3 \cdot 2^2", "=", "2^{3+2}", "=", "2^5", "=", "32", font_size=64)
        chk = MathTex(r"8 \cdot 4 = 32", font_size=44, color=MUTED)
        VGroup(ex, chk).arrange(RIGHT, buff=1.2).move_to(UP * 0.45)
        ex[2][1:].set_color(ACCENT)  # the exponent 3 + 2, after the base
        ex[6].set_color(ACCENT)
        why = MathTex(r"a^3 \cdot a^2", "=", r"(a \cdot a \cdot a) \cdot (a \cdot a)", "=", "a^5", font_size=56)
        why.move_to(DOWN * 1.1)
        brace = Brace(why[2], DOWN, buff=0.12, color=MUTED)
        count = Text("5 faktorer", font_size=26, color=MUTED).next_to(brace, DOWN, 0.1)
        ten = MathTex(r"10^4 \cdot 10^3 = 10^{4+3} = 10^7", font_size=44, color=MUTED).move_to(DOWN * 3.1)
        with self.voiceover(
            "Den første regelen er snarveien fra starten. "
            f"{mark('rule')}Ganger du to potenser med samme grunntall, legger du sammen eksponentene: a opphøyd i "
            "m ganger a opphøyd i n er a opphøyd i m pluss n."
        ):
            self.play(FadeIn(rule[0]), Write(rule[1]), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(Indicate(rule[1][0][-3:], color=ACCENT, scale_factor=1.2), run_time=1.2)

        with self.voiceover(
            f"{mark('ex')}Et eksempel: to i tredje ganger to i andre. {mark('add')}Grunntallet er to i begge, så du "
            f"legger sammen eksponentene. Tre pluss to er fem. {mark('val')}Det gir to i femte, som er trettito. "
            f"{mark('chk')}Sjekk: åtte ganger fire er også trettito."
        ):
            self.play(Write(ex[0]), run_time=1)
            self.wait_until_bookmark("add")
            self.play(Write(ex[1:3]), run_time=1.2)
            self.wait_until_bookmark("val")
            self.play(Write(ex[3:]), run_time=1.5)
            self.wait_until_bookmark("chk")
            self.play(FadeIn(chk, shift=LEFT * 0.2))

        with self.voiceover(
            f"{mark('why')}Hvorfor virker det? {mark('aaa')}a i tredje er a ganger a ganger a, og a i andre er a "
            f"ganger a. {mark('count')}Til sammen står det fem a-er ganget med hverandre, altså a i femte. "
            f"{mark('sum')}Eksponenten teller faktorene, og derfor legger du sammen."
        ):
            self.play(Write(why[0]))
            self.wait_until_bookmark("aaa")
            self.play(Write(why[1:3]), run_time=2)
            self.wait_until_bookmark("count")
            self.play(GrowFromCenter(brace), FadeIn(count), run_time=0.8)
            self.play(Write(why[3:]))
            self.wait_until_bookmark("sum")
            self.play(Indicate(count, color=ACCENT))

        with self.voiceover(
            f"{mark('ten')}Det samme gjelder tierpotenser. Ti i fjerde ganger ti i tredje er ti i sjuende. Det får "
            "du bruk for i eksamensoppgaven senere."
        ):
            self.play(Write(ten), run_time=1.5)
        self.clear()

    # --- 2 · brøk med samme grunntall ------------------------------------------------------------

    def quotient(self):
        self.section(2)
        rule = card(1, 52).move_to(UP * 1.95)
        cond = MathTex(r"a \neq 0", font_size=36, color=MUTED).next_to(rule, RIGHT, 0.5)
        ex = MathTex(r"\frac{3^5}{3^2}", "=", "3^{5-2}", "=", "3^3", "=", "27", font_size=60)
        chk = MathTex(r"3 \cdot 3 \cdot 3 = 27", font_size=44, color=MUTED)
        VGroup(ex, chk).arrange(RIGHT, buff=1.2).move_to(UP * 0.1)
        ex[2][1:].set_color(ACCENT)
        ex[6].set_color(ACCENT)
        num = MathTex(r"a \cdot a \cdot a \cdot a \cdot a", font_size=52)
        den = MathTex(r"a \cdot a", font_size=52)
        bar = Line(LEFT * (num.width / 2 + 0.08), RIGHT * (num.width / 2 + 0.08), color=FG, stroke_width=3)
        frac = VGroup(num, bar, den).arrange(DOWN, buff=0.14)
        lhs = MathTex(r"\frac{a^5}{a^2}", "=", font_size=52)
        rhs = MathTex("=", r"a \cdot a \cdot a", "=", "a^3", font_size=52)
        VGroup(lhs, frac, rhs).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.0)
        # the last two a's over the bar cancel the two under it (glyphs: a · a · a · a · a and a · a)
        pairs = [(strike(num[0][6]), strike(den[0][0])), (strike(num[0][8]), strike(den[0][2]))]
        with self.voiceover(
            "Den andre regelen gjelder brøker. "
            f"{mark('rule')}Deler du to potenser med samme grunntall, trekker du fra eksponentene: a opphøyd i m "
            f"delt på a opphøyd i n er a opphøyd i m minus n. {mark('cond')}Grunntallet kan ikke være null, for du "
            "kan ikke dele på null."
        ):
            self.play(FadeIn(rule[0]), Write(rule[1]), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(Indicate(rule[1][0][-3:], color=ACCENT, scale_factor=1.2), run_time=1.2)
            self.wait_until_bookmark("cond")
            self.play(FadeIn(cond, shift=LEFT * 0.2))

        with self.voiceover(
            f"{mark('ex')}Et eksempel: tre i femte delt på tre i andre. {mark('sub')}Fem minus to er tre, "
            f"{mark('val')}så svaret er tre i tredje. {mark('chk')}Og tre ganger tre ganger tre er tjuesju."
        ):
            self.play(Write(ex[0]), run_time=1)
            self.wait_until_bookmark("sub")
            self.play(Write(ex[1:3]), run_time=1.2)
            self.wait_until_bookmark("val")
            self.play(Write(ex[3:]), run_time=1.5)
            self.wait_until_bookmark("chk")
            self.play(FadeIn(chk, shift=LEFT * 0.2))

        with self.voiceover(
            f"{mark('why')}Hvorfor? {mark('write')}Skriv ut faktorene. Over brøkstreken står fem a-er, og under står "
            f"to. {mark('cancel')}Hver a under brøkstreken stryker én a over. {mark('left')}Da er det tre a-er igjen, "
            "altså a i tredje. Fem minus to er tre."
        ):
            self.play(Write(lhs[0]))
            self.wait_until_bookmark("write")
            self.play(Write(lhs[1]), Write(num), Create(bar), Write(den), run_time=2)
            self.wait_until_bookmark("cancel")
            for up, down in pairs:
                self.play(Create(up), Create(down), run_time=0.6)
            self.wait_until_bookmark("left")
            self.play(Write(rhs), run_time=1.5)

        self.clear()

        self.heading(2)
        top = MathTex(r"\frac{3^5}{3^2}", "=", "3^{5-2}", font_size=72).move_to(UP * 1.5)
        top[2][1:].set_color(ACCENT)
        order = Text("teller minus nevner", font_size=28, color=ACCENT).next_to(top, DOWN, 0.35)
        neg = MathTex(r"\frac{10^5}{10^7}", "=", "10^{5-7}", "=", "10^{-2}", "=", r"0{,}01", font_size=72)
        neg.move_to(DOWN * 1.2)
        neg.shift(RIGHT * (top[1].get_x() - neg[1].get_x()))  # the «=» signs line up
        neg[2][2:].set_color(ACCENT)  # the exponent 5 − 7, after the digits of 10
        VGroup(top, order, neg).set_x(0)
        other = Text("Negative eksponenter: se videoen «Null og negative eksponenter»", font_size=26, color=MUTED)
        other.to_edge(DOWN, buff=0.6)
        with self.voiceover(
            f"{mark('order')}Pass på rekkefølgen. Det er alltid eksponenten i telleren minus eksponenten i nevneren. "
            f"{mark('neg')}Det gjelder også når nevneren har den største eksponenten. Ti i femte delt på ti i sjuende "
            f"er ti i fem minus sju, {mark('val')}altså ti i minus andre, som er null komma null én. "
            f"{mark('video')}Negative eksponenter har vi en egen video om."
        ):
            self.play(Write(top), run_time=1.5)
            self.play(FadeIn(order, shift=UP * 0.15))
            self.wait_until_bookmark("neg")
            self.play(Write(neg[:3]), run_time=1.5)
            self.wait_until_bookmark("val")
            self.play(Write(neg[3:]), run_time=1.5)
            self.wait_until_bookmark("video")
            self.play(FadeIn(other))
        self.clear()

    # --- 3 · potens av en potens -----------------------------------------------------------------

    def power_of_power(self):
        self.section(3)
        rule = card(2).move_to(UP * 2.0)
        ex = MathTex(r"\left(2^3\right)^2", "=", r"2^3 \cdot 2^3", "=", r"2^{3 \cdot 2}", "=", "2^6", "=", "64",
                     font_size=60)
        chk = MathTex(r"8^2 = 64", font_size=44, color=MUTED)
        fit(VGroup(ex, chk).arrange(RIGHT, buff=1.0), config.frame_width - 1.0).move_to(UP * 0.4)
        ex[4][1:].set_color(ACCENT)
        ex[8].set_color(ACCENT)
        why = MathTex(r"\left(a^2\right)^3", "=", r"a^2 \cdot a^2 \cdot a^2", "=",
                      r"(a \cdot a) \cdot (a \cdot a) \cdot (a \cdot a)", "=", "a^6", font_size=50)
        fit(why, config.frame_width - 1.0).move_to(DOWN * 1.2)
        groups = why[4]  # ( a · a ) · ( a · a ) · ( a · a ): each group is 5 glyphs
        braces = VGroup(*(Brace(groups[i:i + 5], DOWN, buff=0.1, color=MUTED) for i in (0, 6, 12)))
        twos = VGroup(*(MathTex("2", font_size=32, color=MUTED).next_to(b, DOWN, 0.08) for b in braces))
        km = MathTex(r"1\ \text{km}^2 = \left(10^3\right)^2\ \text{m}^2 = 10^6\ \text{m}^2", font_size=42,
                     color=MUTED).move_to(DOWN * 3.15)
        with self.voiceover(
            "Den tredje regelen gjelder en potens som står i en ny potens. "
            f"{mark('rule')}a opphøyd i m, alt opphøyd i n, er a opphøyd i m ganger n. Her ganger du eksponentene."
        ):
            self.play(FadeIn(rule[0]), Write(rule[1]), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(Indicate(rule[1][0][-3:], color=ACCENT, scale_factor=1.2), run_time=1.2)

        with self.voiceover(
            f"{mark('ex')}Se på to i tredje, alt i andre. {mark('two')}Å opphøye i andre betyr å gange med seg selv, "
            f"så det er to i tredje ganger to i tredje. {mark('mul')}Tre ganger to er seks, {mark('val')}og to i "
            f"sjette er sekstifire. {mark('chk')}Sjekk: to i tredje er åtte, og åtte i andre er sekstifire."
        ):
            self.play(Write(ex[0]), run_time=1)
            self.wait_until_bookmark("two")
            self.play(Write(ex[1:3]), run_time=1.2)
            self.wait_until_bookmark("mul")
            self.play(Write(ex[3:5]), run_time=1)
            self.wait_until_bookmark("val")
            self.play(Write(ex[5:]), run_time=1.2)
            self.wait_until_bookmark("chk")
            self.play(FadeIn(chk, shift=LEFT * 0.2))

        with self.voiceover(
            f"{mark('why')}Hvorfor ganger du? {mark('write')}Ta a i andre, alt i tredje. Det er a i andre tre ganger "
            f"etter hverandre. {mark('groups')}Skriv ut hver av dem: hver gruppe har to a-er, og det er tre grupper. "
            f"{mark('count')}Tre ganger to er seks faktorer, altså a i sjette."
        ):
            self.play(Write(why[0]))
            self.wait_until_bookmark("write")
            self.play(Write(why[1:3]), run_time=1.5)
            self.wait_until_bookmark("groups")
            self.play(Write(why[3:5]), run_time=1.8)
            self.play(*(GrowFromCenter(b) for b in braces), FadeIn(twos), run_time=0.8)
            self.wait_until_bookmark("count")
            self.play(Write(why[5:]), run_time=1)

        with self.voiceover(
            f"{mark('cmp')}Sammenlign med den første regelen. Står potensene ganget ved siden av hverandre, legger du "
            "sammen. Står en potens inni en annen potens, ganger du."
        ):
            self.play(Indicate(ex[2], color=ACCENT, scale_factor=1.1), run_time=1.2)
            self.play(Indicate(ex[0], color=ACCENT, scale_factor=1.1), run_time=1.2)

        with self.voiceover(
            f"{mark('km')}Regelen dukker opp når du regner om enheter. En kilometer er ti i tredje meter. Da er en "
            "kvadratkilometer ti i tredje, alt i andre, altså ti i sjette kvadratmeter."
        ):
            self.play(Write(km), run_time=2)
        self.clear()

    # --- 4 · potens av et produkt ----------------------------------------------------------------

    def power_of_product(self):
        self.section(4)
        rule = card(3).move_to(UP * 2.0)
        ex = MathTex(r"(2 \cdot 5)^3", "=", r"2^3 \cdot 5^3", "=", r"8 \cdot 125", "=", "1000", font_size=60)
        ex.move_to(UP * 0.55)
        ex[6].set_color(ACCENT)
        chk = MathTex(r"2 \cdot 5 = 10 \qquad 10^3 = 1000", font_size=40, color=MUTED).next_to(ex, DOWN, 0.35)
        line1 = MathTex(r"(a \cdot b)^3", "=", r"(a \cdot b) \cdot (a \cdot b) \cdot (a \cdot b)", font_size=50)
        line2 = MathTex("=", r"a \cdot a \cdot a \cdot b \cdot b \cdot b", "=", r"a^3 \cdot b^3", font_size=50)
        line1.move_to(DOWN * 1.35)
        line2.next_to(line1, DOWN, 0.4)
        line2.shift(RIGHT * (line1[1].get_x() - line2[0].get_x()))  # the «=» signs line up
        line1[0][1].set_color(ACCENT)
        a_src, b_src = (1, 7, 13), (3, 9, 15)  # where a and b sit in ( a · b ) · ( a · b ) · ( a · b )
        a_dst, b_dst = (0, 2, 4), (6, 8, 10)  # and in a · a · a · b · b · b
        for i in a_src:
            line1[2][i].set_color(ACCENT)
        for i in a_dst:
            line2[1][i].set_color(ACCENT)
        line2[3][0].set_color(ACCENT)
        std = MathTex(r"\left(3 \cdot 10^4\right)^2 = 3^2 \cdot \left(10^4\right)^2 = 9 \cdot 10^8", font_size=42,
                      color=MUTED).move_to(DOWN * 3.25)
        with self.voiceover(
            "Den fjerde regelen gjelder et produkt i en parentes. "
            f"{mark('rule')}a ganger b, alt opphøyd i n, er a opphøyd i n ganger b opphøyd i n. Hver faktor i "
            "parentesen får eksponenten."
        ):
            self.play(FadeIn(rule[0]), Write(rule[1]), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(Indicate(rule[1][0][-5:], color=ACCENT, scale_factor=1.15), run_time=1.2)

        with self.voiceover(
            f"{mark('ex')}Et eksempel: to ganger fem, alt i tredje. {mark('split')}Det er to i tredje ganger fem i "
            f"tredje, {mark('calc')}altså åtte ganger hundre og tjuefem, som er tusen. {mark('chk')}Sjekk: to ganger "
            "fem er ti, og ti i tredje er tusen."
        ):
            self.play(Write(ex[0]), run_time=1)
            self.wait_until_bookmark("split")
            self.play(Write(ex[1:3]), run_time=1.2)
            self.wait_until_bookmark("calc")
            self.play(Write(ex[3:]), run_time=1.5)
            self.wait_until_bookmark("chk")
            self.play(FadeIn(chk, shift=UP * 0.15))

        with self.voiceover(
            f"{mark('why')}Hvorfor? {mark('write')}a ganger b, alt i tredje, er a ganger b tre ganger etter "
            f"hverandre. {mark('sort')}Når du bare ganger, kan du bytte rekkefølgen på faktorene. Samle alle a-ene "
            f"for seg og alle b-ene for seg. {mark('done')}Da står det tre a-er og tre b-er: a i tredje ganger b i "
            "tredje."
        ):
            self.play(Write(line1[0]))
            self.wait_until_bookmark("write")
            self.play(Write(line1[1:]), run_time=2)
            self.wait_until_bookmark("sort")
            dots = line2[1][1::2]
            self.play(
                FadeIn(line2[0]),
                *(TransformFromCopy(line1[2][s], line2[1][d]) for s, d in zip(a_src + b_src, a_dst + b_dst)),
                FadeIn(dots), run_time=2,
            )
            self.wait_until_bookmark("done")
            self.play(Write(line2[2:]), run_time=1.2)

        with self.voiceover(
            f"{mark('std')}Regelen brukes mye med standardform. Tre ganger ti i fjerde, alt i andre, er tre i andre "
            "ganger ti i fjerde, alt i andre. Det er ni ganger ti i åttende."
        ):
            self.play(Write(std), run_time=2.5)

        with self.voiceover(
            f"{mark('only')}Legg merke til ordet produkt. Regelen gjelder bare når det står ganger inne i "
            "parentesen. Det kommer vi tilbake til nå."
        ):
            self.play(Indicate(rule[1][0][2], color=ACCENT, scale_factor=1.4), run_time=1.2)
        self.clear()

    # --- 5 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(5)
        given = VGroup(Text("Regn ut", font_size=30, color=MUTED), MathTex(r"2^3 \cdot 2^2", font_size=44, color=MUTED))
        given.arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.3)
        wrong = MathTex(r"2^3 \cdot 2^2 = 2^{3 \cdot 2} = 2^6 = 64", font_size=64, color=RED).shift(UP * 0.9)
        no = Text("ikke gang eksponentene", font_size=28, color=RED).next_to(wrong, DOWN, 0.3)
        right = MathTex(r"2^3 \cdot 2^2 = 2^{3+2} = 2^5 = 32", font_size=64, color=GREEN).shift(DOWN * 1.1)
        tip = VGroup(
            Text("Eksponentene ganger du bare ved potens av en potens:", font_size=26, color=MUTED),
            MathTex(r"\left(2^3\right)^2 = 2^6 = 64", font_size=40, color=MUTED),
        ).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.6)
        fit(tip, config.frame_width - 1.2)
        with self.voiceover(
            "Den første feilen er å gange eksponentene når du skal legge dem sammen. "
            f"{mark('wrong')}To i tredje ganger to i andre er ikke to i sjette, som er sekstifire. "
            f"{mark('right')}Det er to i femte, trettito. {mark('tip')}Du ganger eksponentene bare når en potens står "
            "i en ny potens, som to i tredje, alt i andre. Der er sekstifire riktig."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.5)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeIn(no))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.5)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(5)
        given = VGroup(Text("Regn ut", font_size=30, color=MUTED), MathTex(r"2^3 \cdot 3^2", font_size=44, color=MUTED))
        given.arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.3)
        wrong = MathTex(r"2^3 \cdot 3^2 = 6^5", font_size=72, color=RED)
        far = MathTex(r"6^5 = 7776", font_size=44, color=RED)
        VGroup(wrong, far).arrange(RIGHT, buff=1.0).shift(UP * 0.9)
        no = Text("ulike grunntall kan ikke slås sammen", font_size=28, color=RED).next_to(wrong, DOWN, 0.3)
        no.set_x(0)
        right = MathTex(r"2^3 \cdot 3^2 = 8 \cdot 9 = 72", font_size=72, color=GREEN).shift(DOWN * 1.1)
        tip = Text("Potensreglene gjelder bare når grunntallet er det samme", font_size=28, color=MUTED)
        tip.to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Den andre feilen er å slå sammen potenser med ulike grunntall. "
            f"{mark('wrong')}To i tredje ganger tre i andre er ikke seks i femte. {mark('far')}Seks i femte er sju "
            f"tusen sju hundre og syttiseks. {mark('right')}Regn ut hver potens for seg: åtte "
            f"ganger ni er syttito. {mark('tip')}Potensreglene gjelder bare når grunntallet er det samme."
        ):
            self.play(FadeIn(given))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.2)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeIn(no))
            self.wait_until_bookmark("far")
            self.play(FadeIn(far, shift=LEFT * 0.2))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.5)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(5)
        prod = MathTex(r"(2 \cdot 5)^2 = 2^2 \cdot 5^2 = 4 \cdot 25 = 100", font_size=56).shift(UP * 1.9)
        works = Text("ganger i parentesen: regelen virker", font_size=26, color=MUTED).next_to(prod, DOWN, 0.25)
        wrong = MathTex(r"(2 + 5)^2 = 2^2 + 5^2 = 29", font_size=56, color=RED).shift(DOWN * 0.1)
        no = Text("pluss i parentesen: regelen virker ikke", font_size=26, color=RED).next_to(wrong, DOWN, 0.25)
        right = MathTex(r"(2 + 5)^2 = 7^2 = 49", font_size=56, color=GREEN).shift(DOWN * 2.0)
        tip = Text("Regelen gjelder bare for produkter, ikke for summer", font_size=28, color=MUTED)
        tip.to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Den tredje feilen handler om parenteser. "
            f"{mark('prod')}Med ganger i parentesen virker regelen: to ganger fem, alt i andre, er fire ganger "
            f"tjuefem, altså hundre. {mark('wrong')}Men med pluss virker den ikke. To pluss fem, alt i andre, er ikke "
            f"to i andre pluss fem i andre, som blir tjueni. {mark('right')}Regn ut parentesen først: to pluss fem er "
            f"sju, og sju i andre er førtini. {mark('tip')}Regelen gjelder bare for produkter, aldri for summer."
        ):
            self.play(Write(prod), run_time=1.5)
            self.play(FadeIn(works))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.5)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)), FadeIn(no))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.2)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 6 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(6)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 1 · Oppgave 3", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = Text("Regn ut", font_size=34)
        number = MathTex(r"250\,000\,000 \cdot 0{,}000\,008", font_size=72)
        content = VGroup(task, number).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        number.shift(RIGHT * 1.0)  # indented under «Regn ut», as on the paper
        frame = SurroundingRectangle(content, color=LINE, buff=0.5, corner_radius=0.1, fill_color=FILL,
                                     fill_opacity=0.25)
        VGroup(frame, content).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. Den står i del én, så du har ikke kalkulator. "
            f"{mark('task')}Regn ut to hundre og femti millioner ganger null komma null null null null null åtte. "
            f"{mark('pause')}Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=1)
            self.play(Write(number), run_time=2)
        self.wait(1)
        self.clear()

        self.heading(6)
        big = MathTex(r"250\,000\,000", "=", r"2{,}5 \cdot 10^8", font_size=60)
        small = MathTex(r"0{,}000\,008", "=", r"8 \cdot 10^{-6}", font_size=60)
        VGroup(big, small).arrange(DOWN, buff=0.9)
        small.shift(RIGHT * (big[1].get_x() - small[1].get_x()))  # the «=» signs line up
        VGroup(big, small).move_to(UP * 1.0)
        big[2].set_color(ACCENT)
        small[2].set_color(ACCENT)
        hints = VGroup(
            Text("komma 8 plasser til venstre", font_size=24, color=MUTED),
            Text("komma 6 plasser til høyre", font_size=24, color=MUTED),
        )
        for hint, row in zip(hints, (big, small)):
            hint.next_to(VGroup(big, small), RIGHT, 0.6).set_y(row.get_y())
        neg = VGroup(
            MathTex(r"10^{-6}", font_size=40, color=MUTED),
            Text("betyr delt på 10 seks ganger", font_size=28, color=MUTED),
        ).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.7)
        other = Text("Mer om dette: videoen «Null og negative eksponenter»", font_size=26, color=ACCENT)
        other.next_to(neg, DOWN, 0.45)
        allw = VGroup(big, small, hints)
        if allw.width > config.frame_width - 1.0:
            allw.width = config.frame_width - 1.0
        allw.set_x(0)
        with self.voiceover(
            "Trikset er å skrive begge tallene med tierpotenser. "
            f"{mark('big')}To hundre og femti millioner er to komma fem ganger ti i åttende. Kommaet flytter seg åtte "
            f"plasser. {mark('small')}Og null komma null null null null null åtte er åtte ganger ti i minus sjette. "
            f"{mark('neg')}Ti i minus sjette betyr delt på ti seks ganger. Det har vi en egen video om."
        ):
            self.play(Write(big[0]), run_time=1)
            self.wait_until_bookmark("big")
            self.play(Write(big[1:]), FadeIn(hints[0]), run_time=1.2)
            self.wait_until_bookmark("small")
            self.play(Write(small), FadeIn(hints[1]), run_time=1.5)
            self.wait_until_bookmark("neg")
            self.play(FadeIn(neg))
            self.play(FadeIn(other, shift=UP * 0.15))
        self.clear()

        self.heading(6)
        first = MathTex(r"250\,000\,000 \cdot 0{,}000\,008", "=", r"2{,}5 \cdot 10^8 \cdot 8 \cdot 10^{-6}",
                        font_size=52)
        rest = [MathTex("=", body, font_size=52) for body in (
            r"2{,}5 \cdot 8 \cdot 10^8 \cdot 10^{-6}",
            r"20 \cdot 10^{8 + (-6)}",
            r"20 \cdot 10^2",
            r"20 \cdot 100",
            "2000",
        )]
        steps = VGroup(first, *rest).arrange(DOWN, buff=0.32)
        for line in rest:
            line.shift(RIGHT * (first[1].get_x() - line[0].get_x()))  # the «=» signs line up
        steps.move_to(DOWN * 0.3).set_x(0)
        first[0].set_color(MUTED)
        rest[1][1][5:].set_color(ACCENT)  # the exponent 8 + (−6), after the glyphs 2 0 · 1 0
        rest[4][1].set_color(ACCENT)
        answer_box = SurroundingRectangle(rest[4][1], color=ACCENT, buff=0.08, corner_radius=0.08)
        with self.voiceover(
            f"Sett inn i oppgaven. {mark('order')}Nå bytter du rekkefølgen, så tallene står for seg og "
            f"tierpotensene for seg. {mark('mul')}To komma fem ganger åtte er tjue. {mark('exp')}Tierpotensene har "
            "samme grunntall, så du legger sammen eksponentene: åtte pluss minus seks er to. "
            f"{mark('val')}Det gir tjue ganger ti i andre, altså tjue ganger hundre. {mark('ans')}Svaret er to tusen."
        ):
            self.play(Write(first), run_time=2)
            self.wait_until_bookmark("order")
            self.play(Write(rest[0]), run_time=1.5)
            self.wait_until_bookmark("mul")
            self.play(Write(rest[1]), run_time=1.2)
            self.wait_until_bookmark("exp")
            self.play(Indicate(rest[1][1][5:], color=ACCENT, scale_factor=1.2), run_time=1.2)
            self.play(Write(rest[2]), run_time=1)
            self.wait_until_bookmark("val")
            self.play(Write(rest[3]), run_time=1)
            self.wait_until_bookmark("ans")
            self.play(Write(rest[4]), run_time=0.8)
            self.play(Create(answer_box))
        self.wait(1.5)  # the answer is the last word spoken: let it stand before the screen clears
        self.clear()

    # --- 7 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(7)
        cells = VGroup(*(
            VGroup(Text(AGENDA[i], font_size=24, color=MUTED), card(i, 48)).arrange(DOWN, buff=0.2)
            for i in range(4)
        ))
        cells.arrange_in_grid(rows=2, cols=2, buff=(1.2, 0.5), cell_alignment=UP).move_to(UP * 0.1)
        fit(cells, config.frame_width - 1.0)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            f"Kort oppsummert: {mark('s1')}Ganger du potenser med samme grunntall, legger du sammen eksponentene. "
            f"{mark('s2')}Deler du, trekker du fra. {mark('s3')}Står en potens i en ny potens, ganger du "
            f"eksponentene. {mark('s4')}Og står det et produkt i en parentes, får hver faktor eksponenten. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(LaggedStart(*(FadeIn(c, shift=UP * 0.15) for c in cells), lag_ratio=0.3), run_time=1.5)
            for i, c in enumerate(cells, 1):
                self.wait_until_bookmark(f"s{i}")
                self.play(Circumscribe(c[1], color=ACCENT, fade_out=True), run_time=1.2)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
