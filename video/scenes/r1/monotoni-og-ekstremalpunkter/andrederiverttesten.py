"""Andrederiverttesten · Matematikk R1 · Funksjonsdrøfting · Monotoni og ekstremalpunkter.

Content: server/knowledge_base/r1/funksjonsdrofting/monotoni-og-ekstremalpunkter.md, rule «Andrederiverttesten».
Exam task: Eksamen R1 vår 2026 (REA3056, LK20), del 1, oppgave 2, Utdanningsdirektoratet, PDF page 13
(bokmål). The video shows the task's text and b), and solves c) with the second-derivative test.
The solutions are our own. Every number on screen was checked with sympy:
f(x) = x³ − 3x gives f'(x) = 3x² − 3, zero for x = −1 and x = 1, and f''(x) = 6x; f''(−1) = −6,
f''(1) = 6, f(−1) = −1 + 3 = 2, f(1) = 1 − 3 = −2; at x = −2, f''(−2) = −12 but f'(−2) = 9;
x⁴, −x⁴ and x³ all have f'(0) = f''(0) = 0 (f' goes − to +, + to −, and stays +); y = 3 − x² has
f'' = −2 and y = x² + 1/2 has f'' = 2. The exam's f(x) = eˣ(6 − eˣ) has f'(x) = 2eˣ(3 − eˣ)
= 6eˣ − 2e²ˣ, zero only for x = ln 3, f''(x) = 6eˣ − 4e²ˣ, e^(ln 3) = 3, e^(2 ln 3) = 9,
f''(ln 3) = 6·3 − 4·9 = −18 and f(ln 3) = 3(6 − 3) = 9.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/r1/monotoni-og-ekstremalpunkter/andrederiverttesten.py Andrederiverttesten
With voice:            uv run manim -ql scenes/r1/monotoni-og-ekstremalpunkter/andrederiverttesten.py Andrederiverttesten
Final:                 uv run manim -qh scenes/r1/monotoni-og-ekstremalpunkter/andrederiverttesten.py Andrederiverttesten
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it: both lines assume f'(a) = 0.
RULE = [
    r"f'(a) = 0 \text{ og } f''(a) < 0 \;\Rightarrow\; \text{toppunkt}",
    r"f'(a) = 0 \text{ og } f''(a) > 0 \;\Rightarrow\; \text{bunnpunkt}",
]
TOPIC_URL = "enkellaering.no/pensum/r1/funksjonsdrofting/monotoni-og-ekstremalpunkter"
AGENDA = [
    "Hva sier testen?",
    "Et eksempel",
    "Hvorfor virker den?",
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


def tangent(axes: Axes, x0: float, y0: float, slope: float, half: float = 1.6) -> Line:
    """The tangent through (x0, y0), drawn with the same length on screen however steep it is."""
    p = axes.c2p(x0, y0)
    d = axes.c2p(x0 + 1, y0 + slope) - p
    d = d / np.linalg.norm(d) * half
    return Line(p - d, p + d, color=ACCENT, stroke_width=5)


def f(x: float) -> float:
    return x**3 - 3 * x


def cubic_axes() -> tuple[Axes, Mobject]:
    """Axes and graph for the example f(x) = x³ − 3x, which leaves y = ±4 at x ≈ ±2,196."""
    axes = Axes(
        x_range=[-2.5, 2.5, 1], y_range=[-4, 4, 2], x_length=5.4, y_length=5.6,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": 22},
    )
    return axes, axes.plot(f, x_range=[-2.195, 2.195], color=FG, stroke_width=5)


def highlight(axes: Axes, fn, x0: float, x1: float) -> Mobject:
    """A wide yellow marker stroke behind a piece of the graph."""
    return axes.plot(fn, x_range=[x0, x1], color=FILL, stroke_width=26).set_z_index(-1)


def extreme(axes: Axes, x0: float, y0: float, half: float = 0.55) -> VGroup:
    """A flat tangent and a dot at a top or bottom point."""
    return VGroup(tangent(axes, x0, y0, 0, half), Dot(axes.c2p(x0, y0), radius=0.1, color=ACCENT))


def face(smile: bool) -> tuple[VGroup, VGroup]:
    """A face whose mouth bends up (f'' > 0) or down (f'' < 0), and the flat tangent at the mouth's tip."""
    head = Circle(radius=1.3, color=ACCENT, stroke_width=4, fill_color=FILL, fill_opacity=0.4)
    eyes = VGroup(*(Dot([s * 0.45, 0.4, 0], radius=0.12, color=FG) for s in (-1, 1)))
    tip = -0.75 if smile else -0.3
    sign = 1 if smile else -1
    mouth = FunctionGraph(lambda t: tip + sign * 0.9 * t * t, x_range=[-0.65, 0.65], color=FG, stroke_width=6)
    flat = VGroup(
        Line([-0.5, tip, 0], [0.5, tip, 0], color=ACCENT, stroke_width=5),
        Dot([0, tip, 0], radius=0.09, color=ACCENT),
    )
    return VGroup(head, eyes, mouth), flat


