"""abc-formelen · Matematikk 1T · Likninger og ulikheter · Andregradslikninger.

Content: server/knowledge_base/1t/likninger-og-ulikheter/andregradslikninger.md, rule «abc-formelen».
Exam task: Eksamen 1T vår 2023 (MAT1021, LK20), del 1, oppgave 2, Utdanningsdirektoratet, PDF page 13.
The solutions are our own. Every number was checked: x² − 4x + 3 = 0 gives 1 and 3 (D = 4);
dividing only the root gives 5, and 5² − 4·5 + 3 = 8; c = 4 and 5 give D = 0 and −4;
x² − 2x − 8 = 0 gives 4 and −2 (D = 36).

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen
With voice:            uv run manim -ql scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen
Final:                 uv run manim -qh scenes/1t/andregradslikninger/abc_formelen.py AbcFormelen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

ABC = r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}"
# Glyph indices in MathTex(ABC)[0]: 4 is ±, 5..12 the root.
PM, ROOT = slice(4, 5), slice(5, 13)
TOPIC_URL = "enkellaering.no/pensum/1t/likninger-og-ulikheter/andregradslikninger"
AGENDA = [
    "Hva er abc-formelen?",
    "Et eksempel",
    "Hvor mange løsninger?",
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


def parabola_axes(x_length=6.0, y_length=5.0, font_size=24) -> Axes:
    return Axes(
        x_range=[-1, 5, 1], y_range=[-2, 6, 2], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": font_size},
    )


def parabola(axes: Axes, c: float = 3) -> Mobject:
    """y = x² − 4x + c, cut where it leaves the top of the axes (y = 6)."""
    half = (10 - c) ** 0.5
    return axes.plot(lambda x: x * x - 4 * x + c, x_range=[2 - half, 2 + half], color=FG, stroke_width=5)


class AbcFormelen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.how_many()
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

    # --- intro: a graph worth solving, then the agenda ---------------------------------------

    def intro(self):
        axes = parabola_axes().shift(LEFT * 3.4 + DOWN * 0.3)
        graph = parabola(axes)
        belly = axes.get_area(graph, x_range=[1, 3], color=FILL, opacity=0.7)
        label = MathTex("y", "=", "x^2 - 4x + 3", font_size=40).next_to(axes, UP, 0.15)

        title = fit(Text("abc-formelen", font_size=80, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Andregradslikninger", font_size=26, color=MUTED)
        formula = MathTex(ABC, font_size=50)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, belly, graph, label, right, brand)

        dots = VGroup(*(Dot(axes.c2p(x, 0), radius=0.12, color=ACCENT) for x in (1, 3)))
        equation = MathTex("x^2 - 4x + 3", "=", "0", font_size=40).move_to(label)
        with self.voiceover(
            f"Hvor krysser denne grafen x-aksen? {mark('roots')}Her, og her: i x lik én og x lik tre. "
            f"{mark('eq')}Å finne de to tallene er det samme som å løse likningen x i andre minus fire x "
            f"pluss tre er lik null. {mark('f')}Og formelen som alltid finner dem, er a-b-c-formelen."
        ):
            self.play(Indicate(graph, color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("roots")
            for d in dots:
                self.play(GrowFromCenter(d), Flash(d, color=ACCENT, line_length=0.25), run_time=0.6)
            self.wait_until_bookmark("eq")
            self.play(TransformMatchingTex(label, equation))
            self.wait_until_bookmark("f")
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
            f"I denne videoen ser vi først {mark('r1')}hva formelen sier. {mark('r2')}Så regner vi et eksempel "
            f"sammen, {mark('r3')}og ser hvordan du vet hvor mange løsninger en likning har. "
            f"{mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, belly, graph, equation, dots, brand)),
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
        eq = MathTex(r"a x^2 + b x + c = 0", font_size=84)
        cond = MathTex(r"a \neq 0", font_size=44, color=MUTED).next_to(eq, DOWN, 0.5)
        labels = VGroup(
            *(Text(n, font_size=26, color=ACCENT).next_to(eq[0][i], UP, 0.35) for i, n in ((0, "a"), (4, "b"), (7, "c")))
        )
        with self.voiceover(
            "En andregradslikning kan alltid skrives på denne formen: a x i andre, pluss b x, pluss c, er lik null. "
            f"{mark('a')}a, {mark('b')}b og {mark('c')}c er vanlige tall. "
            f"{mark('cond')}Det eneste kravet er at a ikke er null, for da forsvinner x i andre."
        ):
            self.play(Write(eq))
            for key, i, label in (("a", 0, labels[0]), ("b", 4, labels[1]), ("c", 7, labels[2])):
                self.wait_until_bookmark(key)
                self.play(eq[0][i].animate.set_color(ACCENT), FadeIn(label, shift=DOWN * 0.15), run_time=0.5)
            self.wait_until_bookmark("cond")
            self.play(FadeIn(cond))

        f = MathTex(ABC, font_size=88).shift(DOWN * 0.2)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.35, corner_radius=0.1)
        with self.voiceover(
            "a-b-c-formelen gir deg løsningene rett fra de tre tallene. "
            f"{mark('f')}Den ser slik ut: x er lik minus b, pluss minus kvadratroten av b i andre minus fire a c, "
            "alt delt på to a."
        ):
            self.play(VGroup(eq, labels, cond).animate.scale(0.5).to_edge(UP, buff=1.2))
            self.wait_until_bookmark("f")
            self.play(Write(f), run_time=3)
            self.play(Create(box))

        pm_note = Text("to svar: ett med +, ett med −", font_size=30, color=MUTED).next_to(box, DOWN, 0.5)
        always = Text("Virker på alle andregradslikninger", font_size=30, color=ACCENT).next_to(box, DOWN, 0.5)
        with self.voiceover(
            f"{mark('pm')}Pluss minus betyr at du regner to ganger: én gang med pluss, og én gang med minus. "
            "Derfor får du som regel to svar, akkurat som de to punktene på grafen. "
            f"{mark('always')}Og formelen virker på alle andregradslikninger, også dem du ikke klarer å faktorisere."
        ):
            self.wait_until_bookmark("pm")
            self.play(f[0][PM].animate.set_color(ACCENT).scale(1.4), FadeIn(pm_note))
            self.play(f[0][PM].animate.scale(1 / 1.4))
            self.wait_until_bookmark("always")
            self.play(FadeOut(pm_note), FadeIn(always, shift=UP * 0.15))
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        task = MathTex(r"x^2 - 4x + 3 = 0", font_size=48)
        coeffs = MathTex(r"a = 1", r"\qquad b = -4", r"\qquad c = 3", font_size=44, color=ACCENT)
        VGroup(task, coeffs).arrange(RIGHT, buff=1.0).to_edge(UP, buff=1.25)
        with self.voiceover(
            "La oss løse likningen fra starten: x i andre minus fire x pluss tre er lik null. "
            f"{mark('a')}a er én, {mark('b')}b er minus fire, ikke fire, for fortegnet hører med, "
            f"{mark('c')}og c er tre."
        ):
            self.play(Write(task))
            for key, part in (("a", coeffs[0]), ("b", coeffs[1]), ("c", coeffs[2])):
                self.wait_until_bookmark(key)
                self.play(FadeIn(part, shift=DOWN * 0.15), run_time=0.5)
                if key == "b":
                    self.play(Circumscribe(part, color=ACCENT), run_time=0.8)

        lines = [
            (r"x = \frac{-(-4) \pm \sqrt{(-4)^2 - 4 \cdot 1 \cdot 3}}{2 \cdot 1}",
             "Så setter vi inn i formelen. Sett parentes rundt minus fire, både foran og under rottegnet, "
             "så mister du ikke minustegnet."),
            (r"x = \frac{4 \pm \sqrt{16 - 12}}{2}",
             "Minus minus fire blir pluss fire. Minus fire i andre blir seksten, og fire ganger én ganger tre "
             "er tolv. Nede står det to."),
            (r"x = \frac{4 \pm \sqrt{4}}{2} = \frac{4 \pm 2}{2}",
             "Seksten minus tolv er fire, og kvadratroten av fire er to."),
        ]
        stack = VGroup()
        for tex, speech in lines:
            eq = MathTex(tex, font_size=44)
            with self.voiceover(speech):
                if stack:
                    eq.next_to(stack, DOWN, 0.35, LEFT)
                else:
                    eq.next_to(task, DOWN, 0.6).align_to(task, LEFT)
                self.play(Write(eq), run_time=1.6)
                stack.add(eq)

        split = MathTex(r"x = \frac{4 + 2}{2} = 3", r"\quad \text{eller} \quad", r"x = \frac{4 - 2}{2} = 1",
                        font_size=44).next_to(stack, DOWN, 0.35, LEFT)
        with self.voiceover(
            f"Nå bruker vi pluss minus. {mark('plus')}Med pluss får vi seks delt på to, altså tre. "
            f"{mark('minus')}Med minus får vi to delt på to, altså én."
        ):
            self.wait_until_bookmark("plus")
            self.play(Write(split[0]))
            self.wait_until_bookmark("minus")
            self.play(FadeIn(split[1]), Write(split[2]))
        self.clear()

        self.heading(2)
        answer = MathTex(r"x = 1", r"\quad \text{eller} \quad", r"x = 3", font_size=60)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        check = fit(MathTex(r"3^2 - 4 \cdot 3 + 3 = 9 - 12 + 3 = 0", font_size=40, color=GREEN), 6.2)
        left = VGroup(VGroup(answer, answer_box), check).arrange(DOWN, buff=0.8).move_to(LEFT * 3.5 + UP * 0.2)
        axes = parabola_axes(5.2, 4.4, 22).move_to(RIGHT * 3.6 + DOWN * 0.2)
        graph = parabola(axes)
        dots = VGroup(*(Dot(axes.c2p(x, 0), radius=0.11, color=ACCENT) for x in (1, 3)))
        with self.voiceover(
            f"Løsningene er x lik én og x lik tre, {mark('graph')}akkurat der grafen krysset x-aksen. "
            f"{mark('check')}Du kan også sjekke ved å sette inn: tre i andre, minus fire ganger tre, pluss tre, "
            "er ni minus tolv pluss tre. Det er null, så svaret stemmer."
        ):
            self.play(Write(answer), Create(answer_box))
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(graph), run_time=1.5)
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4))
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=2)
        self.clear()

    # --- 3 · hvor mange løsninger ---------------------------------------------------------------

    def how_many(self):
        self.section(3)
        axes = parabola_axes().shift(LEFT * 3.4 + DOWN * 0.4)
        c = ValueTracker(3)
        graph = always_redraw(lambda: parabola(axes, c.get_value()))

        def root_dots():
            r2 = 4 - c.get_value()  # roots are 2 ± √(4 − c)
            if r2 < -1e-9:
                return VGroup()
            r = max(r2, 0) ** 0.5
            return VGroup(*(Dot(axes.c2p(2 + s * r, 0), radius=0.11, color=ACCENT) for s in (-1, 1)))

        dots = always_redraw(root_dots)
        label = MathTex(r"y = x^2 - 4x + c", font_size=40).next_to(axes, UP, 0.15)

        head = VGroup(
            MathTex(r"b^2 - 4ac", font_size=48, color=ACCENT),
            Text("diskriminanten", font_size=28, color=MUTED),
        ).arrange(RIGHT, buff=0.35)
        rows = VGroup(
            *(
                VGroup(MathTex(tex, font_size=38), Text(text, font_size=26, color=MUTED)).arrange(
                    DOWN, aligned_edge=LEFT, buff=0.12
                )
                for tex, text in (
                    (r"c = 3:\quad 16 - 12 = 4 > 0", "to løsninger"),
                    (r"c = 4:\quad 16 - 16 = 0", "én løsning"),
                    (r"c = 5:\quad 16 - 20 = -4 < 0", "ingen løsning"),
                )
            )
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        right = fit(VGroup(head, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.6), 6.2).move_to(RIGHT * 3.6 + DOWN * 0.2)

        with self.voiceover(
            "Tallet under rottegnet, b i andre minus fire a c, har et eget navn: "
            f"{mark('d')}diskriminanten. Den forteller deg hvor mange løsninger likningen har, før du har regnet "
            f"ferdig. {mark('r1')}I eksemplet vårt ble den seksten minus tolv, altså fire. Den er positiv, "
            "og vi fikk to løsninger."
        ):
            first, first_dots = parabola(axes), root_dots()
            self.play(Create(axes), FadeIn(label), run_time=1.2)
            self.play(Create(first), LaggedStart(*(GrowFromCenter(d) for d in first_dots), lag_ratio=0.4))
            self.remove(first, *first_dots)
            self.add(graph, dots)  # the same picture, now following c
            self.wait_until_bookmark("d")
            self.play(FadeIn(head, shift=LEFT * 0.2))
            self.wait_until_bookmark("r1")
            self.play(FadeIn(rows[0], shift=LEFT * 0.2))

        with self.voiceover(
            f"{mark('up')}Hva om vi bytter tretallet med fire? {mark('r2')}Da blir diskriminanten seksten minus "
            "seksten, altså null. Grafen bare så vidt berører x-aksen, og vi får én løsning: x lik to."
        ):
            self.wait_until_bookmark("up")
            self.play(c.animate.set_value(4), run_time=2)
            self.wait_until_bookmark("r2")
            self.play(FadeIn(rows[1], shift=LEFT * 0.2))

        with self.voiceover(
            f"{mark('up')}Og med fem blir diskriminanten seksten minus tjue, altså minus fire. "
            f"{mark('r3')}Nå når grafen ikke ned til x-aksen i det hele tatt. Du kan ikke ta kvadratroten av et "
            "negativt tall, så likningen har ingen løsning."
        ):
            self.wait_until_bookmark("up")
            self.play(c.animate.set_value(5), run_time=2)
            self.wait_until_bookmark("r3")
            self.play(FadeIn(rows[2], shift=LEFT * 0.2))
        graph.clear_updaters()
        dots.clear_updaters()
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong1 = MathTex(r"-4^2 = -16", font_size=60, color=RED)
        right1 = MathTex(r"(-4)^2 = 16", font_size=60, color=GREEN)
        VGroup(wrong1, right1).arrange(DOWN, buff=0.9).shift(UP * 0.3)
        tip = Text("Alltid parentes rundt negative tall", font_size=30, color=MUTED).next_to(right1, DOWN, 0.7)
        with self.voiceover(
            "Den vanligste feilen skjer når b er negativ. "
            f"{mark('wrong')}Skriver du minus fire i andre uten parentes, får du minus seksten, for da er det bare "
            f"fireren som blir opphøyd. {mark('right')}Men b er minus fire, og minus fire ganger minus fire er pluss "
            f"seksten. {mark('tip')}Så: alltid parentes rundt negative tall, også på kalkulatoren."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong1))
            self.play(Create(Cross(wrong1, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right1))
            self.play(Create(SurroundingRectangle(right1, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        wrong2 = MathTex(r"x = 4 \pm \frac{2}{2} = 4 \pm 1", r"\quad \Rightarrow \quad x = 5 \text{ eller } x = 3",
                         font_size=48, color=RED)
        check = MathTex(r"x = 5:\quad 5^2 - 4 \cdot 5 + 3 = 8", r"\neq 0", font_size=44, color=MUTED)
        check[1].set_color(RED)
        right2 = MathTex(r"x = \frac{4 \pm 2}{2}", r"\quad \Rightarrow \quad x = 3 \text{ eller } x = 1",
                         font_size=48, color=GREEN)
        rows = VGroup(wrong2, check, right2).arrange(DOWN, buff=0.7).shift(DOWN * 0.2)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            f"Den andre feilen er å dele bare rota på to a. {mark('wrong')}Da får du fire pluss minus én, "
            f"altså fem eller tre. {mark('check')}Men sett fem inn i likningen: fem i andre, minus fire ganger fem, "
            f"pluss tre, blir åtte. Ikke null. Så fem er feil. {mark('right')}Brøkstreken står under hele telleren, "
            "så både fireren og toeren skal deles på to. Da får du tre eller én, som før."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.wait_until_bookmark("check")
            self.play(Write(check))
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2023 · Del 1 · Oppgave 2", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            Text("Funksjonen f er gitt ved", font_size=32),
            MathTex(r"f(x) = x^2 - 2x - 8", font_size=48),
            Text("I hvilke punkter skjærer grafen til funksjonen x-aksen?", font_size=32),
        ).arrange(DOWN, buff=0.35)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2023. "
            f"{mark('task')}Funksjonen f er gitt ved f av x er lik x i andre minus to x minus åtte. "
            "I hvilke punkter skjærer grafen til funksjonen x-aksen? "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        rows = [
            (MathTex(r"x^2 - 2x - 8 = 0", r"\qquad a = 1,\ b = -2,\ c = -8", font_size=44),
             "Grafen skjærer x-aksen der f av x er null, så vi løser x i andre minus to x minus åtte er lik null. "
             "Her er a én, b minus to og c minus åtte."),
            (MathTex(r"b^2 - 4ac = (-2)^2 - 4 \cdot 1 \cdot (-8) = 4 + 32 = 36", font_size=44),
             "Diskriminanten blir minus to i andre, minus fire ganger én ganger minus åtte. Det er fire pluss "
             "trettito, altså trettiseks. Positiv, så vi får to punkter."),
            (MathTex(r"x = \frac{-(-2) \pm \sqrt{36}}{2 \cdot 1} = \frac{2 \pm 6}{2}", font_size=44),
             "Kvadratroten av trettiseks er seks, så x er to pluss minus seks, delt på to."),
            (MathTex(r"x = \frac{2 + 6}{2} = 4", r"\quad \text{eller} \quad", r"x = \frac{2 - 6}{2} = -2",
                     font_size=44),
             "Det gir x lik fire, eller x lik minus to."),
        ]
        rows[0][0][1].set_color(ACCENT)
        stack = VGroup(*(r[0] for r in rows)).arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(UP * 2.6, DOWN, 0)
        stack.set_x(0)
        for eq, speech in rows:
            with self.voiceover(speech):
                self.play(Write(eq), run_time=1.6)

        answer = MathTex(r"(4,\ 0) \quad \text{og} \quad (-2,\ 0)", font_size=56, color=FG).next_to(stack, DOWN, 0.6)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.25, corner_radius=0.08)
        with self.voiceover(
            "Men pass på: oppgaven spør etter punkter, ikke bare x-verdier. Punktene ligger på x-aksen, "
            f"så y er null. {mark('ans')}Svaret er fire, null og minus to, null."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box))
        self.clear()

        axes = Axes(
            x_range=[-4, 6, 1], y_range=[-10, 8, 2], x_length=7, y_length=5,
            axis_config={"color": AXIS, "include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.7)
        graph = axes.plot(lambda x: x**2 - 2 * x - 8, x_range=[-3, 5], color=FG, stroke_width=4)
        dots = VGroup(*(Dot(axes.c2p(x, 0), radius=0.1, color=ACCENT) for x in (-2, 4)))
        factor = MathTex(r"x^2 - 2x - 8 = (x - 4)(x + 2)", font_size=44).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Grafen bekrefter det: den skjærer x-aksen i minus to og fire. "
            f"{mark('factor')}Denne likningen kunne du også faktorisert, som x minus fire ganger x pluss to. "
            "Men a-b-c-formelen virker alltid, også når faktoriseringen ikke går opp."
        ):
            self.play(Create(axes), Create(graph), run_time=2)
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4))
            self.wait_until_bookmark("factor")
            self.play(Write(factor))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = MathTex(ABC, font_size=72).shift(UP * 1.3)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Skriv likningen som ax² + bx + c = 0", font_size=28),
            Text("2. Finn a, b og c med fortegn", font_size=28),
            Text("3. Sett inn, med parentes rundt negative tall", font_size=28),
            Text("4. Del hele telleren på 2a", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: skriv likningen på formen a x i andre pluss b x pluss c er lik null, "
            "finn a, b og c med fortegn, og sett inn i formelen. Husk parentes rundt negative tall, "
            f"og del hele telleren på to a. {mark('more')}Vil du øve mer, finner du oppgaver med hint og "
            "løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
