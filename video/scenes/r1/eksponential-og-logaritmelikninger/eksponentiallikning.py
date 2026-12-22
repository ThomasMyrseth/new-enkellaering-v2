"""Eksponentiallikning · Matematikk R1 · Potenser og logaritmer · Eksponential- og logaritmelikninger.

Content: server/knowledge_base/r1/potenser-og-logaritmer/eksponential-og-logaritmelikninger.md, rule
«Eksponentiallikning», with the topic's key point «Isoler potensen eller logaritmen før du tar ln».
Exam task: Eksamen R1 vår 2025 (REA3056, LK20), del 1, oppgave 3a, Utdanningsdirektoratet, PDF page 11
(bokmål).
The solutions are our own. Every step on screen was checked with sympy: 2^x = 8 gives 3; 2^x = 10 gives
ln 10/ln 2 ≈ 3,32 (and lg 10/lg 2 is the same number); 2^x = −4 has no real solution; ln 2^x = x ln 2;
ln e^x = x; the top of the axes y = 12 is reached at x = log₂ 12 ≈ 3,58; 3e^(2x) = 12 gives e^(2x) = 4,
2x = ln 4 and x = ln 4/2 = ln 2; 4e^(0,5x) − 3 = 9 gives 4e^(0,5x) = 12, e^(0,5x) = 3, 0,5x = ln 3 and
x = 2 ln 3; ln(3e^(2x)) = ln 3 + 2x (not 6x), and ln 12 − ln 3 = ln 4; ln 10/ln 2 ≠ ln 5, with ln 5 ≈ 1,61
and 2^1,61 ≈ 3,05; the exam's 3^(3x+2) − 5 = 76 line by line: 3^(3x+2) = 81, (3x + 2) ln 3 = ln 81 = 4 ln 3,
3x + 2 = 4, x = 2/3, and 3^4 − 5 = 76.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

S=scenes/r1/eksponential-og-logaritmelikninger/eksponentiallikning.py
Draft (silent, free):  DRAFT=1 uv run manim -ql $S Eksponentiallikning
With voice:            ./render.sh $S Eksponentiallikning
Final:                 ./render.sh $S Eksponentiallikning final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it (b > 0): the general base first, then e. Each row is left, «⇔», right.
RULES = [
    (r"a^{x} = b", r"x = \frac{\ln b}{\ln a}"),
    (r"e^{x} = b", r"x = \ln b"),
]
TITLE = "Hva er en eksponentiallikning? | R1 matematikk"  # the default title would drop «en»
TOPIC_URL = "enkellaering.no/pensum/r1/potenser-og-logaritmer/eksponential-og-logaritmelikninger"
AGENDA = [
    "Hva er en eksponentiallikning?",
    "Ta logaritmen på begge sider",
    "Isoler potensen først",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
X_TOP = np.log2(12)  # y = 2^x leaves the top of the axes (y = 12) here, at x ≈ 3,58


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


def steps(rows: list[tuple[str, ...]], font_size: float, buff: float) -> VGroup:
    """A calculation, one MathTex per line, lined up on part 1 (the «=»)."""
    return align_eq(VGroup(*(MathTex(*r, font_size=font_size) for r in rows)).arrange(DOWN, buff=buff))


def rules(font_size: float, buff: float) -> VGroup:
    return steps([(lhs, r"\;\Leftrightarrow\;", rhs) for lhs, rhs in RULES], font_size, buff)


def exp_graph(x_length: float, y_length: float, y_min: int, y_numbers: list[int]) -> tuple[Axes, Mobject, Mobject]:
    """Axes from x = −2 to 4 and y = y_min to 12, with y = 2^x and its label.

    Leave out of y_numbers every value a level line sits on: the line would cross the number.
    """
    axes = Axes(
        x_range=[-2, 4, 1], y_range=[y_min, 12, 2], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "decimal_number_config": {"num_decimal_places": 0}},  # «2», not «2.0»
    )
    axes.x_axis.add_numbers([-1, 1, 2, 3, 4], font_size=22)
    axes.y_axis.add_numbers(y_numbers, font_size=22)
    curve = axes.plot(lambda x: 2 ** x, x_range=[-2, X_TOP], color=FG, stroke_width=5)
    label = MathTex(r"y = 2^x", font_size=36).next_to(axes.c2p(1.6, 4), LEFT, 0.15)
    return axes, curve, label


def level_line(axes: Axes, b: ValueTracker) -> tuple[Mobject, Mobject]:
    """The line y = b, and where it meets y = 2^x: a dot with a dashed drop to the x-axis (none when b ≤ 0)."""
    line = always_redraw(lambda: Line(axes.c2p(-2, b.get_value()), axes.c2p(4, b.get_value()),
                                      color=ACCENT, stroke_width=4))

    def hit() -> Mobject:
        v = b.get_value()
        if v < 2 ** -2:  # left of the axes, or no crossing at all
            return VGroup()
        x0 = np.log2(v)
        return VGroup(DashedLine(axes.c2p(x0, v), axes.c2p(x0, 0), color=ACCENT, stroke_width=3),
                      Dot(axes.c2p(x0, v), radius=0.09, color=ACCENT))

    return line, always_redraw(hit)


class Eksponentiallikning(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.take_log()
        self.isolate()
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

    # --- intro: 2^x = 8 is easy, 2^x = 10 is not; then the agenda --------------------------

    def intro(self):
        axes, curve, curve_label = exp_graph(5.8, 5.4, 0, [2, 4, 6, 12])
        left = VGroup(axes, curve, curve_label).move_to(LEFT * 3.6 + DOWN * 0.3)
        b = ValueTracker(8)
        line, hit = level_line(axes, b)
        b_label = MathTex(r"y = 8", font_size=32, color=ACCENT).next_to(axes.c2p(-2, 8), UR, 0.1)
        b10_label = MathTex(r"y = 10", font_size=32, color=ACCENT).next_to(axes.c2p(-2, 10), UR, 0.1)
        x3 = MathTex(r"x = 3", font_size=34, color=ACCENT).next_to(axes.c2p(3, 0), DOWN, 0.55)
        xq = MathTex(r"x = \,?", font_size=34, color=ACCENT).next_to(axes.c2p(np.log2(10), 0), DOWN, 0.55)

        title = fit(Text("Eksponentiallikning", font_size=72, weight=BOLD), 6.2)
        sub = fit(Text("Matematikk R1 · Potenser og logaritmer", font_size=26, color=MUTED), 6.2)
        card_rules = rules(42, 0.35)
        card = SurroundingRectangle(card_rules, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, card_rules)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(left, right, brand)

        with self.voiceover(
            "Hva må x være for at to opphøyd i x skal bli åtte? "
            f"{mark('eight')}Det klarer du i hodet: x er tre, fordi to i tredje er åtte. "
            f"{mark('ten')}Men hva om to opphøyd i x skal bli ti? Grafen viser at svaret ligger litt over tre, "
            "men ingen pen potens av to blir ti. "
            f"{mark('rule')}Da tar du logaritmen. Den henter x ned fra eksponenten, og gir deg det eksakte svaret."
        ):
            self.play(Indicate(curve_label, color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("eight")
            self.play(Create(line), FadeIn(b_label), run_time=1.0)
            self.play(FadeIn(hit), FadeIn(x3, shift=UP * 0.1))
            self.wait_until_bookmark("ten")
            self.play(b.animate.set_value(10), ReplacementTransform(b_label, b10_label),
                      ReplacementTransform(x3, xq), run_time=1.5)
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
            f"I denne videoen ser vi først {mark('r1')}hva en eksponentiallikning er, og hva den betyr på en "
            f"graf. {mark('r2')}Så løser vi den ved å ta logaritmen på begge sider, {mark('r3')}og ser hvorfor du "
            f"må isolere potensen først. {mark('r4')}Vi ser på feilene som koster flest poeng, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(left, line, hit, b10_label, xq, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er en eksponentiallikning --------------------------------------------------

    def what_it_is(self):
        self.section(1)
        base = MathTex(r"x^2 = 9", font_size=72)
        base[0][0].set_color(ACCENT)
        exp = MathTex(r"2^x = 8", font_size=72)
        exp[0][1].set_color(ACCENT)
        base_note = Text("x i grunntallet", font_size=28, color=MUTED)
        exp_note = Text("x i eksponenten", font_size=28, color=ACCENT)
        base_kind = Text("andregradslikning", font_size=26, color=MUTED)
        exp_kind = Text("eksponentiallikning", font_size=26, color=ACCENT)
        cols = VGroup(
            VGroup(base, base_note, base_kind).arrange(DOWN, buff=0.35),
            VGroup(exp, exp_note, exp_kind).arrange(DOWN, buff=0.35),
        ).arrange(RIGHT, buff=2.6).move_to(UP * 0.5)
        question = MathTex(r"2^{\,?} = 8", r"\quad\Rightarrow\quad", r"x = 3", font_size=48)
        question[2].set_color(ACCENT)
        question.next_to(cols, DOWN, 0.9)
        with self.voiceover(
            "I en eksponentiallikning står den ukjente i eksponenten. "
            f"{mark('base')}I x i andre lik ni står x nede i grunntallet. Det er en andregradslikning. "
            f"{mark('exp')}Men i to opphøyd i x lik åtte står x oppe i eksponenten. "
            f"{mark('q')}Likningen spør: hva må du opphøye to i for å få åtte? Svaret er tre."
        ):
            self.wait_until_bookmark("base")
            self.play(Write(cols[0][0]), FadeIn(cols[0][1:], shift=UP * 0.1))
            self.wait_until_bookmark("exp")
            self.play(Write(cols[1][0]), FadeIn(cols[1][1:], shift=UP * 0.1))
            self.wait_until_bookmark("q")
            self.play(Write(question), run_time=1.5)
        self.clear()

        self.heading(1)
        axes, curve, curve_label = exp_graph(6.4, 6.0, -6, [4, 12])
        VGroup(axes, curve, curve_label).move_to(LEFT * 2.9 + DOWN * 0.45)
        b = ValueTracker(8)
        line, hit = level_line(axes, b)
        b_labels = {v: MathTex(f"y = {v}", font_size=30, color=ACCENT)
                    .next_to(axes.c2p(-2, v), UR, 0.08) for v in (8, 10, -4)}
        table = VGroup(
            MathTex(r"2^x = 8", r"\;\Rightarrow\;", r"x = 3", font_size=40),
            MathTex(r"2^x = 10", r"\;\Rightarrow\;", r"x \approx 3{,}32", font_size=40),
            VGroup(MathTex(r"2^x = -4", r"\;\Rightarrow\;", font_size=40),
                   Text("ingen løsning", font_size=28, color=ACCENT)).arrange(RIGHT, buff=0.15),
        )
        table[0][2].set_color(ACCENT)
        table[1][2].set_color(ACCENT)
        table.arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(RIGHT * 3.9 + UP * 0.6)
        always_pos = MathTex(r"2^x > 0 \text{ for alle } x", font_size=36, color=MUTED).next_to(table, DOWN, 0.7, LEFT)
        with self.voiceover(
            "Det blir tydelig på en graf. "
            f"{mark('g')}Her er grafen til to opphøyd i x. Likningen to opphøyd i x lik åtte spør: hvor er "
            f"grafen åtte høy? {mark('b8')}Tegn den vannrette linja y lik åtte. Den treffer grafen i ett punkt, "
            f"{mark('x3')}og rett under punktet leser du av løsningen på x-aksen: x er tre."
        ):
            self.wait_until_bookmark("g")
            self.play(Create(axes), Create(curve), FadeIn(curve_label), run_time=1.5)
            self.wait_until_bookmark("b8")
            self.play(Create(line), FadeIn(b_labels[8]))
            self.wait_until_bookmark("x3")
            self.play(FadeIn(hit))
            self.play(FadeIn(table[0], shift=LEFT * 0.2))

        with self.voiceover(
            f"{mark('b10')}Flytter du linja opp til ti, flytter skjæringspunktet seg litt til høyre, til omtrent "
            "tre komma tre to. "
            f"{mark('down')}Senker du linja, havner skjæringspunktet stadig lenger til venstre. "
            f"Grafen kommer aldri helt ned til x-aksen, {mark('none')}så når linja ligger under, for eksempel ved "
            f"minus fire, finnes det ikke noe skjæringspunkt. {mark('pos')}To opphøyd i x er alltid positiv, "
            "og likningen har ingen løsning."
        ):
            self.wait_until_bookmark("b10")
            self.play(b.animate.set_value(10), ReplacementTransform(b_labels[8], b_labels[10]), run_time=1.5)
            self.play(FadeIn(table[1], shift=LEFT * 0.2))
            self.wait_until_bookmark("down")
            self.play(FadeOut(b_labels[10]), b.animate.set_value(-4), run_time=4, rate_func=linear)
            self.wait_until_bookmark("none")
            self.play(FadeIn(b_labels[-4]), FadeIn(table[2], shift=LEFT * 0.2))
            self.wait_until_bookmark("pos")
            self.play(FadeIn(always_pos), Indicate(curve, color=ACCENT, scale_factor=1.0))
        self.clear()

    # --- 2 · ta logaritmen på begge sider ---------------------------------------------------

    def take_log(self):
        self.section(2)
        calc = steps([
            (r"2^x", "=", "10"),
            (r"\ln 2^x", "=", r"\ln 10"),
            (r"x \cdot \ln 2", "=", r"\ln 10"),
            ("x", "=", r"\frac{\ln 10}{\ln 2}"),
            ("x", r"\approx", r"3{,}32"),
        ], 54, 0.4).move_to(LEFT * 2.4 + DOWN * 0.35)
        calc[0][0][1].set_color(ACCENT)  # the exponent x ...
        calc[1][0][3].set_color(ACCENT)
        calc[2][0][0].set_color(ACCENT)  # ... comes down as a factor
        notes = VGroup(*(Text(n, font_size=26, color=MUTED) for n in (
            "ta ln på begge sider", "eksponenten ned som faktor", "del på ln 2", "kalkulator",
        )))
        for note, row in zip(notes, calc[1:]):
            note.next_to(calc, RIGHT, 1.0).match_y(row)
        box = SurroundingRectangle(calc[3], color=ACCENT, buff=0.18, corner_radius=0.08)
        with self.voiceover(
            "Hvordan finner du tre komma tre to uten å lese av en graf? "
            f"{mark('ln')}Ta den naturlige logaritmen på begge sider. Det er lov, fordi to like tall har samme "
            f"logaritme. {mark('down')}Så bruker du logaritmeregelen for potenser: eksponenten x flyttes ned "
            "som en faktor. Nå står ikke x lenger oppe i eksponenten."
        ):
            self.play(Write(calc[0]))
            self.wait_until_bookmark("ln")
            self.play(Write(calc[1]), FadeIn(notes[0], shift=LEFT * 0.15))
            self.wait_until_bookmark("down")
            self.play(Write(calc[2]), FadeIn(notes[1], shift=LEFT * 0.15))

        with self.voiceover(
            f"{mark('div')}Den naturlige logaritmen til to er bare et tall, så du deler begge sider på det. "
            "x er den naturlige logaritmen til ti, delt på den naturlige logaritmen til to. "
            f"{mark('calc')}Det er det eksakte svaret. Med kalkulator blir det omtrent tre komma tre to, "
            "akkurat der linja traff grafen."
        ):
            self.wait_until_bookmark("div")
            self.play(Write(calc[3]), FadeIn(notes[2], shift=LEFT * 0.15))
            self.play(Create(box))
            self.wait_until_bookmark("calc")
            self.play(Write(calc[4]), FadeIn(notes[3], shift=LEFT * 0.15))
        self.clear()

        self.heading(2)
        big = rules(64, 0.6).move_to(UP * 1.0)
        box = SurroundingRectangle(big, color=ACCENT, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        because = MathTex(r"\ln e^x = x", font_size=40, color=MUTED).next_to(box, RIGHT, 0.5).match_y(big[1])
        positive = Text("b må være positiv", font_size=28, color=ACCENT).next_to(box, DOWN, 0.45)
        lg = MathTex(r"x = \frac{\lg 10}{\lg 2} = \frac{\ln 10}{\ln 2} \approx 3{,}32", font_size=44)
        lg_note = Text("lg går like bra", font_size=26, color=MUTED)
        VGroup(lg_note, lg).arrange(RIGHT, buff=0.5).next_to(positive, DOWN, 0.7)
        with self.voiceover(
            "Slik løser du alle likninger av denne typen. "
            f"{mark('a')}Står det a opphøyd i x lik b, er x den naturlige logaritmen til b, delt på den "
            f"naturlige logaritmen til a. {mark('e')}Er grunntallet e, blir det enda enklere. Den naturlige "
            "logaritmen til e opphøyd i x er bare x, så e opphøyd i x lik b gir x lik den naturlige "
            f"logaritmen til b. {mark('pos')}Begge reglene krever at b er positiv. Ellers har likningen ingen "
            f"løsning, slik du så på grafen. {mark('lg')}Du kan også bruke logaritmen med grunntall ti. "
            "Logaritmen til ti delt på logaritmen til to gir nøyaktig det samme svaret."
        ):
            self.wait_until_bookmark("a")
            self.play(FadeIn(box), Write(big[0]), run_time=1.5)
            self.wait_until_bookmark("e")
            self.play(Write(big[1]), FadeIn(because, shift=LEFT * 0.15), run_time=1.5)
            self.wait_until_bookmark("pos")
            self.play(FadeIn(positive))
            self.wait_until_bookmark("lg")
            self.play(FadeIn(lg_note), Write(lg), run_time=1.5)
        self.clear()

    # --- 3 · isoler potensen først ----------------------------------------------------------

    def isolate(self):
        self.section(3)
        calc = steps([
            (r"3e^{2x}", "=", "12"),
            (r"e^{2x}", "=", "4"),
            ("2x", "=", r"\ln 4"),
            ("x", "=", r"\frac{\ln 4}{2}", "=", r"\ln 2"),
        ], 56, 0.45).move_to(LEFT * 2.2 + DOWN * 0.3)
        notes = VGroup(*(Text(n, font_size=26, color=MUTED) for n in (
            "del på 3", "ta ln på begge sider", "del på 2",
        )))
        for note, row in zip(notes, calc[1:]):
            note.next_to(calc, RIGHT, 1.0).match_y(row)
        why = MathTex(r"\ln 4 = \ln 2^2 = 2\ln 2", font_size=40, color=MUTED).next_to(notes[2], DOWN, 0.35, LEFT)
        box = SurroundingRectangle(calc[3][4], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            "Ofte står ikke potensen alene. Se på tre e opphøyd i to x lik tolv. "
            f"{mark('div')}Først isolerer du potensen. Tretallet ganger potensen, så del begge sider på tre. "
            f"Da står det e opphøyd i to x lik fire. {mark('ln')}Nå står potensen alene, og du tar den naturlige "
            "logaritmen på begge sider. Logaritmen og e opphever hverandre, så på venstre side blir bare "
            "eksponenten igjen: to x lik den naturlige logaritmen til fire."
        ):
            self.play(Write(calc[0]))
            self.wait_until_bookmark("div")
            self.play(Write(calc[1]), FadeIn(notes[0], shift=LEFT * 0.15))
            self.wait_until_bookmark("ln")
            self.play(Write(calc[2]), FadeIn(notes[1], shift=LEFT * 0.15))

        with self.voiceover(
            f"{mark('x')}Del på to. {mark('simp')}Fire er to i andre, så den naturlige logaritmen til fire er to "
            "ganger den naturlige logaritmen til to. Toerne forkortes, og svaret er x lik den naturlige "
            "logaritmen til to."
        ):
            self.wait_until_bookmark("x")
            self.play(Write(calc[3][:3]), FadeIn(notes[2], shift=LEFT * 0.15))
            self.wait_until_bookmark("simp")
            self.play(FadeIn(why))
            self.play(Write(calc[3][3:]), Create(box))
        self.clear()

        self.heading(3)
        calc = steps([
            (r"4e^{0{,}5x} - 3", "=", "9"),
            (r"4e^{0{,}5x}", "=", "12"),
            (r"e^{0{,}5x}", "=", "3"),
            (r"0{,}5x", "=", r"\ln 3"),
            ("x", "=", r"2\ln 3"),
        ], 50, 0.42).move_to(LEFT * 3.4 + DOWN * 0.35)
        tags = VGroup(*(Text(str(i), font_size=26, color=ACCENT).next_to(calc, RIGHT, 0.6).match_y(row)
                        for i, row in enumerate(calc[1:], 1)))
        recipe = VGroup(*(Text(f"{i}. {t}", font_size=28, color=MUTED) for i, t in enumerate((
            "Flytt konstantleddet", "Del på faktoren foran", "Ta ln på begge sider", "Løs for x",
        ), 1))).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        recipe_head = Text("Oppskrift", font_size=30, color=ACCENT)
        recipe_box = SurroundingRectangle(recipe, color=LINE, buff=0.35, corner_radius=0.1)
        VGroup(recipe_head, VGroup(recipe_box, recipe)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.6 + DOWN * 0.3)
        box = SurroundingRectangle(calc[4], color=ACCENT, buff=0.15, corner_radius=0.08)

        def step(i: int):
            self.play(Write(calc[i]), FadeIn(tags[i - 1]), recipe[i - 1].animate.set_color(FG), run_time=1.0)

        with self.voiceover(
            "Står det også et ledd ved siden av potensen, flytter du det først. Her er fire e opphøyd i null "
            f"komma fem x, minus tre, lik ni. {mark('s1')}Legg til tre på begge sider. "
            f"{mark('s2')}Del så på fire, faktoren foran. Nå står potensen alene: e opphøyd i null komma fem x "
            f"er tre. {mark('s3')}Ta den naturlige logaritmen på begge sider, {mark('s4')}og del på null komma "
            "fem. Det er det samme som å gange med to, så x er to ganger den naturlige logaritmen til tre. "
            f"{mark('rec')}Det er oppskriften: flytt konstantleddet, del på faktoren foran, ta logaritmen, "
            "og løs for x."
        ):
            self.play(Write(calc[0]), FadeIn(recipe_head), FadeIn(recipe_box), FadeIn(recipe))
            for i in range(1, 5):
                self.wait_until_bookmark(f"s{i}")
                step(i)
            self.play(Create(box))
            self.wait_until_bookmark("rec")
            self.play(Circumscribe(recipe_box, color=ACCENT, fade_out=True), run_time=1.5)
        self.clear()

    # --- 4 · vanlige feil -------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"3e^{2x} = 12", font_size=44, color=MUTED)
        wrong = MathTex(r"\ln\left(3e^{2x}\right) = 3 \cdot 2x", font_size=56, color=RED)
        right = MathTex(r"\ln\left(3e^{2x}\right) = \ln 3 + 2x", font_size=56, color=GREEN)
        rest = MathTex(r"\ln 3 + 2x = \ln 12", r"\;\Rightarrow\;", r"2x = \ln 12 - \ln 3 = \ln 4",
                       r"\;\Rightarrow\;", r"x = \ln 2", font_size=40)
        fit(rest, config.frame_width - 1.5)
        note = Text("ln av et produkt blir en sum", font_size=26, color=RED)
        VGroup(task, VGroup(wrong, note).arrange(DOWN, buff=0.2), right, rest).arrange(DOWN, buff=0.55)\
            .shift(DOWN * 0.2)
        with self.voiceover(
            "Den vanligste feilen er å ta logaritmen før potensen er isolert. "
            f"{mark('wrong')}Da skriver mange at den naturlige logaritmen til tre e opphøyd i to x er tre ganger "
            f"to x. {mark('why')}Men tre ganger potensen er et produkt, og logaritmen til et produkt blir en sum. "
            f"{mark('right')}Riktig er den naturlige logaritmen til tre, pluss to x. "
            f"{mark('rest')}Regner du videre, får du samme svar som før: x er den naturlige logaritmen til to. "
            "Men det er lettere å dele på tre først."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(FadeIn(note))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("rest")
            self.play(Write(rest), run_time=2)
        self.clear()

        self.heading(4)
        wrong = MathTex(r"x = \frac{\ln 10}{\ln 2} = \ln 5", font_size=60, color=RED)
        why = MathTex(r"\frac{\ln 10}{\ln 2}", r"\neq", r"\ln \frac{10}{2}", font_size=52)
        why[1].set_color(RED)
        why_note = Text("brøk med logaritmer, ikke logaritmen til en brøk", font_size=26, color=MUTED)
        check = MathTex(r"\ln 5 \approx 1{,}61 \quad\text{og}\quad 2^{1{,}61} \approx 3{,}05 \neq 10",
                        font_size=44, color=MUTED)
        right = MathTex(r"x = \frac{\ln 10}{\ln 2} \approx 3{,}32", font_size=60, color=GREEN)
        VGroup(wrong, VGroup(why, why_note).arrange(DOWN, buff=0.2), check, right).arrange(DOWN, buff=0.5)\
            .shift(DOWN * 0.3)
        with self.voiceover(
            "Den andre feilen kommer helt til slutt. "
            f"{mark('wrong')}Svaret på to opphøyd i x lik ti er den naturlige logaritmen til ti, delt på den "
            "naturlige logaritmen til to. Det er fristende å dele ti på to, og svare den naturlige logaritmen "
            f"til fem. {mark('why')}Men det er en brøk med to logaritmer, ikke logaritmen til en brøk. Den "
            f"regelen finnes ikke. {mark('check')}Sjekk med tall: den naturlige logaritmen til fem er omtrent én "
            "komma seks én, og to opphøyd i én komma seks én er omtrent tre, ikke ti. "
            f"{mark('right')}Riktig svar er omtrent tre komma tre to."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.5)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(Write(why), FadeIn(why_note))
            self.wait_until_bookmark("check")
            self.play(FadeIn(check))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave ----------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2025 · Del 1 · Oppgave 3a", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Løs likningene", font_size=32),
            VGroup(Text("a)", font_size=32), MathTex(r"3^{3x+2} - 5 = 76", font_size=56)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2025. Den er fra del 1, så du har ingen hjelpemidler, "
            f"heller ikke kalkulator. {mark('task')}Løs likningen tre opphøyd i tre x pluss to, minus fem, lik "
            "syttiseks. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        calc = steps([
            (r"3^{3x+2} - 5", "=", "76"),
            (r"3^{3x+2}", "=", "81"),
            (r"(3x + 2) \cdot \ln 3", "=", r"\ln 81"),
            (r"(3x + 2) \cdot \ln 3", "=", r"4\ln 3"),
            (r"3x + 2", "=", "4"),
            ("x", "=", r"\frac{2}{3}"),
        ], 46, 0.3).move_to(LEFT * 2.0 + DOWN * 0.35)
        notes = VGroup(*(MathTex(n, font_size=36, color=MUTED) for n in (
            r"+\,5", r"\text{ta ln}", r"81 = 3^4", r":\ln 3", r"-\,2, \quad :3",
        )))
        for note, row in zip(notes, calc[1:]):
            note.next_to(calc, RIGHT, 1.0).match_y(row)
        # the whole exponent 3x + 2 comes down, in a parenthesis
        exp_mark = SurroundingRectangle(calc[2][0][:6], color=ACCENT, buff=0.06, corner_radius=0.05)
        box = SurroundingRectangle(calc[5], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            "Først isolerer vi potensen. "
            f"{mark('s1')}Legg til fem på begge sider: tre opphøyd i tre x pluss to er åttien. "
            f"{mark('s2')}Ta så den naturlige logaritmen på begge sider. Hele eksponenten, tre x pluss to, "
            "kommer ned som en faktor, så sett parentes rundt den."
        ):
            self.play(Write(calc[0]))
            self.wait_until_bookmark("s1")
            self.play(Write(calc[1]), FadeIn(notes[0], shift=LEFT * 0.15))
            self.wait_until_bookmark("s2")
            self.play(Write(calc[2]), FadeIn(notes[1], shift=LEFT * 0.15))
            self.play(Create(exp_mark))

        with self.voiceover(
            f"{mark('s3')}Uten kalkulator kan du ikke regne ut den naturlige logaritmen til åttien. Men åttien "
            "er tre i fjerde, så den er fire ganger den naturlige logaritmen til tre. "
            f"{mark('s4')}Del begge sider på den naturlige logaritmen til tre. Da står det tre x pluss to lik "
            f"fire. {mark('s5')}Tre x er to, og x er to tredjedeler."
        ):
            self.wait_until_bookmark("s3")
            self.play(FadeOut(exp_mark), Write(calc[3]), FadeIn(notes[2], shift=LEFT * 0.15))
            self.wait_until_bookmark("s4")
            self.play(Write(calc[4]), FadeIn(notes[3], shift=LEFT * 0.15))
            self.wait_until_bookmark("s5")
            self.play(Write(calc[5]), FadeIn(notes[4], shift=LEFT * 0.15))
            self.play(Create(box))
        self.wait(0.5)
        self.clear()

        self.heading(5)
        check_head = Text("Kontroll", font_size=28, color=MUTED)
        check = MathTex(r"3^{3 \cdot \frac{2}{3} + 2} - 5", "=", r"3^4 - 5", "=", r"81 - 5", "=", "76", font_size=50)
        check[6].set_color(GREEN)
        short_head = Text("Snarvei: samme grunntall", font_size=28, color=ACCENT)
        short = MathTex(r"3^{3x+2} = 81 = 3^4", r"\;\Rightarrow\;", r"3x + 2 = 4", r"\;\Rightarrow\;",
                        r"x = \frac{2}{3}", font_size=46)
        VGroup(
            VGroup(check_head, check).arrange(DOWN, aligned_edge=LEFT, buff=0.3),
            VGroup(short_head, short).arrange(DOWN, aligned_edge=LEFT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=1.0).move_to(DOWN * 0.3)
        with self.voiceover(
            f"Sjekk svaret. {mark('chk')}Med x lik to tredjedeler blir eksponenten to pluss to, altså fire. "
            "Tre i fjerde er åttien, og åttien minus fem er syttiseks. Det stemmer. "
            f"{mark('short')}Ser du med en gang at åttien er tre i fjerde, kan du gå raskere: to potenser med "
            "samme grunntall er like bare når eksponentene er like. Da får du tre x pluss to lik fire direkte."
        ):
            self.play(FadeIn(check_head))
            self.wait_until_bookmark("chk")
            self.play(Write(check), run_time=2.5)
            self.wait_until_bookmark("short")
            self.play(FadeIn(short_head), Write(short), run_time=2)
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card_rules = rules(54, 0.4)
        box = SurroundingRectangle(card_rules, color=ACCENT, buff=0.3, corner_radius=0.1,
                                   fill_color=FILL, fill_opacity=0.25)
        VGroup(box, card_rules).move_to(UP * 1.3)
        recap = VGroup(
            Text("1. Isoler potensen: flytt ledd og del på faktoren foran", font_size=28),
            Text("2. Ta ln på begge sider, så kommer eksponenten ned", font_size=28),
            Text("3. Del på ln a. Er b ≤ 0, finnes det ingen løsning", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.5)
        fit(recap, config.frame_width - 1.5)
        more = fit(VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(DOWN, buff=0.12), config.frame_width - 1.0).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Kort oppsummert: i en eksponentiallikning står x i eksponenten. Isoler potensen først. Ta så den "
            "naturlige logaritmen på begge sider, så kommer eksponenten ned som en faktor, og del til slutt "
            "på logaritmen til grunntallet. Er høyresiden null eller negativ, finnes det ingen løsning. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(card_rules))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