class Andrederiverttesten(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.the_rule()
        self.example()
        self.why()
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

    def rule_card(self, font_size: float) -> VGroup:
        rule = VGroup(*(MathTex(r, font_size=font_size) for r in RULE)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rule)

    # --- intro: two flat tangents, which is the top? then the agenda ----------------------

    def intro(self):
        axes, graph = cubic_axes()
        axes.move_to(LEFT * 3.6 + DOWN * 0.4)
        graph = axes.plot(f, x_range=[-2.195, 2.195], color=FG, stroke_width=5)
        label = MathTex(r"f(x) = x^3 - 3x", font_size=40).next_to(axes, UP, 0.1)
        top, bottom = extreme(axes, -1, 2), extreme(axes, 1, -2)
        q_top = MathTex("?", font_size=56, color=ACCENT).move_to(axes.c2p(-1, 3))
        q_bot = MathTex("?", font_size=56, color=ACCENT).move_to(axes.c2p(1, -3))
        hl_top, hl_bot = highlight(axes, f, -1.65, -0.35), highlight(axes, f, 0.35, 1.65)

        title = fit(Text("Andrederiverttesten", font_size=80, weight=BOLD), 6.4)
        sub = Text("Matematikk R1 · Funksjonsdrøfting", font_size=26, color=MUTED)
        card = self.rule_card(36)
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.5 + UP * 0.2)
        fit(right, 6.6)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, label, right, brand)

        with self.voiceover(
            "Grafen til f av x lik x i tredje minus tre x har to punkter der tangenten er vannrett. "
            f"{mark('flat')}I begge punktene er f derivert lik null. "
            f"{mark('which')}Men hvilket er et toppunkt, og hvilket er et bunnpunkt, hvis du ikke har grafen "
            f"foran deg? {mark('bend')}Se på hvordan grafen bøyer seg. Rundt det ene punktet bøyer den seg nedover, "
            f"som en sur munn. {mark('smile')}Rundt det andre bøyer den seg oppover, som et smil. "
            f"{mark('rule')}Den bøyningen kan du regne ut med den andrederiverte. Det er andrederiverttesten."
        ):
            self.play(LaggedStart(Create(top), Create(bottom), lag_ratio=0.4), run_time=1.5)
            self.wait_until_bookmark("flat")
            self.play(Indicate(top[0], color=ACCENT), Indicate(bottom[0], color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("which")
            self.play(FadeIn(q_top, scale=0.6), FadeIn(q_bot, scale=0.6))
            self.wait_until_bookmark("bend")
            self.play(Create(hl_top), run_time=1.2)
            self.wait_until_bookmark("smile")
            self.play(Create(hl_bot), run_time=1.2)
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
            f"I denne videoen ser vi først {mark('r1')}hva testen sier, og et triks for å huske den. "
            f"{mark('r2')}Så finner vi topp- og bunnpunktet på grafen du så nå, {mark('r3')}og ser kort hvorfor "
            f"testen virker. {mark('r4')}Vi går gjennom feilene som koster flest poeng, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, label, top, bottom, q_top, q_bot, hl_top, hl_bot, brand)),
                right.animate.move_to(LEFT * 3.5),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier testen ------------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        flat = MathTex(r"f'(a) = 0", font_size=60)
        flat_note = Text("vannrett tangent", font_size=28, color=MUTED)
        top = MathTex(r"f''(a) < 0", r"\;\Rightarrow\;", r"\text{toppunkt}", font_size=60)
        bot = MathTex(r"f''(a) > 0", r"\;\Rightarrow\;", r"\text{bunnpunkt}", font_size=60)
        zero = MathTex(r"f''(a) = 0", r"\;\Rightarrow\;", r"\text{testen sier ingenting}", font_size=48, color=MUTED)
        for m in (top, bot):
            m[2].set_color(ACCENT)
        first = VGroup(flat, flat_note).arrange(RIGHT, buff=0.5)
        VGroup(first, top, bot, zero).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(DOWN * 0.2)
        flat_note.align_to(flat, DOWN)
        with self.voiceover(
            "Andrederiverttesten bruker du i et punkt a der f derivert av a er null, altså der tangenten er "
            f"vannrett. {mark('top')}Er f dobbeltderivert av a mindre enn null, er punktet et toppunkt. "
            f"{mark('bot')}Er f dobbeltderivert av a større enn null, er det et bunnpunkt. "
            f"{mark('zero')}Men er f dobbeltderivert av a lik null, sier testen ingenting. Det kommer vi tilbake til."
        ):
            self.play(Write(flat), FadeIn(flat_note, shift=LEFT * 0.2))
            self.wait_until_bookmark("top")
            self.play(Write(top), run_time=1.5)
            self.wait_until_bookmark("bot")
            self.play(Write(bot), run_time=1.5)
            self.wait_until_bookmark("zero")
            self.play(FadeIn(zero, shift=UP * 0.15))
        self.clear()

        self.heading(1)
        sad, sad_flat = face(smile=False)
        happy, happy_flat = face(smile=True)
        VGroup(sad, sad_flat).move_to(LEFT * 3.3 + UP * 0.9)
        VGroup(happy, happy_flat).move_to(RIGHT * 3.3 + UP * 0.9)

        def labels(sign: str, side: str, kind: str, under: Mobject) -> VGroup:
            return VGroup(
                MathTex(rf"f''(a) {sign} 0", font_size=48),
                Text(side, font_size=26, color=MUTED),
                Text(kind, font_size=34, color=ACCENT, weight=BOLD),
            ).arrange(DOWN, buff=0.22).next_to(under, DOWN, 0.4)

        sad_text = labels("<", "minus: sur munn, hul side ned", "toppunkt", sad)
        happy_text = labels(">", "pluss: smil, hul side opp", "bunnpunkt", happy)
        with self.voiceover(
            f"Her er et triks for å huske det. {mark('sad')}Minus gir en sur munn. Grafen bøyer seg nedover, "
            f"med hul side ned, {mark('sad_t')}og den vannrette tangenten ligger på toppen. Det er et toppunkt. "
            f"{mark('happy')}Pluss gir et smil. Grafen bøyer seg oppover, med hul side opp, som en skål. "
            f"{mark('happy_t')}Da ligger den vannrette tangenten i bunnen, og punktet er et bunnpunkt."
        ):
            self.wait_until_bookmark("sad")
            self.play(FadeIn(sad, scale=0.8), FadeIn(sad_text[:2], shift=UP * 0.15))
            self.wait_until_bookmark("sad_t")
            self.play(Create(sad_flat), FadeIn(sad_text[2], shift=UP * 0.15))
            self.wait_until_bookmark("happy")
            self.play(FadeIn(happy, scale=0.8), FadeIn(happy_text[:2], shift=UP * 0.15))
            self.wait_until_bookmark("happy_t")
            self.play(Create(happy_flat), FadeIn(happy_text[2], shift=UP * 0.15))
        self.wait(0.5)
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        lines = VGroup(
            MathTex(r"f(x) = x^3 - 3x", font_size=52),
            MathTex(r"f'(x) = 3x^2 - 3", font_size=52),
            MathTex(r"3x^2 - 3 = 0 \;\Rightarrow\; x^2 = 1 \;\Rightarrow\; x = -1 \text{ eller } x = 1", font_size=52),
            MathTex(r"f''(x) = 6x", font_size=52),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(DOWN * 0.1)
        fit(lines, config.frame_width - 1.5)
        notes = VGroup(
            Text("vannrett tangent", font_size=26, color=MUTED).next_to(lines[2], DOWN, 0.15, aligned_edge=RIGHT),
            Text("deriver én gang til", font_size=26, color=MUTED).next_to(lines[3], RIGHT, 0.6),
        )
        lines[3].set_color(ACCENT)
        with self.voiceover(
            "La oss bruke testen på funksjonen fra starten, f av x lik x i tredje minus tre x. "
            f"{mark('d1')}Først deriverer vi: f derivert av x er tre x i andre minus tre. "
            f"{mark('zero')}Så setter vi den lik null. Det gir x i andre lik én, så x er minus én eller én. "
            f"Der er tangenten vannrett. {mark('d2')}Nå deriverer vi én gang til. Tre x i andre blir seks x, "
            "og minus tre forsvinner. Den andrederiverte er seks x."
        ):
            self.play(Write(lines[0]))
            self.wait_until_bookmark("d1")
            self.play(Write(lines[1]))
            self.wait_until_bookmark("zero")
            self.play(Write(lines[2]), run_time=2)
            self.play(FadeIn(notes[0]))
            self.wait_until_bookmark("d2")
            self.play(Write(lines[3]), FadeIn(notes[1], shift=LEFT * 0.2))
        self.wait(0.5)
        self.clear()

        self.heading(2)
        axes, graph = cubic_axes()
        VGroup(axes, graph).move_to(LEFT * 3.9 + DOWN * 0.45)
        hl_top, hl_bot = highlight(axes, f, -1.65, -0.35), highlight(axes, f, 0.35, 1.65)
        top, bottom = extreme(axes, -1, 2), extreme(axes, 1, -2)
        top_lab = MathTex(r"(-1,\ 2)", font_size=34, color=ACCENT).next_to(axes.c2p(-1, 2), UP, 0.25)
        bot_lab = MathTex(r"(1,\ -2)", font_size=34, color=ACCENT).next_to(axes.c2p(1, -2), DOWN, 0.25)
        d2 = MathTex(r"f''(x) = 6x", font_size=40, color=ACCENT)
        r1 = MathTex(r"f''(-1) = -6 < 0", r"\;\Rightarrow\;", r"\text{toppunkt}", font_size=42)
        r2 = MathTex(r"f(-1) = -1 + 3 = 2", font_size=42)
        r3 = MathTex(r"f''(1) = 6 > 0", r"\;\Rightarrow\;", r"\text{bunnpunkt}", font_size=42)
        r4 = MathTex(r"f(1) = 1 - 3 = -2", font_size=42)
        for r in (r1, r3):
            r[2].set_color(ACCENT)
        answer = VGroup(
            MathTex(r"\text{Toppunkt } (-1,\ 2)", font_size=44),
            MathTex(r"\text{Bunnpunkt } (1,\ -2)", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        col = VGroup(d2, VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
                     VGroup(r3, r4).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
                     VGroup(answer_box, answer)).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        col.move_to(RIGHT * 3.0 + DOWN * 0.3)
        with self.voiceover(
            f"{mark('m1')}Sett inn x lik minus én i den andrederiverte. Seks ganger minus én er minus seks. "
            "Det er negativt. Grafen bøyer seg nedover, som en sur munn, så x lik minus én gir et toppunkt. "
            f"{mark('y1')}y-koordinaten finner du ved å sette minus én inn i f. Minus én pluss tre er to. "
            f"{mark('p1')}Så x lik én. Seks ganger én er seks, og det er positivt. Grafen smiler, og der er et "
            f"bunnpunkt. {mark('y2')}f av én er én minus tre, altså minus to. "
            f"{mark('ans')}Toppunktet er minus én, to, og bunnpunktet er én, minus to. Du trengte ingen fortegnslinje."
        ):
            self.play(Create(axes), Create(graph), FadeIn(d2), run_time=1.5)
            self.wait_until_bookmark("m1")
            self.play(Write(r1[0]), run_time=1.2)
            self.play(Create(hl_top), Create(top), Write(r1[1:]))
            self.wait_until_bookmark("y1")
            self.play(Write(r2), FadeIn(top_lab, shift=DOWN * 0.1))
            self.wait_until_bookmark("p1")
            self.play(Write(r3[0]), run_time=1.2)
            self.play(Create(hl_bot), Create(bottom), Write(r3[1:]))
            self.wait_until_bookmark("y2")
            self.play(Write(r4), FadeIn(bot_lab, shift=UP * 0.1))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 3 · hvorfor virker den -----------------------------------------------------------------

    def why(self):
        self.section(3)

        def panel(fn, label: str, signs: tuple[str, str, str]) -> tuple[Axes, Mobject, VGroup]:
            axes = Axes(x_range=[-1.8, 1.8, 1], y_range=[-0.5, 3.5, 1], x_length=4.6, y_length=3.4,
                        axis_config={"color": AXIS}, tips=False)
            graph = axes.plot(fn, x_range=[-1.7, 1.7], color=FG, stroke_width=5)
            name = MathTex(label, font_size=34, color=MUTED).next_to(axes, UP, 0.1)
            row = VGroup(MathTex(r"f'", font_size=34, color=MUTED))
            for x0, s in zip((-1.2, 0, 1.2), signs):
                row.add(MathTex(s, font_size=44).move_to(axes.c2p(x0, 0)).shift(DOWN * 0.55))
            row[0].next_to(row[1], LEFT, 0.6)
            return axes, VGroup(graph, name), row

        def top_fn(x):
            return 3 - x * x

        def bot_fn(x):
            return x * x + 0.5

        lax, lgraph, lrow = panel(top_fn, r"y = 3 - x^2", ("+", "0", "-"))
        rax, rgraph, rrow = panel(bot_fn, r"y = x^2 + \tfrac{1}{2}", ("-", "0", "+"))
        VGroup(lax, lgraph, lrow).move_to(LEFT * 3.4 + UP * 0.5)
        VGroup(rax, rgraph, rrow).move_to(RIGHT * 3.4 + UP * 0.5)
        a = ValueTracker(-1.2)
        moving = always_redraw(lambda: tangent(lax, a.get_value(), top_fn(a.get_value()), -2 * a.get_value(), 1.0))
        dot = always_redraw(lambda: Dot(lax.c2p(a.get_value(), top_fn(a.get_value())), radius=0.1, color=ACCENT))

        def ghost() -> Mobject:
            """A faint copy of the moving tangent, left behind so all three slopes stay on screen."""
            return moving.copy().clear_updaters().set_stroke(opacity=0.35)

        l_out = VGroup(
            MathTex(r"f' \text{ synker} \;\Rightarrow\; f''(a) < 0", font_size=40),
            Text("toppunkt", font_size=32, color=ACCENT, weight=BOLD),
        ).arrange(DOWN, buff=0.2).next_to(lrow, DOWN, 0.45).set_x(lax.get_x())
        r_tans = VGroup(*(tangent(rax, x0, bot_fn(x0), 2 * x0, 0.8) for x0 in (-1.2, 0, 1.2)))
        r_dot = Dot(rax.c2p(0, 0.5), radius=0.1, color=ACCENT)
        r_out = VGroup(
            MathTex(r"f' \text{ øker} \;\Rightarrow\; f''(a) > 0", font_size=40),
            Text("bunnpunkt", font_size=32, color=ACCENT, weight=BOLD),
        ).arrange(DOWN, buff=0.2).next_to(rrow, DOWN, 0.45).set_x(rax.get_x())
        with self.voiceover(
            "Hvorfor virker dette? Husk at f dobbeltderivert er den deriverte av f derivert. "
            f"{mark('move')}Følg tangenten over toppen. Først peker den oppover, så f derivert er positiv. "
            f"{mark('mid')}På toppen er den vannrett, {mark('end')}og etterpå peker den nedover. "
            "Stigningstallet synker hele veien, fra pluss til minus. "
            f"{mark('neg')}Når f derivert synker, er den deriverte av den negativ. Derfor er f dobbeltderivert "
            f"mindre enn null i et toppunkt. {mark('bot')}I et bunnpunkt er det omvendt: f derivert øker fra minus "
            f"til pluss, og f dobbeltderivert er positiv. {mark('line')}Ser du på fortegnene, er det akkurat "
            "fortegnslinjen for f derivert. Testen er bare en snarvei til samme svar."
        ):
            self.play(Create(lax), Create(lgraph), run_time=1.2)
            self.wait_until_bookmark("move")
            self.add(moving, dot)
            self.play(FadeIn(lrow[0]), FadeIn(lrow[1], shift=UP * 0.1))
            self.wait_until_bookmark("mid")
            self.add(ghost())
            self.play(a.animate.set_value(0), FadeIn(lrow[2], shift=UP * 0.1), run_time=1.5)
            self.wait_until_bookmark("end")
            self.add(ghost())
            self.play(a.animate.set_value(1.2), FadeIn(lrow[3], shift=UP * 0.1), run_time=1.5)
            self.wait_until_bookmark("neg")
            self.play(FadeIn(l_out, shift=UP * 0.15))
            self.wait_until_bookmark("bot")
            self.play(Create(rax), Create(rgraph), run_time=1)
            self.play(LaggedStart(*(Create(t) for t in r_tans), lag_ratio=0.4), FadeIn(r_dot), FadeIn(rrow),
                      run_time=1.5)
            self.play(FadeIn(r_out, shift=UP * 0.15))
            self.wait_until_bookmark("line")
            self.play(Circumscribe(lrow, color=ACCENT, fade_out=True), Circumscribe(rrow, color=ACCENT, fade_out=True),
                      run_time=1.5)
        moving.clear_updaters()
        dot.clear_updaters()
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong = MathTex(r"f''(a) = 0 \;\Rightarrow\; \text{terrassepunkt}", font_size=46, color=RED)
        minis = VGroup()
        for label, fn, kind in (
            (r"y = x^4", lambda x: x**4, "bunnpunkt"),
            (r"y = -x^4", lambda x: -(x**4), "toppunkt"),
            (r"y = x^3", lambda x: x**3, "terrassepunkt"),
        ):
            ax = Axes(x_range=[-1.3, 1.3, 1], y_range=[-1.3, 1.3, 1], x_length=2.8, y_length=2.4,
                      axis_config={"color": AXIS}, tips=False)
            lim = 1.2 ** (1 / 4) if "4" in label else 1.2 ** (1 / 3)  # stay inside |y| <= 1,2
            gr = ax.plot(fn, x_range=[-lim, lim], color=FG, stroke_width=5)
            ax.set_stroke(opacity=0)  # only sets the size: a visible x-axis would hide under the tangent
            flat = extreme(ax, 0, 0, 0.5)
            name = MathTex(label, font_size=36)
            info = VGroup(
                MathTex(r"f''(0) = 0", font_size=32, color=MUTED),
                Text(kind, font_size=28, color=ACCENT, weight=BOLD),
            ).arrange(DOWN, buff=0.15)
            minis.add(VGroup(name, VGroup(ax, gr, flat), info).arrange(DOWN, buff=0.2))
        minis.arrange(RIGHT, buff=1.0)
        fix = MathTex(r"f''(a) = 0:\ \text{lag fortegnslinje for } f'", font_size=42, color=GREEN)
        VGroup(wrong, minis, fix).arrange(DOWN, buff=0.4).move_to(DOWN * 0.35)
        cross = Cross(wrong, stroke_color=RED, stroke_width=5)
        with self.voiceover(
            "Den vanligste feilen er å konkludere når f dobbeltderivert av a er null. "
            f"{mark('wrong')}Mange tror at det betyr et terrassepunkt. {mark('graphs')}Men se på disse tre "
            "funksjonene: x i fjerde, minus x i fjerde og x i tredje. Alle tre har vannrett tangent i null, "
            f"og alle tre har andrederivert lik null der. {mark('kinds')}Likevel har x i fjerde et bunnpunkt, "
            f"minus x i fjerde et toppunkt, og bare x i tredje har et terrassepunkt. {mark('fix')}Når f dobbeltderivert "
            "av a er null, sier testen altså ingenting. Da lager du en fortegnslinje for f derivert i stedet."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.wait_until_bookmark("graphs")
            self.play(LaggedStart(*(FadeIn(VGroup(m[0], m[1], m[2][0])) for m in minis), lag_ratio=0.4),
                      run_time=2)
            self.wait_until_bookmark("kinds")
            self.play(LaggedStart(*(FadeIn(m[2][1], shift=UP * 0.1) for m in minis), lag_ratio=0.5), run_time=1.5)
            self.play(Create(cross))
            self.wait_until_bookmark("fix")
            self.play(Write(fix))
            self.play(Create(SurroundingRectangle(fix, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        axes, graph = cubic_axes()
        VGroup(axes, graph).move_to(LEFT * 3.9 + DOWN * 0.45)
        pt = VGroup(tangent(axes, -2, -2, 9, 1.1), Dot(axes.c2p(-2, -2), radius=0.1, color=ACCENT))
        pt_lab = MathTex(r"x = -2", font_size=32, color=ACCENT).next_to(axes.c2p(-2, -2), RIGHT, 0.3)
        wrong2 = MathTex(r"f''(-2) = -12 < 0 \;\Rightarrow\; \text{toppunkt}", font_size=44, color=RED)
        why2 = VGroup(
            MathTex(r"f'(-2) = 9 \neq 0", font_size=44),
            Text("grafen stiger bratt her", font_size=28, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        right2 = MathTex(r"\text{Først } f'(a) = 0\text{, så } f''(a)", font_size=44, color=GREEN)
        col = VGroup(wrong2, why2, right2).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(RIGHT * 3.1)
        with self.voiceover(
            "En annen feil er å bruke testen i et punkt der tangenten ikke er vannrett. "
            f"{mark('wrong')}I x lik minus to er f dobbeltderivert lik minus tolv. Den er negativ, men det betyr "
            f"ikke at det er et toppunkt der. {mark('why')}f derivert av minus to er ni, så grafen stiger bratt "
            f"i punktet. Den bøyer seg nedover, men den er ikke på toppen. {mark('fix')}Testen gjelder bare der "
            "f derivert er null. Finn alltid de punktene først."
        ):
            self.play(Create(axes), Create(graph), run_time=1.2)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2), Create(pt[1]), FadeIn(pt_lab))
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(Create(pt[0]), FadeIn(why2, shift=UP * 0.15))
            self.wait_until_bookmark("fix")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)
        task = MathTex(r"f(x) = x^3 - 3x \qquad f''(-1) = -6 < 0", font_size=44, color=MUTED)
        wrong3 = MathTex(r"\text{Toppunkt } (-1,\ -6)", font_size=56, color=RED)
        note3 = MathTex(r"-6 \text{ er } f''(-1)\text{, ikke } y", font_size=36, color=RED)
        right3 = MathTex(r"f(-1) = -1 + 3 = 2 \;\Rightarrow\; \text{Toppunkt } (-1,\ 2)", font_size=56, color=GREEN)
        VGroup(task, VGroup(wrong3, note3).arrange(DOWN, buff=0.25), right3).arrange(DOWN, buff=0.7).shift(DOWN * 0.2)
        fit(right3, config.frame_width - 1.5)
        with self.voiceover(
            "Den siste feilen handler om y-koordinaten. "
            f"{mark('wrong')}Noen svarer toppunkt minus én, minus seks, fordi de tar tallet fra den andrederiverte. "
            f"{mark('right')}Men f dobbeltderivert forteller bare hva slags punkt det er. y-koordinaten finner du "
            "ved å sette x-verdien inn i f selv. f av minus én er to, så toppunktet er minus én, to."
        ):
            self.play(FadeIn(task))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong3))
            self.play(Create(Cross(wrong3, stroke_color=RED, stroke_width=5)), FadeIn(note3))
            self.wait_until_bookmark("right")
            self.play(Write(right3))
            self.play(Create(SurroundingRectangle(right3, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2026 · Del 1 · Oppgave 2", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.2)
        stem = VGroup(
            Text("En funksjon f er gitt ved", font_size=30),
            MathTex(r"f(x) = e^x\left(6 - e^x\right)", font_size=48),
        ).arrange(DOWN, buff=0.3)
        part_b = VGroup(
            Text("b) Vis at", font_size=26, color=MUTED),
            MathTex(r"f'(x) = 2e^x\left(3 - e^x\right).", font_size=38, color=MUTED),
        ).arrange(RIGHT, buff=0.2)
        part_c = VGroup(
            Text("c) Bestem koordinatene til eventuelle topp- eller bunnpunkter på grafen til f.", font_size=26),
            Text("Avgjør om eventuelle punkter er topp- eller bunnpunkter.", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        part_c[1].shift(RIGHT * 0.33)  # under the text, not the «c)»
        parts = VGroup(part_b, part_c).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        task = VGroup(stem, parts).arrange(DOWN, buff=0.5)
        frame = SurroundingRectangle(task, color=LINE, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.45)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2026. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('stem')}En funksjon f er gitt ved f av x lik e opphøyd i x, ganger seks minus e opphøyd i x. "
            f"{mark('b')}I oppgave b skal du vise at f derivert er to e opphøyd i x, ganger tre minus e opphøyd i x. "
            f"Det uttrykket bruker vi. {mark('c')}I c skal du finne topp- og bunnpunktene og avgjøre hva slags "
            "punkter det er. Det er akkurat jobben til andrederiverttesten. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("stem")
            self.play(FadeIn(frame), Write(stem), run_time=2)
            self.wait_until_bookmark("b")
            self.play(FadeIn(part_b, shift=UP * 0.1))
            self.wait_until_bookmark("c")
            self.play(FadeIn(part_c, shift=UP * 0.1))
        self.wait(1)
        self.clear()

        self.heading(5)
        steps = VGroup(
            MathTex(r"f'(x) = 2e^x\left(3 - e^x\right) = 0", font_size=46),
            MathTex(r"2e^x > 0 \text{ for alle } x", font_size=46, color=MUTED),
            MathTex(r"3 - e^x = 0 \;\Rightarrow\; e^x = 3 \;\Rightarrow\; x = \ln 3", font_size=46),
            MathTex(r"f'(x) = 6e^x - 2e^{2x}", font_size=46),
            MathTex(r"f''(x) = 6e^x - 4e^{2x}", font_size=46, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to(DOWN * 0.3)
        chain = MathTex(r"\text{kjerneregelen: } \left(e^{2x}\right)' = 2e^{2x}", font_size=34, color=MUTED).next_to(steps[4], RIGHT, 0.6)
        with self.voiceover(
            f"{mark('f1')}Først finner vi hvor tangenten er vannrett, så vi setter f derivert lik null. "
            f"{mark('pos')}To e opphøyd i x er alltid positiv, så den faktoren blir aldri null. "
            f"{mark('ln')}Da må tre minus e opphøyd i x være null. Det gir e opphøyd i x lik tre, og x er den "
            "naturlige logaritmen til tre, l-n tre."
        ):
            self.wait_until_bookmark("f1")
            self.play(Write(steps[0]), run_time=1.5)
            self.wait_until_bookmark("pos")
            self.play(FadeIn(steps[1], shift=UP * 0.1))
            self.wait_until_bookmark("ln")
            self.play(Write(steps[2]), run_time=2)
        with self.voiceover(
            f"{mark('d1')}Så trenger vi den andrederiverte. Det er lettest å gange ut først: f derivert er seks e "
            f"opphøyd i x minus to e opphøyd i to x. {mark('d2')}Deriverer vi igjen, får vi seks e opphøyd i x minus "
            "fire e opphøyd i to x. Husk kjerneregelen på det siste leddet: to x gir en ekstra toer."
        ):
            self.wait_until_bookmark("d1")
            self.play(Write(steps[3]), run_time=1.5)
            self.wait_until_bookmark("d2")
            self.play(Write(steps[4]), run_time=1.5)
            self.play(FadeIn(chain, shift=LEFT * 0.2))
        self.wait(0.5)
        self.clear()

        self.heading(5)

        def ex(x):
            return 6 * np.exp(x) - np.exp(2 * x)

        ln3 = np.log(3)
        axes = Axes(
            x_range=[-3, 2, 1], y_range=[-3, 10, 3], x_length=5.2, y_length=5.6,  # ticks at 3, 6, 9 clear the graph
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 22},
        ).move_to(LEFT * 4.0 + DOWN * 0.45)
        graph = axes.plot(ex, x_range=[-3, np.log(3 + np.sqrt(12))], color=FG, stroke_width=5)  # down to y = −3
        hl = highlight(axes, ex, ln3 - 0.55, ln3 + 0.45)
        top = extreme(axes, ln3, 9, 0.8)
        top_lab = MathTex(r"(\ln 3,\ 9)", font_size=34, color=ACCENT).next_to(axes.c2p(ln3, 9), UP, 0.2)
        rows = VGroup(
            MathTex(r"e^{\ln 3} = 3 \qquad e^{2\ln 3} = 3^2 = 9", font_size=40, color=MUTED),
            MathTex(r"f''(\ln 3) = 6 \cdot 3 - 4 \cdot 9 = -18 < 0", font_size=40),
            MathTex(r"\Rightarrow\; \text{toppunkt}", font_size=40, color=ACCENT),
            MathTex(r"f(\ln 3) = 3\left(6 - 3\right) = 9", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        answer = MathTex(r"\text{Toppunkt } (\ln 3,\ 9)", font_size=48)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        col = VGroup(rows, VGroup(answer_box, answer)).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        col.move_to(RIGHT * 2.9 + DOWN * 0.3)
        with self.voiceover(
            f"{mark('e')}Nå setter vi inn l-n tre. e opphøyd i l-n tre er tre, og e opphøyd i to l-n tre er tre i "
            f"andre, altså ni. {mark('calc')}Da blir f dobbeltderivert av l-n tre lik seks ganger tre minus fire "
            f"ganger ni. Atten minus trettiseks er minus atten. {mark('top')}Det er negativt. Sur munn, så punktet "
            f"er et toppunkt. {mark('y')}y-koordinaten finner vi i f. e opphøyd i l-n tre er tre, så f av l-n tre "
            f"er tre ganger seks minus tre, altså ni. {mark('ans')}Grafen har toppunkt i l-n tre, ni. "
            "f derivert er bare null ett sted, så det finnes ingen bunnpunkter."
        ):
            self.play(Create(axes), Create(graph), run_time=1.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(rows[0], shift=UP * 0.1))
            self.wait_until_bookmark("calc")
            self.play(Write(rows[1]), run_time=2)
            self.wait_until_bookmark("top")
            self.play(Write(rows[2]), Create(hl), Create(top))
            self.wait_until_bookmark("y")
            self.play(Write(rows[3]), FadeIn(top_lab, shift=DOWN * 0.1))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card = self.rule_card(48).shift(UP * 1.5)
        recap = VGroup(
            MathTex(r"\text{1. Løs } f'(x) = 0", font_size=36),
            MathTex(r"\text{2. Regn ut } f''(a) \text{ i hvert punkt}", font_size=36),
            MathTex(r"\text{3. Minus: sur munn og toppunkt. Pluss: smil og bunnpunkt}", font_size=36),
            MathTex(r"\text{4. } f''(a) = 0\text{: bruk fortegnslinjen for } f'", font_size=36),
            MathTex(r"\text{5. Finn y-koordinaten i } f", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.4)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: finn først punktene der f derivert er null. "
            f"{mark('s2')}Regn ut den andrederiverte i hvert av dem. {mark('s3')}Minus betyr sur munn og toppunkt, "
            f"pluss betyr smil og bunnpunkt. {mark('s4')}Er den null, sier testen ingenting, og du bruker "
            f"fortegnslinjen. {mark('s5')}Og husk y-koordinaten: den finner du i f. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]), FadeIn(recap[0], shift=RIGHT * 0.2))
            for i in range(2, 6):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(recap[i - 1], shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
