"""Innsettingsmetoden · Matematikk 1T · Likninger og ulikheter · Likningssystemer.

Content: server/knowledge_base/1t/likninger-og-ulikheter/likningssystemer.md, rule «Innsettingsmetoden»,
and the key points on a line and a parabola, checking in both equations and naming the variables.
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 2, oppgave 2, Utdanningsdirektoratet, PDF page 18 (bokmål).
(The topic file rewrites it as «Store og små kasser» with other numbers; the video uses the original
sacks of dog food.) The solutions are our own. Every number was checked with sympy: y = 2x − 1 and
3x + y = 9 give (2, 3), 3x + (2x − 1) = 5x − 1, 5x = 10, 2 · 2 − 1 = 3, 3 · 2 + 3 = 9; y = x² − 1 and
y = x + 1 give x² − x − 2 = (x − 2)(x + 1) and the points (2, 3) and (−1, 0); exam: x + y = 80 and
4,5x + 12y = 720 give 4,5x + 12(80 − x) = 4,5x + 960 − 12x, −7,5x = −240, x = 32, y = 48,
4,5 · 32 + 12 · 48 = 144 + 576 = 720, and the lines y = 80 − x and y = 60 − 0,375x meet in (32, 48);
mistake 1: 4,5x + 12 · 80 − x = 720 gives 3,5x = −240 and x = −480/7 ≈ −68,6; mistake 2:
x + (80 − x) = 80 gives 80 = 80.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/likningssystemer/innsettingsmetoden.py Innsettingsmetoden
Both passes:           ./render.sh scenes/1t/likningssystemer/innsettingsmetoden.py Innsettingsmetoden [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TOPIC_URL = "enkellaering.no/pensum/1t/likninger-og-ulikheter/likningssystemer"
AGENDA = [
    "Hva er innsettingsmetoden?",
    "Et eksempel steg for steg",
    "Linje og parabel",
    "Ekte eksamensoppgave",
    "Vanlige feil",
    "Oppsummering",
]


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def crossing(point) -> Dot:
    """The solution: a filled dot with a dark ring, visible on both lines."""
    return Dot(point, radius=0.13, color=FILL).set_stroke(FG, width=3)


def system(top: Mobject, bottom: Mobject, top_eq: Mobject, bottom_eq: Mobject) -> VGroup:
    """Two equations stacked with their = signs lined up, and a brace in front."""
    pair = VGroup(top, bottom).arrange(DOWN, buff=0.35)
    top.shift(RIGHT * (bottom_eq.get_x() - top_eq.get_x()))
    return VGroup(Brace(pair, LEFT, color=FG), pair)


def lines_axes() -> tuple[Axes, Mobject, Mobject, VGroup]:
    """y = 2x − 1 and 3x + y = 9 (y = 9 − 3x), crossing in (2, 3), on the left half of the screen."""
    axes = Axes(
        x_range=[-1, 5, 1], y_range=[-2, 10, 2], x_length=6, y_length=5.2,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
    ).shift(LEFT * 3.4 + DOWN * 0.4)
    first = axes.plot(lambda x: 2 * x - 1, x_range=[-0.2, 5], color=FG, stroke_width=5)
    second = axes.plot(lambda x: 9 - 3 * x, x_range=[-1 / 3, 11 / 3], color=ACCENT, stroke_width=5)
    labels = VGroup(
        MathTex("y = 2x - 1", font_size=36).move_to(axes.c2p(4.35, 4.7)),
        MathTex("3x + y = 9", font_size=36, color=ACCENT).move_to(axes.c2p(1.7, 8.8)),
    )
    return axes, first, second, labels


class Innsettingsmetoden(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.line_and_parabola()
        self.exam_task()
        self.mistakes()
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

    # --- intro: two lines that cross, then the agenda ------------------------------------------

    def intro(self):
        axes, first, second, labels = lines_axes()
        dot = crossing(axes.c2p(2, 3))
        unknown = MathTex(r"(\,?,\ ?\,)", font_size=36).next_to(dot, RIGHT, 0.3)

        title = fit(Text("Innsettingsmetoden", font_size=64, weight=BOLD), 6.2)
        sub = fit(Text("Matematikk 1T · Likningssystemer", font_size=26, color=MUTED), 6.2)
        top, bottom = MathTex("y", "=", "2x - 1", font_size=48), MathTex("3x +", "y", "= 9", font_size=48)
        pair = system(top, bottom, top[1], bottom[2][0])
        card = SurroundingRectangle(pair, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, pair)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, first, second, labels, right, brand)

        with self.voiceover(
            f"To linjer, og de krysser hverandre i ett punkt. {mark('dot')}Det punktet ligger på begge linjene, "
            f"{mark('sys')}så det oppfyller begge likningene samtidig: y er lik to x minus én, og tre x pluss y "
            f"er lik ni. {mark('q')}Men hvilket punkt er det? Du kan prøve å lese det av grafen. "
            f"{mark('f')}Med innsettingsmetoden regner du det ut nøyaktig, uten å tegne noe."
        ):
            self.play(Indicate(first, color=FG, scale_factor=1.03), Indicate(second, color=ACCENT, scale_factor=1.03))
            self.wait_until_bookmark("dot")
            self.play(GrowFromCenter(dot), Flash(dot, color=ACCENT, line_length=0.25), run_time=0.8)
            self.wait_until_bookmark("sys")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
            self.wait_until_bookmark("q")
            self.play(FadeIn(unknown, shift=LEFT * 0.15))
            self.wait_until_bookmark("f")
            self.play(Indicate(title, color=ACCENT, scale_factor=1.05), run_time=1.2)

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
            f"I denne videoen ser vi først {mark('r1')}hva innsettingsmetoden er. {mark('r2')}Så løser vi "
            f"systemet her steg for steg, {mark('r3')}og ser at metoden også virker når den ene grafen er en "
            f"parabel. {mark('r4')}Deretter løser vi en ekte eksamensoppgave, {mark('r5')}ser på to vanlige feil, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, first, second, labels, dot, unknown, brand)),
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
        top, bottom = MathTex("y", "=", "2x - 1", font_size=56), MathTex("3x +", "y", "= 9", font_size=56)
        pair = system(top, bottom, top[1], bottom[2][0]).move_to(UP * 1.4)
        note = Text("To ukjente, to likninger, begge skal stemme", font_size=28, color=MUTED).next_to(pair, DOWN, 0.4)
        steps = VGroup(
            *(
                VGroup(Text(n, font_size=34, color=ACCENT, weight=BOLD), Text(t, font_size=32)).arrange(RIGHT, buff=0.35)
                for n, t in (
                    ("1", "Løs én likning for én variabel"),
                    ("2", "Sett uttrykket inn i den andre likningen"),
                    ("3", "Løs, og sett svaret inn igjen"),
                )
            )
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(note, DOWN, 0.6)
        with self.voiceover(
            "Et likningssystem er to likninger med to ukjente, her x og y. "
            f"{mark('note')}Løsningen er de verdiene av x og y som får begge likningene til å stemme. "
            "En likning med to ukjente kan du ikke løse alene. Innsettingsmetoden gjør derfor de to likningene "
            "om til én."
        ):
            self.play(Write(pair), run_time=1.5)
            self.wait_until_bookmark("note")
            self.play(FadeIn(note))

        with self.voiceover(
            f"Den har tre steg. {mark('s1')}Først løser du den ene likningen for den ene variabelen, for eksempel y. "
            f"Da får du et uttrykk for y. {mark('s2')}Så setter du det uttrykket inn for y i den andre likningen. "
            "Nå har du én likning med bare én ukjent, og den løser du som vanlig. "
            f"{mark('s3')}Til slutt setter du svaret inn igjen, og finner den andre variabelen. "
            f"{mark('when')}Metoden passer best når en variabel allerede står alene, slik y gjør her."
        ):
            for i, key in enumerate(("s1", "s2", "s3")):
                self.wait_until_bookmark(key)
                self.play(FadeIn(steps[i], shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("when")
            self.play(top[0].animate.set_color(ACCENT), Circumscribe(top, color=ACCENT, fade_out=True), run_time=1.2)
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        top, bottom = MathTex("y", "=", "2x - 1", font_size=48), MathTex("3x +", "y", "= 9", font_size=48)
        pair = system(top, bottom, top[1], bottom[2][0]).move_to(LEFT * 4 + UP * 1.4)
        alone = Text("står alene", font_size=24, color=ACCENT).next_to(top, UP, 0.3).align_to(top, LEFT)

        steps = [
            MathTex("3x +", "(", "2x - 1", ")", "= 9", font_size=48),
            MathTex("5x - 1 = 9", font_size=48),
            MathTex("5x = 10", font_size=48),
            MathTex("x =", "2", font_size=48),
        ]
        steps[0][2].set_color(ACCENT)
        column = VGroup(*steps).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 2.4 + UP * 0.6)
        x_box = SurroundingRectangle(steps[3], color=ACCENT, buff=0.15, corner_radius=0.06)
        back = MathTex(r"y = 2 \cdot", "2", "- 1 = 3", font_size=48).next_to(pair, DOWN, 1.0).align_to(pair, LEFT)
        back[1].set_color(ACCENT)

        with self.voiceover(
            "Vi tar systemet fra starten. "
            f"{mark('y')}I den første likningen står y allerede alene: y er lik to x minus én. Steg én er altså "
            f"gjort. {mark('ins')}Nå setter vi to x minus én inn der det står y i den andre likningen. Sett "
            "parentes rundt, så ser du hva som er satt inn: tre x pluss parentes to x minus én, er lik ni."
        ):
            self.play(Write(pair), run_time=1.5)
            self.wait_until_bookmark("y")
            self.play(top[2].animate.set_color(ACCENT), FadeIn(alone, shift=DOWN * 0.1))
            self.wait_until_bookmark("ins")
            self.play(Indicate(bottom[1], color=ACCENT, scale_factor=1.4))
            self.play(
                TransformFromCopy(bottom[0], steps[0][0]),
                TransformFromCopy(top[2], steps[0][2]),
                FadeIn(steps[0][1], steps[0][3]),
                TransformFromCopy(bottom[2], steps[0][4]),
                run_time=1.5,
            )

        with self.voiceover(
            f"Nå er det bare x igjen. {mark('a')}Tre x pluss to x er fem x, så fem x minus én er lik ni. "
            f"{mark('b')}Legg til én på begge sider: fem x er lik ti. {mark('c')}Og del på fem: x er lik to."
        ):
            for key, eq in zip("abc", steps[1:]):
                self.wait_until_bookmark(key)
                self.play(Write(eq))
            self.play(Create(x_box))

        with self.voiceover(
            f"Men vi er bare halvveis. Vi trenger y også. {mark('back')}Sett x lik to inn i likningen der y står "
            f"alene: {mark('y')}y er lik to ganger to minus én, altså tre."
        ):
            self.wait_until_bookmark("back")
            self.play(TransformFromCopy(steps[3][1], back[1]), run_time=1.2)
            self.wait_until_bookmark("y")
            self.play(Write(back[0]), Write(back[2]))
            self.play(Create(SurroundingRectangle(back, color=ACCENT, buff=0.15, corner_radius=0.06)))
        self.clear()

        self.heading(2)
        answer = MathTex(r"x = 2", r"\quad \text{og} \quad", r"y = 3", font_size=56)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        checks = VGroup(
            MathTex(r"2 \cdot 2 - 1 = 3", r"\ \checkmark", font_size=44, color=GREEN),
            MathTex(r"3 \cdot 2 + 3 = 9", r"\ \checkmark", font_size=44, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        left = VGroup(VGroup(answer, answer_box), checks).arrange(DOWN, buff=0.8).move_to(RIGHT * 3.6 + UP * 0.2)
        axes, first, second, labels = lines_axes()
        dot = crossing(axes.c2p(2, 3))
        point = MathTex(r"(2,\ 3)", font_size=36).next_to(dot, RIGHT, 0.3)
        with self.voiceover(
            "Løsningen er x lik to og y lik tre. "
            f"{mark('c1')}Kontroller i begge likningene. I den første: to ganger to minus én er tre. Det stemmer. "
            f"{mark('c2')}I den andre: tre ganger to pluss tre er ni. Det stemmer også. "
            f"{mark('graph')}Og på grafen ser du at linjene krysser hverandre nettopp i punktet to, tre."
        ):
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("c1")
            self.play(Write(checks[0]))
            self.wait_until_bookmark("c2")
            self.play(Write(checks[1]))
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(first), Create(second), FadeIn(labels), run_time=1.5)
            self.play(GrowFromCenter(dot), FadeIn(point, shift=LEFT * 0.15))
        self.clear()

    # --- 3 · linje og parabel ----------------------------------------------------------------------

    def line_and_parabola(self):
        self.section(3)
        axes = Axes(
            x_range=[-3, 3, 1], y_range=[-2, 8, 2], x_length=5.6, y_length=5.0,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 24},
        ).shift(LEFT * 3.6 + DOWN * 0.5)
        parabola = axes.plot(lambda x: x * x - 1, x_range=[-3, 3], color=FG, stroke_width=5)
        line = axes.plot(lambda x: x + 1, x_range=[-3, 3], color=ACCENT, stroke_width=5)
        graph_labels = VGroup(
            MathTex("y = x^2 - 1", font_size=34).next_to(axes.c2p(-3, 8), RIGHT, 0.25),
            MathTex("y = x + 1", font_size=34, color=ACCENT).move_to(axes.c2p(2.5, 0.9)),
        )
        dots = VGroup(*(crossing(axes.c2p(x, y)) for x, y in ((-1, 0), (2, 3))))

        top, bottom = MathTex("y", "=", "x^2 - 1", font_size=44), MathTex("y", "=", "x + 1", font_size=44)
        pair = system(top, bottom, top[1], bottom[1])
        steps = [
            MathTex("x + 1", "=", "x^2 - 1", font_size=44),
            MathTex("x^2 - x - 2 = 0", font_size=44),
            MathTex("(x - 2)(x + 1) = 0", font_size=44),
            MathTex(r"x = 2 \quad \text{eller} \quad x = -1", font_size=44),
        ]
        steps[0][0].set_color(ACCENT)
        column = VGroup(pair, *steps).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.2 + DOWN * 0.3)
        with self.voiceover(
            "Innsettingsmetoden virker også når den ene likningen er av andre grad. "
            f"{mark('sys')}Her er y lik x i andre minus én en parabel, og y lik x pluss én er en linje. "
            f"{mark('dots')}De skjærer hverandre i to punkter, så nå venter vi to løsninger. "
            f"{mark('ins')}y står alene i begge. Sett x pluss én inn for y i den første: x pluss én er lik "
            "x i andre minus én."
        ):
            self.play(Create(axes), Create(parabola), Create(line), FadeIn(graph_labels), run_time=1.5)
            self.wait_until_bookmark("sys")
            self.play(Write(pair))
            self.wait_until_bookmark("dots")
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4))
            self.wait_until_bookmark("ins")
            self.play(bottom[2].animate.set_color(ACCENT))
            self.play(
                TransformFromCopy(bottom[2], steps[0][0]),
                TransformFromCopy(top[1:], steps[0][1:]),
                run_time=1.5,
            )

        with self.voiceover(
            f"{mark('zero')}Samle alt på én side, så får du x i andre minus x minus to er lik null. Det er en "
            f"andregradslikning. {mark('fac')}Den kan du løse med a-b-c-formelen, eller faktorisere: parentes "
            f"x minus to, ganger parentes x pluss én. {mark('sol')}Det gir x lik to, eller x lik minus én."
        ):
            for key, eq in zip(("zero", "fac", "sol"), steps[1:]):
                self.wait_until_bookmark(key)
                self.play(Write(eq))
        self.play(FadeOut(VGroup(pair, *steps)), run_time=0.6)

        ys = VGroup(
            MathTex(r"x = 2:", r"\quad y = 2 + 1 = 3", font_size=44),
            MathTex(r"x = -1:", r"\quad y = -1 + 1 = 0", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        answer = MathTex(r"(2,\ 3) \quad \text{og} \quad (-1,\ 0)", font_size=50)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        VGroup(ys, VGroup(answer, answer_box)).arrange(DOWN, buff=0.8).move_to(RIGHT * 3.4 + UP * 0.2)
        points = VGroup(
            MathTex(r"(-1,\ 0)", font_size=32).next_to(dots[0], LEFT, 0.25).shift(UP * 0.3),
            MathTex(r"(2,\ 3)", font_size=32).next_to(dots[1], UL, 0.1),
        )
        with self.voiceover(
            f"Nå må du finne y for begge x-verdiene. Bruk linja, den er enklest. {mark('y1')}x lik to gir y lik "
            f"to pluss én, altså tre. {mark('y2')}x lik minus én gir y lik minus én pluss én, altså null. "
            f"{mark('ans')}Systemet har to løsninger: punktene to, tre og minus én, null. Akkurat der linja "
            "skjærer parabelen."
        ):
            for key, row, p in zip(("y1", "y2"), ys, reversed(points)):
                self.wait_until_bookmark(key)
                self.play(Write(row), FadeIn(p))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
            self.play(*(Flash(d, color=ACCENT, line_length=0.25) for d in dots))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 2 · Oppgave 2", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # Word for word from the exam (PDF page 18); only the line breaks are ours.
        task = VGroup(
            *(
                Text(t, font_size=30)
                for t in (
                    "En butikk selger små og store sekker med hundemat.",
                    "De små sekkene veier 4,5 kg, og de store veier 12 kg.",
                    "En dag solgte butikken 80 sekker. Sekkene veide til sammen 720 kg.",
                    "Hvor mange små og hvor mange store sekker solgte butikken denne dagen?",
                )
            )
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        task[2].shift(DOWN * 0.2)
        task[3].shift(DOWN * 0.4)
        fit(task, 11.5)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2025, del to. "
            f"{mark('task')}En butikk selger små og store sekker med hundemat. De små sekkene veier fire komma fem "
            "kilo, og de store veier tolv kilo. En dag solgte butikken åtti sekker. Sekkene veide til sammen "
            "sju hundre og tjue kilo. Hvor mange små og hvor mange store sekker solgte butikken denne dagen? "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
        self.wait(1)
        self.clear()

        self.heading(4)
        names = VGroup(
            VGroup(MathTex("x", font_size=44), Text("= antall små sekker", font_size=30)).arrange(RIGHT, buff=0.2),
            VGroup(MathTex("y", font_size=44), Text("= antall store sekker", font_size=30)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        count, weight = MathTex("x + y", "=", "80", font_size=44), MathTex("4{,}5x + 12y", "=", "720", font_size=44)
        pair = system(count, weight, count[1], weight[1])
        notes = VGroup(
            Text("antall", font_size=24, color=MUTED).next_to(count, RIGHT, 0.4),
            Text("kg", font_size=24, color=MUTED).next_to(weight, RIGHT, 0.4),
        )
        notes[0].align_to(notes[1], LEFT)
        left = VGroup(names, VGroup(pair, notes)).arrange(DOWN, aligned_edge=LEFT, buff=0.8).move_to(LEFT * 3.6 + UP * 0.6)
        with self.voiceover(
            f"{mark('var')}Start med å si hva bokstavene betyr: x er antall små sekker, og y er antall store sekker. "
            f"{mark('eq1')}Teksten gir to opplysninger. Det ble solgt åtti sekker, så x pluss y er lik åtti. "
            f"{mark('eq2')}Og vekten: hver lille sekk veier fire komma fem kilo og hver store tolv, til sammen sju "
            "hundre og tjue: fire komma fem x pluss tolv y er lik sju hundre og tjue."
        ):
            self.wait_until_bookmark("var")
            self.play(FadeIn(names, shift=RIGHT * 0.2))
            self.wait_until_bookmark("eq1")
            self.play(FadeIn(pair[0]), Write(count), FadeIn(notes[0]))
            self.wait_until_bookmark("eq2")
            self.play(Write(weight), FadeIn(notes[1]))

        steps = [
            MathTex("y =", "80 - x", font_size=44),
            MathTex("4{,}5x + 12", "(", "80 - x", ")", "= 720", font_size=44),
            MathTex("4{,}5x + 960 - 12x = 720", font_size=44),
            MathTex("-7{,}5x = -240", font_size=44),
            MathTex("x =", "32", font_size=44),
            MathTex("y = 80 -", "32", "= 48", font_size=44),
        ]
        for eq, i in ((steps[0], 1), (steps[1], 2), (steps[4], 1), (steps[5], 1)):
            eq[i].set_color(ACCENT)
        column = VGroup(*steps).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.2 + DOWN * 0.3)
        with self.voiceover(
            f"{mark('iso')}Den første er lettest å løse for y: y er lik åtti minus x. "
            f"{mark('ins')}Sett det inn for y i den andre, med parentes: fire komma fem x, pluss tolv ganger "
            f"parentes åtti minus x, er lik sju hundre og tjue. {mark('exp')}Tolv skal ganges med begge leddene "
            "i parentesen: tolv ganger åtti er ni hundre og seksti, og tolv ganger minus x er minus tolv x."
        ):
            self.wait_until_bookmark("iso")
            self.play(Write(steps[0]))
            self.wait_until_bookmark("ins")
            self.play(Indicate(weight[0][7], color=ACCENT, scale_factor=1.5))  # the y in 12y
            self.play(
                TransformFromCopy(weight[0][:7], steps[1][0]),
                FadeIn(steps[1][1], steps[1][3]),
                TransformFromCopy(steps[0][1], steps[1][2]),
                TransformFromCopy(weight[1:], steps[1][4]),
                run_time=1.5,
            )
            self.wait_until_bookmark("exp")
            self.play(Write(steps[2]))

        with self.voiceover(
            f"{mark('col')}Fire komma fem x minus tolv x er minus sju komma fem x. Flytt ni hundre og seksti over, "
            f"så står det sju hundre og tjue minus ni hundre og seksti, altså minus to hundre og førti. "
            f"{mark('x')}Del på minus sju komma fem: x er lik trettito. {mark('y')}Da er y lik åtti minus trettito, "
            "altså førtiåtte."
        ):
            self.wait_until_bookmark("col")
            self.play(Write(steps[3]))
            self.wait_until_bookmark("x")
            self.play(Write(steps[4]))
            self.wait_until_bookmark("y")
            self.play(Write(steps[5][0]), TransformFromCopy(steps[4][1], steps[5][1]), Write(steps[5][2]))
            self.play(Create(SurroundingRectangle(VGroup(steps[4], steps[5]), color=ACCENT, buff=0.15,
                                                  corner_radius=0.06)))
        self.clear()

        self.heading(4)
        check = VGroup(
            MathTex(r"4{,}5 \cdot 32 + 12 \cdot 48", font_size=42),
            MathTex(r"= 144 + 576 = 720", r"\ \checkmark", font_size=42),
            MathTex(r"32 + 48 = 80", r"\ \checkmark", font_size=42),
        ).set_color(GREEN).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        check[2].shift(DOWN * 0.2)
        answer = VGroup(Text("Butikken solgte 32 små", font_size=34), Text("og 48 store sekker.", font_size=34)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.15
        )
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.3, corner_radius=0.08)
        left = VGroup(check, VGroup(answer, answer_box)).arrange(DOWN, buff=0.9).move_to(LEFT * 3.5 + UP * 0.2)
        axes = Axes(
            x_range=[0, 90, 10], y_range=[0, 90, 10], x_length=5.6, y_length=5.0,
            axis_config={"color": AXIS, "font_size": 24},
        ).move_to(RIGHT * 3.6 + DOWN * 0.4)
        axes.x_axis.add_numbers([20, 40, 60, 80], font_size=24)
        axes.y_axis.add_numbers([20, 40, 60, 80], font_size=24)
        axis_names = VGroup(
            Text("små", font_size=24, color=MUTED).next_to(axes.x_axis.get_end(), DOWN, 0.3),
            Text("store", font_size=24, color=MUTED).next_to(axes.y_axis.get_end(), LEFT, 0.2),
        )
        first = axes.plot(lambda x: 80 - x, x_range=[0, 80], color=FG, stroke_width=5)
        second = axes.plot(lambda x: 60 - 0.375 * x, x_range=[0, 90], color=ACCENT, stroke_width=5)
        dot = crossing(axes.c2p(32, 48))
        point = MathTex(r"(32,\ 48)", font_size=34).next_to(dot, DL, 0.1)
        line_labels = VGroup(
            MathTex("x + y = 80", font_size=28).move_to(axes.c2p(44, 13)),
            MathTex("4{,}5x + 12y = 720", font_size=28, color=ACCENT).move_to(axes.c2p(68, 50)),
        )
        with self.voiceover(
            f"{mark('check')}Kontroller vekten: fire komma fem ganger trettito er hundre og førtifire, og tolv ganger "
            f"førtiåtte er fem hundre og syttiseks. Til sammen sju hundre og tjue. {mark('count')}Og trettito pluss "
            f"førtiåtte er åtti sekker. Begge stemmer. {mark('ans')}Svar med en hel setning: butikken solgte "
            f"trettito små og førtiåtte store sekker. {mark('graph')}Tegner du de to linjene, skjærer de hverandre "
            "nettopp i trettito, førtiåtte."
        ):
            self.wait_until_bookmark("check")
            self.play(Write(check[:2]), run_time=2)
            self.wait_until_bookmark("count")
            self.play(Write(check[2]))
            self.wait_until_bookmark("ans")
            self.play(FadeIn(answer), Create(answer_box))
            self.wait_until_bookmark("graph")
            self.play(Create(axes), FadeIn(axis_names), Create(first), Create(second), run_time=1.5)
            self.play(GrowFromCenter(dot), FadeIn(point, shift=UP * 0.15), FadeIn(line_labels))
        self.clear()

    # --- 5 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(5)
        wrong = VGroup(
            MathTex(r"4{,}5x + 12 \cdot 80 - x = 720", font_size=48, color=RED),
            MathTex(r"3{,}5x = -240 \quad \Rightarrow \quad x \approx -68{,}6", font_size=48, color=RED),
        ).arrange(DOWN, buff=0.35)
        why = Text("Et negativt antall sekker?", font_size=30, color=MUTED)
        right = MathTex(r"12(80 - x) = 960 - 12x", font_size=48, color=GREEN)
        VGroup(wrong, why, right).arrange(DOWN, buff=0.6).shift(DOWN * 0.2)
        with self.voiceover(
            "Den vanligste feilen er å glemme parentesen. "
            f"{mark('wrong')}Skriver du tolv ganger åtti minus x uten parentes, blir bare åttitallet ganget med tolv. "
            f"{mark('x')}Da får du tre komma fem x er lik minus to hundre og førti, og x blir omtrent minus "
            f"sekstiåtte komma seks. {mark('why')}Et negativt antall sekker! Det kan ikke stemme. "
            f"{mark('right')}Med parentes ganges begge leddene med tolv: ni hundre og seksti minus tolv x."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong[0]))
            self.wait_until_bookmark("x")
            self.play(Write(wrong[1]))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why), Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(5)
        wrong2 = VGroup(
            MathTex(r"y = 80 - x", r"\quad \text{inn i} \quad", r"x + y = 80", font_size=44),
            MathTex(r"x + (80 - x) = 80", font_size=48, color=RED),
            MathTex(r"80 = 80", font_size=48, color=RED),
        ).arrange(DOWN, buff=0.35)
        wrong2[0][1].set_color(MUTED)
        why2 = Text("Sant, men det sier ingenting om x", font_size=30, color=MUTED)
        right2 = MathTex(r"4{,}5x + 12(80 - x) = 720", font_size=48, color=GREEN)
        VGroup(wrong2, why2, right2).arrange(DOWN, buff=0.55).shift(DOWN * 0.2)
        with self.voiceover(
            "Den andre feilen er å sette uttrykket tilbake i den samme likningen som du løste. "
            f"{mark('wrong')}Setter du y er lik åtti minus x inn i x pluss y er lik åtti, {mark('gone')}forsvinner x, "
            f"{mark('eq')}og du står igjen med åtti er lik åtti. {mark('why')}Det er sant, men det forteller deg "
            "ingenting, for du har bare skrevet den samme likningen to ganger. "
            f"{mark('right')}Sett alltid inn i den andre likningen."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2[0]))
            self.wait_until_bookmark("gone")
            self.play(Write(wrong2[1]))
            self.wait_until_bookmark("eq")
            self.play(Write(wrong2[2]))
            self.wait_until_bookmark("why")
            self.play(FadeIn(why2))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        idea = MathTex("y = ", "2x - 1", r"\quad \Rightarrow \quad", "3x + (", "2x - 1", ") = 9", font_size=56)
        for i in (1, 4):
            idea[i].set_color(ACCENT)
        idea.shift(UP * 1.7)
        box = SurroundingRectangle(idea, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Løs én likning for én variabel", font_size=28),
            Text("2. Sett uttrykket inn i den andre, med parentes", font_size=28),
            Text("3. Løs likningen med én ukjent", font_size=28),
            Text("4. Sett inn igjen og finn den andre variabelen", font_size=28),
            Text("5. Kontroller i begge likningene", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: løs den ene likningen for én variabel, og sett uttrykket inn i den andre likningen, "
            "med parentes. Løs likningen med én ukjent, og sett svaret inn igjen for å finne den andre variabelen. "
            f"Kontroller til slutt i begge likningene. {mark('more')}Vil du øve mer, finner du oppgaver med hint og "
            "løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(idea))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=3)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
