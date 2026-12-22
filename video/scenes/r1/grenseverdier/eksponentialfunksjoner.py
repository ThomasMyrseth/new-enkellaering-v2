"""Eksponentialfunksjoner · Matematikk R1 · Grenseverdier og kontinuitet · Grenseverdier og asymptoter.

Content: server/knowledge_base/r1/grenseverdier-og-kontinuitet/grenseverdier.md, rule «Eksponentialfunksjoner»
(lim e^(−x) = 0 for x → ∞ and lim e^x = 0 for x → −∞), with its examples 5 − 2e^(−x) → 5 and
100/(1 + 4e^(−0,5x)) → 100, and the topic's key points on horizontal asymptotes and on writing «= ∞».
Exam task: Eksamen R1 vår 2024 (REA3056, LK20), del 1, oppgave 3, Utdanningsdirektoratet, PDF page 11
(bokmål). The task is f(x) = e^(−x+1) (the whole −x + 1 is the exponent). The topic file rewrites it as
3 − e^(x−2); the video uses the original.
The solutions are our own. Every limit and number on screen was checked with sympy: e^(−x) → 0 and e^x → ∞
for x → ∞, e^x → 0 and e^(−x) → ∞ for x → −∞, e^(−x) = 1/e^x; e ≈ 2,72, e^5 ≈ 148, e^10 ≈ 22 026,
e^(−1) ≈ 0,37, e^(−5) ≈ 0,0067, e^(−10) ≈ 0,000045 > 0 and 1/22 026 ≈ 0,000045; 2x → −∞ so e^(2x) → 0
(x → −∞), −0,5x → −∞ so e^(−0,5x) → 0 (x → ∞), −x → ∞ so e^(−x) → ∞ (x → −∞); 5 − 2e^(−x) → 5 for
x → ∞ and → −∞ for x → −∞, f(0) = 3, f(2) ≈ 4,73, f(5) ≈ 4,99, f < 5 everywhere, f = 0 at
x = −ln 2,5 ≈ −0,92; 100/(1 + 4e^(−0,5x)) → 100 for x → ∞ and → 0 for x → −∞, g(0) = 20, 0 < g < 100;
exam: −x + 1 → −∞ for x → ∞ so f → 0, −x + 1 → ∞ for x → −∞ so f → ∞, e^(−x+1) = e · e^(−x), f(0) = e,
f(1) = 1, and f leaves the top of the axes (y = 8) at x = 1 − ln 8 ≈ −1,08.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

S=scenes/r1/grenseverdier/eksponentialfunksjoner.py
Draft (silent, free):  DRAFT=1 ELEVEN_API_KEY=invalid-on-purpose ./render.sh $S GrenseverdiEksponential preview
With voice:            ./render.sh $S GrenseverdiEksponential
Final:                 ./render.sh $S GrenseverdiEksponential final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it.
RULES = [r"\lim_{x \to \infty} e^{-x} = 0", r"\lim_{x \to -\infty} e^{x} = 0"]
TITLE = "Grenseverdier for eksponentialfunksjoner | R1 matematikk"  # the rule name alone says too little
TOPIC_URL = "enkellaering.no/pensum/r1/grenseverdier-og-kontinuitet/grenseverdier"
AGENDA = [
    "Hva skjer når x blir stor?",
    "Se på eksponenten",
    "Horisontale asymptoter",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
GRAPH_CENTER = LEFT * 3.4 + DOWN * 0.45  # the graph on the left, the algebra in a column on the right
RIGHT_X = 3.6


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def graph_axes(x_range, y_range, x_numbers, y_numbers, x_length=5.8, y_length=5.0, y_side=LEFT) -> Axes:
    """Axes numbered only where no curve or asymptote runs through the number."""
    axes = Axes(
        x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "decimal_number_config": {"num_decimal_places": 0}},  # «2», not «2.0»
    ).move_to(GRAPH_CENTER)
    axes.x_axis.add_numbers(x_numbers, font_size=22)
    axes.y_axis.add_numbers(y_numbers, font_size=22, direction=y_side)
    return axes


def hline(axes: Axes, b: float, color=ACCENT, x_from: float | None = None, x_to: float | None = None) -> DashedLine:
    x_lo, x_hi = axes.x_range[:2]
    return DashedLine(axes.c2p(x_lo if x_from is None else x_from, b), axes.c2p(x_hi if x_to is None else x_to, b),
                      color=color, stroke_width=4, dash_length=0.12)


def column(*items: Mobject, buff: float = 0.45, y: float = 0.0) -> VGroup:
    col = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)
    fit(col, 5.9)
    return col.move_to([RIGHT_X, y, 0])


def rules(font_size: float, buff: float) -> VGroup:
    return VGroup(*(MathTex(r, font_size=font_size) for r in RULES)).arrange(DOWN, buff=buff)


def rule_card(font_size: float = 44, buff: float = 0.35) -> VGroup:
    body = rules(font_size, buff)
    card = SurroundingRectangle(body, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
    return VGroup(card, body)


def baseline(row: VGroup) -> VGroup:
    """Put a row of Text and MathTex on one baseline: the bottom of each part's first glyph."""
    y = row[0][0].get_bottom()[1]
    for part in row[1:]:
        first = part[0][0] if isinstance(part, MathTex) else part[0]
        part.shift(UP * (y - first.get_bottom()[1]))
    return row


class GrenseverdiEksponential(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_happens()
        self.look_at_exponent()
        self.asymptotes()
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

    def emx_picture(self) -> tuple[Axes, Mobject, Mobject]:
        """y = e^(−x) from x = −1 to 6. No 1 on the y-axis: the curve crosses it there."""
        axes = graph_axes([-1, 6, 1], [0, 3, 1], [1, 2, 3, 4, 5, 6], [2, 3], y_length=4.6)
        curve = axes.plot(lambda x: np.exp(-x), x_range=[-1, 6, 0.02], color=FG, stroke_width=5)
        label = MathTex(r"y = e^{-x}", font_size=36).next_to(axes.c2p(0.5, 1.6), RIGHT, 0.1)
        return axes, curve, label

    # --- intro: a point slides down towards the x-axis, then the agenda --------------------

    def intro(self):
        axes, curve, curve_label = self.emx_picture()
        asym = hline(axes, 0)
        asym_label = MathTex(r"y = 0", font_size=32, color=ACCENT).next_to(axes.c2p(6, 0), UP, 0.2).shift(LEFT * 0.3)
        path = axes.plot(lambda x: np.exp(-x), x_range=[-0.6, 6, 0.02])
        dot = Dot(path.get_start(), radius=0.11, color=ACCENT).set_z_index(3)

        title = fit(Text("Eksponentialfunksjoner", font_size=56, weight=BOLD), 5.9)
        sub = fit(Text("Matematikk R1 · Grenseverdier og asymptoter", font_size=26, color=MUTED), 5.9)
        card = rule_card()
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to([RIGHT_X, 0.2, 0])
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, curve, curve_label, right, brand)

        with self.voiceover(
            "Hva skjer med e opphøyd i minus x når x blir større og større? "
            f"{mark('dot')}Følg punktet. Jo lenger til høyre det går, jo nærmere x-aksen kommer det, "
            f"{mark('never')}men det når den aldri. {mark('asym')}x-aksen er en horisontal asymptote, "
            f"{mark('rule')}og grenseverdien når x går mot uendelig, er null."
        ):
            self.add(dot)
            self.wait_until_bookmark("dot")
            self.play(MoveAlongPath(dot, path), run_time=4, rate_func=rate_functions.ease_in_out_sine)
            self.wait_until_bookmark("asym")
            self.play(Create(asym), FadeIn(asym_label), run_time=1.2)
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for nm, t in zip(names, AGENDA):
            shown = self.chapters.shown(t)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(nm, LEFT, 0.45)
            times.add(time.align_to(nm[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva som skjer med e opphøyd i x når x blir stor eller "
            f"veldig negativ. {mark('r2')}Så lærer du et triks: se på eksponenten. {mark('r3')}Vi finner "
            f"horisontale asymptoter, {mark('r4')}ser på feilene som koster poeng, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, curve, curve_label, asym, asym_label, dot, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, r in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva skjer når x blir stor ------------------------------------------------------

    def what_happens(self):
        self.section(1)
        cols = (-2.3, 0.0, 2.5)
        cells = [
            (r"x", r"e^{x}", r"e^{-x}"),
            ("1", r"\approx 2{,}72", r"\approx 0{,}37"),
            ("5", r"\approx 148", r"\approx 0{,}0067"),
            ("10", r"\approx 22\,026", r"\approx 0{,}000045"),
        ]
        table = VGroup()
        for i, row in enumerate(cells):
            table.add(VGroup(*(MathTex(c, font_size=44, color=MUTED if i == 0 else FG).move_to([x, -0.95 * i, 0])
                               for c, x in zip(row, cols))))
        rule = Line([-3.0, -0.48, 0], [3.9, -0.48, 0], color=AXIS, stroke_width=2)
        VGroup(table, rule).move_to(LEFT * 2.9 + DOWN * 0.3)
        why = VGroup(
            MathTex(r"e^{-x} = \frac{1}{e^{x}}", font_size=54),
            MathTex(r"e^{-10} = \frac{1}{e^{10}} \approx \frac{1}{22\,026}", font_size=40),
            MathTex(r"\approx 0{,}000045", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([4.3, -0.3, 0])
        with self.voiceover(
            "Start med noen tall. "
            f"{mark('a1')}Når x er én, er e opphøyd i x omtrent to komma sju to. {mark('a5')}Når x er fem, er det "
            f"omtrent hundre og førtiåtte, {mark('a10')}og når x er ti, over tjueto tusen. e opphøyd i x vokser "
            f"over alle grenser. {mark('b1')}e opphøyd i minus x går motsatt vei: null komma tre sju, "
            f"{mark('b5')}så under én hundredel, {mark('b10')}og ved ti er det fire nuller etter kommaet. "
            f"{mark('why')}Det er fordi e opphøyd i minus x er én delt på e opphøyd i x. "
            f"{mark('div')}Én delt på et enormt tall er nesten null, men aldri negativt."
        ):
            self.play(FadeIn(table[0]), Create(rule))
            for i, key in enumerate(("a1", "a5", "a10"), 1):
                self.wait_until_bookmark(key)
                self.play(FadeIn(table[i][:2], shift=LEFT * 0.15), run_time=0.6)
            for i, key in enumerate(("b1", "b5", "b10"), 1):
                self.wait_until_bookmark(key)
                self.play(FadeIn(table[i][2], shift=LEFT * 0.15), run_time=0.6)
            self.wait_until_bookmark("why")
            self.play(Write(why[0]))
            self.wait_until_bookmark("div")
            self.play(FadeIn(why[1:], shift=UP * 0.1))
        self.clear()

        self.heading(1)
        # e^x and e^(−x) are mirror images; both cross the y-axis at 1, so no 1 on it
        axes = graph_axes([-4, 4, 1], [0, 6, 1], [-4, -3, -2, -1, 1, 2, 3, 4], [2, 4, 6], x_length=6.2)
        top = np.log(6)
        ex = axes.plot(np.exp, x_range=[-4, top, 0.02], color=FG, stroke_width=5)
        emx = axes.plot(lambda x: np.exp(-x), x_range=[-top, 4, 0.02], color=MUTED, stroke_width=5)
        ex_label = MathTex(r"y = e^{x}", font_size=34).next_to(axes.c2p(np.log(5), 5), RIGHT, 0.2)
        emx_label = MathTex(r"y = e^{-x}", font_size=34, color=MUTED).next_to(axes.c2p(-np.log(5), 5), LEFT, 0.2)
        left_asym = hline(axes, 0, x_to=0)
        right_asym = hline(axes, 0, x_from=0)
        asym_label = MathTex(r"y = 0", font_size=30, color=ACCENT).next_to(axes.c2p(-4, 0), UP, 0.2, LEFT)
        card = rule_card(42)
        grows = MathTex(r"\lim_{x \to \infty} e^{x}", r"\text{ finnes ikke}", font_size=38)
        grows[1].set_color(ACCENT)
        note = Text("x-aksen er horisontal asymptote,\nmen bare på den ene siden", font_size=26, color=MUTED,
                    line_spacing=1.2)
        column(grows, card, note, buff=0.55, y=0.0)
        with self.voiceover(
            f"Slik ser det ut på grafen. {mark('ex')}Her er e opphøyd i x. {mark('up')}Mot høyre stiger den "
            "brattere og brattere, så grenseverdien når x går mot uendelig, finnes ikke. "
            f"{mark('left')}Mot venstre legger grafen seg ned mot x-aksen. Grenseverdien når x går mot minus "
            f"uendelig, er null. {mark('emx')}Grafen til e opphøyd i minus x er speilbildet. "
            f"{mark('r1')}Den går mot null når x går mot uendelig. {mark('note')}Begge har x-aksen, linja y lik "
            "null, som horisontal asymptote, men bare på den flate siden."
        ):
            self.play(Create(axes), run_time=1)
            self.wait_until_bookmark("ex")
            self.play(Create(ex), FadeIn(ex_label), run_time=1.5)
            self.wait_until_bookmark("up")
            self.play(Write(grows))
            self.wait_until_bookmark("left")
            self.play(Create(left_asym), FadeIn(asym_label), FadeIn(card[0]), Write(card[1][1]))
            self.wait_until_bookmark("emx")
            self.play(Create(emx), FadeIn(emx_label), run_time=1.5)
            self.wait_until_bookmark("r1")
            self.play(Create(right_asym), Write(card[1][0]))
            self.wait_until_bookmark("note")
            self.play(FadeIn(note))
        self.clear()

    # --- 2 · se på eksponenten ----------------------------------------------------------------

    def look_at_exponent(self):
        self.section(2)
        head = Text("u er eksponenten", font_size=28, color=MUTED)
        laws = VGroup(
            MathTex(r"u \to -\infty", r"\;\Rightarrow\;", r"e^{u} \to 0", font_size=50),
            MathTex(r"u \to \infty", r"\;\Rightarrow\;", r"e^{u} \to \infty", font_size=50),
        ).arrange(DOWN, buff=0.35)
        laws[1].shift(RIGHT * (laws[0][1].get_x() - laws[1][1].get_x()))  # line up the arrows
        laws[0][2].set_color(ACCENT)
        none = Text("ingen grenseverdi", font_size=26, color=MUTED).next_to(laws[1], RIGHT, 0.4)
        law_box = SurroundingRectangle(VGroup(laws, none), color=ACCENT, buff=0.3, corner_radius=0.1,
                                       fill_color=FILL, fill_opacity=0.25)
        VGroup(head, VGroup(law_box, laws, none)).arrange(DOWN, buff=0.25).move_to(UP * 1.35)
        examples = VGroup(
            MathTex(r"\lim_{x \to -\infty} e^{2x} = 0", font_size=42),
            MathTex(r"\lim_{x \to \infty} e^{-0{,}5x} = 0", font_size=42),
            VGroup(MathTex(r"\lim_{x \to -\infty} e^{-x}", font_size=42), Text("finnes ikke", font_size=30))
            .arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(law_box, DOWN, 0.55).shift(LEFT * 1.6)
        notes = VGroup(*(MathTex(n, font_size=36, color=MUTED) for n in (
            r"\text{fordi } 2x \to -\infty",
            r"\text{fordi } {-0{,}5x} \to -\infty",
            r"\text{fordi } {-x} \to \infty",
        )))
        for n, row in zip(notes, examples):
            n.next_to(examples, RIGHT, 1.0).match_y(row)
        notes.align_to(notes[0], LEFT)
        with self.voiceover(
            "Du trenger ikke pugge hvilken side som går mot null. Se på eksponenten. "
            f"Kall den u. {mark('neg')}Går u mot minus uendelig, går e opphøyd i u mot null. "
            f"{mark('pos')}Går u mot uendelig, vokser potensen over alle grenser, og det finnes ingen grenseverdi."
        ):
            self.play(FadeIn(head), FadeIn(law_box))
            self.wait_until_bookmark("neg")
            self.play(Write(laws[0]))
            self.wait_until_bookmark("pos")
            self.play(Write(laws[1]), FadeIn(none))
        with self.voiceover(
            f"{mark('e1')}Ta e opphøyd i to x, når x går mot minus uendelig. Da går to x mot minus uendelig, og "
            f"svaret er null. {mark('e2')}e opphøyd i minus null komma fem x, når x går mot uendelig: eksponenten "
            f"går mot minus uendelig, så svaret er null igjen. {mark('e3')}Men e opphøyd i minus x, når x går mot "
            "minus uendelig: da går minus x mot pluss uendelig. Potensen vokser, og grenseverdien finnes ikke."
        ):
            for i, key in enumerate(("e1", "e2", "e3")):
                self.wait_until_bookmark(key)
                self.play(Write(examples[i]), FadeIn(notes[i], shift=LEFT * 0.15), run_time=1.2)
        self.clear()

    # --- 3 · horisontale asymptoter -----------------------------------------------------------

    def asymptotes(self):
        self.section(3)
        # 5 − 2e^(−x): no 5 on the y-axis (the asymptote), and below 3 the curve runs left of it, over 1 and 2
        axes = graph_axes([-1, 6, 1], [0, 6, 1], [1, 2, 3, 4, 5, 6], [4, 6])
        f = lambda x: 5 - 2 * np.exp(-x)  # noqa: E731
        curve = axes.plot(f, x_range=[-np.log(2.5), 6, 0.02], color=FG, stroke_width=5)
        line = hline(axes, 5)
        line_label = MathTex(r"y = 5", font_size=32, color=ACCENT).next_to(axes.c2p(6, 5), UP, 0.15, RIGHT)
        dots = VGroup(*(Dot(axes.c2p(x, f(x)), radius=0.09, color=ACCENT).set_z_index(3) for x in (0, 2, 5)))
        fx = MathTex(r"f(x) = 5 - 2e^{-x}", font_size=44)
        lim = MathTex(r"\lim_{x \to \infty} \left(5 - 2e^{-x}\right)", r"= 5 - 2 \cdot 0", r"= 5", font_size=40)
        values = MathTex(r"f(0) = 3 \quad f(2) \approx 4{,}73 \quad f(5) \approx 4{,}99", font_size=34)
        answer = MathTex(r"\text{Horisontal asymptote: } y = 5", font_size=38)
        left = MathTex(r"x \to -\infty:\quad f(x) \to -\infty", font_size=36, color=MUTED)
        column(fx, lim, values, answer, left, buff=0.5, y=0.0)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.18, corner_radius=0.08)
        with self.voiceover(
            "Nå kan du ta mer sammensatte uttrykk. Se på f av x lik fem minus to e opphøyd i minus x. "
            f"{mark('lim')}Når x går mot uendelig, går e opphøyd i minus x mot null. {mark('zero')}Da står det "
            f"fem minus to ganger null, altså fem. {mark('vals')}Sjekk med tall: f av null er tre, f av to er "
            f"omtrent fire komma sju tre, og f av fem er nesten fem. {mark('line')}Grafen nærmer seg linja y lik "
            "fem. Den er en horisontal asymptote. Grafen ligger hele tiden under, fordi du trekker fra noe positivt. "
            f"{mark('left')}Mot venstre vokser e opphøyd i minus x, så f går mot minus uendelig. Der er det ingen "
            "asymptote."
        ):
            self.play(Create(axes), Write(fx), run_time=1.5)
            self.wait_until_bookmark("lim")
            self.play(Write(lim[0]))
            self.wait_until_bookmark("zero")
            self.play(Write(lim[1:]))
            self.wait_until_bookmark("vals")
            self.play(Create(curve), run_time=2)
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4), FadeIn(values))
            self.remove(*dots)  # LaggedStart added the dots one by one, not their group
            self.add(dots)
            self.wait_until_bookmark("line")
            self.play(Create(line), FadeIn(line_label), Write(answer))
            self.play(Create(answer_box))
            self.wait_until_bookmark("left")
            self.play(FadeIn(left, shift=UP * 0.1))
        self.clear()

        self.heading(3)
        # 100/(1 + 4e^(−0,5x)): no 20 on the y-axis (the curve crosses it there) and no 100 (the asymptote)
        axes = graph_axes([-8, 14, 2], [0, 120, 20], [-4, 4, 8, 12], [40, 60, 80])
        g = lambda x: 100 / (1 + 4 * np.exp(-0.5 * x))  # noqa: E731
        curve = axes.plot(g, x_range=[-8, 14, 0.05], color=FG, stroke_width=5)
        top = hline(axes, 100)
        bottom = hline(axes, 0)
        top_label = MathTex(r"y = 100", font_size=30, color=ACCENT).next_to(axes.c2p(-8, 100), UP, 0.15, LEFT)
        bottom_label = MathTex(r"y = 0", font_size=30, color=ACCENT).next_to(axes.c2p(-8, 0), UP, 0.2, LEFT)
        gx = MathTex(r"g(x) = \frac{100}{1 + 4e^{-0{,}5x}}", font_size=44)
        right = MathTex(r"x \to \infty:\quad \frac{100}{1 + 4 \cdot 0} = 100", font_size=38)
        left = MathTex(r"x \to -\infty:\quad \text{nevneren} \to \infty,\ g(x) \to 0", font_size=38)
        answer = VGroup(
            Text("To horisontale asymptoter", font_size=28),
            MathTex(r"y = 0 \quad \text{og} \quad y = 100", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        column(gx, right, left, answer, buff=0.55, y=0.0)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            "Noen grafer har en horisontal asymptote på begge sider. "
            f"{mark('g')}Se på g av x lik hundre, delt på én pluss fire e opphøyd i minus null komma fem x. "
            f"Slik ser vekst ut når den flater ut. {mark('r')}Når x går mot uendelig, går potensen mot null, og "
            f"det står hundre delt på én. {mark('l')}Når x går mot minus uendelig, vokser potensen, nevneren blir "
            f"enorm, og brøken går mot null. {mark('two')}Grafen har to horisontale asymptoter: y lik null og y lik "
            "hundre."
        ):
            self.play(Create(axes), Write(gx), run_time=1.5)
            self.play(Create(curve), run_time=1.5)
            self.wait_until_bookmark("r")
            self.play(Write(right), Create(top), FadeIn(top_label))
            self.wait_until_bookmark("l")
            self.play(Write(left), Create(bottom), FadeIn(bottom_label))
            self.wait_until_bookmark("two")
            self.play(FadeIn(answer), Create(answer_box))
        self.clear()

    # --- 4 · vanlige feil -------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"\lim_{x \to \infty} \left(5 - 2e^{-x}\right)", font_size=48, color=MUTED)
        wrong = MathTex(r"= 5 - 2 \cdot (-\infty) = \infty", font_size=52, color=RED)
        note = MathTex(r"e^{-10} \approx 0{,}000045 > 0", font_size=40, color=MUTED)
        note_text = Text("Minustegnet står i eksponenten, ikke foran potensen", font_size=26, color=MUTED)
        right = MathTex(r"= 5 - 2 \cdot 0 = 5", font_size=52, color=GREEN)
        VGroup(task, wrong, VGroup(note_text, note).arrange(DOWN, buff=0.2), right).arrange(DOWN, buff=0.5)\
            .shift(DOWN * 0.2)
        with self.voiceover(
            "Den første feilen er å tro at e opphøyd i minus x blir negativ. "
            f"Se på grenseverdien av fem minus to e opphøyd i minus x igjen. {mark('wrong')}Noen lar "
            "e opphøyd i minus x gå mot minus uendelig, og får uendelig til svar. "
            f"{mark('why')}Men minustegnet står i eksponenten, ikke foran potensen. e opphøyd i minus ti er lite, "
            f"men positivt. {mark('right')}Potensen går mot null, og svaret er fem."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(FadeIn(note_text), Write(note))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        a_wrong = VGroup(MathTex(r"\lim_{x \to \infty} e^{-x}", font_size=50, color=RED),
                         Text("finnes ikke, grafen når aldri 0", font_size=32, color=RED)).arrange(RIGHT, buff=0.3)
        a_right = VGroup(MathTex(r"\lim_{x \to \infty} e^{-x} = 0", font_size=50, color=GREEN),
                         Text("grafen trenger ikke nå 0", font_size=32, color=MUTED)).arrange(RIGHT, buff=0.4)
        b_wrong = VGroup(MathTex(r"\lim_{x \to \infty} e^{x} = \infty", font_size=50, color=RED),
                         Text("og ikke noe mer", font_size=32, color=RED)).arrange(RIGHT, buff=0.4)
        b_right = VGroup(MathTex(r"e^{x}", font_size=50, color=GREEN),
                         Text("vokser over alle grenser, så grenseverdien finnes ikke", font_size=32, color=GREEN))\
            .arrange(RIGHT, buff=0.2)
        baseline(b_right)
        top = VGroup(a_wrong, a_right).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        bottom = VGroup(b_wrong, b_right).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        VGroup(top, bottom).arrange(DOWN, aligned_edge=LEFT, buff=0.9).move_to(DOWN * 0.3)
        fit(VGroup(top, bottom), config.frame_width - 1.5)
        with self.voiceover(
            f"Den andre feilen er å blande null og «finnes ikke». {mark('a')}Noen sier at grenseverdien til e "
            "opphøyd i minus x ikke finnes, fordi grafen aldri når x-aksen. "
            f"{mark('ar')}Men grafen trenger ikke nå null. Den kommer så nær null du vil, og da er grenseverdien "
            f"null. {mark('b')}Den motsatte feilen er å skrive «lik uendelig» og stoppe der. Uendelig er ikke et "
            f"tall. {mark('br')}Skriv at e opphøyd i x vokser over alle grenser, så grenseverdien finnes ikke."
        ):
            self.wait_until_bookmark("a")
            self.play(Write(a_wrong))
            self.play(Create(Cross(a_wrong[0], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("ar")
            self.play(Write(a_right))
            self.wait_until_bookmark("b")
            self.play(Write(b_wrong))
            self.play(Create(Cross(b_wrong[0], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("br")
            self.play(Write(b_right))
            self.play(Create(SurroundingRectangle(b_right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        axes = graph_axes([-4, 2, 1], [0, 6, 1], [-4, -3, -2, -1, 1, 2], [2, 4, 6])  # no 1: e^x crosses there
        curve = axes.plot(np.exp, x_range=[-4, np.log(6), 0.02], color=FG, stroke_width=5)
        curve_label = MathTex(r"y = e^{x}", font_size=34).next_to(axes.c2p(np.log(5), 5), RIGHT, 0.2)
        flat = hline(axes, 0, x_to=0)
        wrong = MathTex(r"\lim_{x \to \infty} e^{x} = 0", font_size=46, color=RED)
        right = MathTex(r"\lim_{x \to -\infty} e^{x} = 0", font_size=46, color=GREEN)
        tip = VGroup(Text("Usikker? Se på eksponenten:", font_size=26, color=MUTED),
                     MathTex(r"x \to \infty \;\Rightarrow\; e^{x} \to \infty", font_size=40, color=MUTED))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        column(wrong, right, tip, buff=0.7, y=0.0)
        with self.voiceover(
            f"Den tredje feilen er å bytte sidene. {mark('w')}Mange husker at e opphøyd i x har en asymptote, og "
            f"skriver at den går mot null når x går mot uendelig. {mark('g')}Men grafen viser at e opphøyd i x "
            f"flater ut til venstre, når x går mot minus uendelig. {mark('tip')}Er du usikker, se på eksponenten. "
            "Går x mot uendelig, går eksponenten også mot uendelig, og potensen vokser."
        ):
            self.play(Create(axes), Create(curve), FadeIn(curve_label), run_time=1.5)
            self.wait_until_bookmark("w")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("g")
            self.play(Create(flat), Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip, shift=UP * 0.1))
        self.clear()

    # --- 5 · eksamensoppgave ----------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2024 · Del 1 · Oppgave 3", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # Word for word from the task (bokmål, PDF page 11).
        ask = baseline(VGroup(
            MarkupText("Bestem grenseverdiene", font_size=30),
            MathTex(r"\lim_{x \to \infty} f(x)", font_size=40),
            MarkupText("og", font_size=30),
            MathTex(r"\lim_{x \to -\infty} f(x)", font_size=40),
        ).arrange(RIGHT, buff=0.22))
        task = VGroup(
            MarkupText("Funksjonen <i>f</i> er gitt ved", font_size=30),
            MathTex(r"f(x) = e^{-x+1}, \quad D_f = \mathbb{R}.", font_size=52),
            ask,
            MarkupText("dersom de eksisterer.", font_size=30),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        task[1].shift(RIGHT * 0.5)
        task[3].next_to(ask, DOWN, 0.2, LEFT)
        fit(task, config.frame_width - 2.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2024, del én, uten hjelpemidler. "
            f"{mark('task')}Funksjonen f er gitt ved f av x lik e opphøyd i minus x pluss én. Bestem grenseverdiene "
            "når x går mot uendelig og når x går mot minus uendelig, dersom de eksisterer. "
            f"{mark('hint')}Legg merke til at hele minus x pluss én står i eksponenten. Sett gjerne videoen på "
            "pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
            self.wait_until_bookmark("hint")
            self.play(Circumscribe(task[1], color=ACCENT, fade_out=True), run_time=1.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        # numbers right of the y-axis: on the left the curve passes 4, 6 and 8; no 2 (the curve is near it)
        axes = graph_axes([-2, 5, 1], [0, 8, 2], [-2, -1, 1, 2, 3, 4, 5], [4, 6, 8], y_side=RIGHT)
        h = lambda x: np.exp(-x + 1)  # noqa: E731
        curve = axes.plot(h, x_range=[1 - np.log(8), 5, 0.02], color=FG, stroke_width=5)
        curve_label = MathTex(r"y = e^{-x+1}", font_size=34).next_to(axes.c2p(0.7, 2.6), RIGHT, 0.1)
        asym = hline(axes, 0, x_from=1)
        asym_label = MathTex(r"y = 0", font_size=30, color=ACCENT).next_to(axes.c2p(5, 0), UP, 0.25, RIGHT)
        up = Arrow(axes.c2p(-1.2, 4.5), axes.c2p(-1.6, 7.6), buff=0, color=ACCENT, stroke_width=5,
                   max_tip_length_to_length_ratio=0.18)

        fx = MathTex(r"f(x) = e^{-x+1}", font_size=44)
        s1 = VGroup(
            Text("Når x går mot uendelig", font_size=24, color=MUTED),
            MathTex(r"-x + 1 \to -\infty", r"\;\Rightarrow\;", r"\lim_{x \to \infty} f(x) = 0", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        s2 = VGroup(
            Text("Når x går mot minus uendelig", font_size=24, color=MUTED),
            MathTex(r"-x + 1 \to \infty", r"\;\Rightarrow\;", r"f(x) \to \infty", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        alt = MathTex(r"e^{-x+1} = e \cdot e^{-x} \to e \cdot 0 = 0", font_size=36, color=MUTED)
        column(fx, s1, s2, alt, buff=0.5, y=0.0)
        with self.voiceover(
            f"{mark('fx')}Se på eksponenten, minus x pluss én. {mark('s1')}Når x går mot uendelig, går minus x "
            "pluss én mot minus uendelig. Da går potensen mot null, og grenseverdien er null. "
            f"{mark('graph')}På grafen legger kurven seg ned mot x-aksen til høyre. {mark('s2')}Når x går mot minus "
            f"uendelig, går eksponenten mot pluss uendelig. {mark('up')}Da vokser f av x over alle grenser. "
            f"{mark('alt')}Du kan også skrive f av x som e ganger e opphøyd i minus x. Til høyre går det mot e ganger "
            "null, altså null."
        ):
            self.play(Create(axes), Write(fx), run_time=1.5)
            self.wait_until_bookmark("s1")
            self.play(FadeIn(s1[0]), Write(s1[1]), run_time=1.5)
            self.wait_until_bookmark("graph")
            self.play(Create(curve), FadeIn(curve_label), run_time=2)
            self.play(Create(asym), FadeIn(asym_label))
            self.wait_until_bookmark("s2")
            self.play(FadeIn(s2[0]), Write(s2[1]), run_time=1.5)
            self.wait_until_bookmark("up")
            self.play(GrowArrow(up))
            self.wait_until_bookmark("alt")
            self.play(FadeIn(alt, shift=UP * 0.1))
        self.clear()

        self.heading(5)
        answer = VGroup(
            MathTex(r"\lim_{x \to \infty} f(x) = 0", font_size=50),
            VGroup(MathTex(r"\lim_{x \to -\infty} f(x)", font_size=50),
                   Text("eksisterer ikke,", font_size=32)).arrange(RIGHT, buff=0.3),
            Text("fordi f(x) vokser over alle grenser når x går mot minus uendelig.", font_size=28, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        fit(answer, config.frame_width - 2.0).move_to(UP * 0.4)
        box = SurroundingRectangle(answer, color=ACCENT, buff=0.35, corner_radius=0.1)
        bonus = Text("Til høyre er y = 0 en horisontal asymptote.", font_size=28, color=ACCENT)\
            .next_to(box, DOWN, 0.5)
        with self.voiceover(
            f"{mark('a1')}Svaret: grenseverdien når x går mot uendelig er null. {mark('a2')}Grenseverdien når x går "
            f"mot minus uendelig eksisterer ikke, {mark('a3')}fordi f vokser over alle grenser. Skriv med den "
            f"begrunnelsen. Det er den som gir poeng. {mark('bonus')}Og som bonus: x-aksen er en horisontal "
            "asymptote til høyre."
        ):
            self.wait_until_bookmark("a1")
            self.play(Write(answer[0]))
            self.wait_until_bookmark("a2")
            self.play(Write(answer[1]))
            self.wait_until_bookmark("a3")
            self.play(FadeIn(answer[2]), Create(box))
            self.wait_until_bookmark("bonus")
            self.play(FadeIn(bonus))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card = rule_card(50, 0.35)
        card.move_to(UP * 1.4)
        recap = VGroup(
            Text("1. Se på eksponenten: går den mot −∞, går potensen mot 0", font_size=28),
            Text("2. Går eksponenten mot ∞, finnes ingen grenseverdi", font_size=28),
            Text("3. Potensen er alltid positiv, den blir bare liten", font_size=28),
            Text("4. Går f(x) mot b når x → ±∞, er y = b en horisontal asymptote", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.45)
        fit(recap, config.frame_width - 1.2)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: e opphøyd i minus x går mot null når x går mot uendelig, og e opphøyd i x går mot "
            f"null når x går mot minus uendelig. {mark('c1')}Er du usikker, se på eksponenten. Går den mot minus "
            f"uendelig, går potensen mot null. {mark('c2')}Går den mot uendelig, finnes ingen grenseverdi. "
            f"{mark('c3')}Potensen er alltid positiv. {mark('c4')}Og går funksjonen mot et tall b, er y lik b en "
            f"horisontal asymptote. {mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på "
            "Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            for key, r in zip(("c1", "c2", "c3", "c4"), recap):
                self.wait_until_bookmark(key)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
