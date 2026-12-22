"""Diskriminanten · Matematikk 1T · Likninger og ulikheter · Andregradslikninger.

Content: server/knowledge_base/1t/likninger-og-ulikheter/andregradslikninger.md, rule «Diskriminanten»
and the key point «D > 0 gir to løsninger, D = 0 én løsning og D < 0 ingen reelle løsninger».
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 3, Utdanningsdirektoratet, PDF page 13 (bokmål).
The KB cites it as «Andregradsfunksjon med ett nullpunkt» in 1t/funksjoner/andregradsfunksjoner.md.
The solutions are our own. Every number was checked with sympy: for y = x² − 2x + c, D = 4 − 4c,
and c = −3, 0, 1, 2 give D = 16, 4, 0, −4 with roots {−1, 3}, {0, 2}, {1} and none, which equal
1 ± √D/2 (= −b/2a ± √D/2a); x² − 2x − 3: D = (−2)² − 4·1·(−3) = 4 + 12 = 16, x = (2 ± 4)/2 = 3 or −1;
dropping c's sign gives 4 − 12 = −8; x² + kx + 4: D = k² − 16 = 0 gives k = ±4, (x ± 2)² touch at ∓2;
4 − 4c > 0 gives c < 1 (solve_univariate_inequality); exam: f(0) = c = 9, D = b² − 36a = 0, a = 1 gives
b = ±6, x² + 6x + 9 = (x + 3)² with D = 36 − 36 = 0 and root −3; x² − 6x + 9 and 4x² + 12x + 9 = (2x + 3)²
also have D = 0 and f(0) = 9.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/andregradslikninger/diskriminanten.py Diskriminanten
With voice:            uv run manim -ql scenes/1t/andregradslikninger/diskriminanten.py Diskriminanten
Final:                 uv run manim -qh scenes/1t/andregradslikninger/diskriminanten.py Diskriminanten
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

ABC = r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}"
INSIDE = slice(7, 13)  # glyphs of b² − 4ac under the root in MathTex(ABC)[0]
SPLIT = r"x = \frac{-b}{2a} \pm \frac{\sqrt{D}}{2a}"
MID, DIST = slice(2, 7), slice(8, 14)  # the two fractions in MathTex(SPLIT)[0]
TOPIC_URL = "enkellaering.no/pensum/1t/likninger-og-ulikheter/andregradslikninger"
AGENDA = [
    "Hva er diskriminanten?",
    "Et eksempel",
    "Se det på grafen",
    "Finn en ukjent konstant",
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


# --- the parabola family y = x² − 2x + c, whose D is 4 − 4c --------------------------------------


def family_axes(x_length=6.0, y_length=5.2, font_size=24) -> Axes:
    axes = Axes(
        x_range=[-2, 4, 1], y_range=[-5, 5, 1], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "font_size": font_size}, x_axis_config={"include_numbers": True},
    )
    axes.y_axis.add_numbers([-4, -2, 2, 4], font_size=font_size)
    return axes


def family(axes: Axes, c: float) -> Mobject:
    """y = x² − 2x + c, cut where it leaves the top of the axes (y = 5)."""
    half = (6 - c) ** 0.5
    return axes.plot(lambda x: x * x - 2 * x + c, x_range=[1 - half, 1 + half], color=FG, stroke_width=5)


def family_roots(c: float) -> list[float]:
    """1 ± √D/2: the middle −b/2a = 1, and the distance √D/2a on each side."""
    d = 4 - 4 * c
    if d < -1e-9:
        return []
    r = max(d, 0) ** 0.5 / 2
    return [1 - r, 1 + r]


def root_dots(axes: Axes, c: float) -> VGroup:
    return VGroup(*(Dot(axes.c2p(x, 0), radius=0.11, color=ACCENT) for x in family_roots(c)))


def readout(c: float, font_size=44) -> VGroup:
    """«D = 16  to løsninger», from the rounded D so the number and the words always agree."""
    n = round(4 - 4 * c)
    case = "to løsninger" if n > 0 else "én løsning" if n == 0 else "ingen løsning"
    return VGroup(
        MathTex(f"D = {n}", font_size=font_size), Text(case, font_size=round(font_size * 0.7), color=ACCENT)
    ).arrange(RIGHT, buff=0.4)


def mini(lift: float) -> VGroup:
    """A small parabola over a piece of x-axis: lift < 0 crosses it, 0 touches it, > 0 misses it."""
    axis = Line(LEFT * 1.1, RIGHT * 1.1, color=AXIS, stroke_width=3)
    curve = FunctionGraph(lambda t: t * t + lift, x_range=[-1, 1], color=FG, stroke_width=4)
    roots = [] if lift > 0 else sorted({-((-lift) ** 0.5), (-lift) ** 0.5})
    dots = VGroup(*(Dot(RIGHT * r, radius=0.08, color=ACCENT) for r in roots))
    return VGroup(axis, curve, dots).scale(0.75)


class Diskriminanten(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.on_the_graph()
        self.constant()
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

    def live_family(self, axes: Axes, c: ValueTracker) -> tuple[Mobject, Mobject]:
        return always_redraw(lambda: family(axes, c.get_value())), always_redraw(lambda: root_dots(axes, c.get_value()))

    # --- intro: a parabola sliding up through the x-axis, then the agenda --------------------------

    def intro(self):
        axes = family_axes().shift(LEFT * 3.4 + DOWN * 0.2)
        c = ValueTracker(-3)
        graph, dots = self.live_family(axes, c)

        title = fit(Text("Diskriminanten", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Andregradslikninger", font_size=26, color=MUTED)
        formula = MathTex(r"D = b^2 - 4ac", font_size=56)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.8)
        spot = right.get_bottom() + DOWN * 0.9
        live = always_redraw(lambda: readout(c.get_value()).move_to(spot))
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, graph, dots, right, live, brand)

        with self.voiceover(
            f"Har en andregradslikning to løsninger, én eller ingen? {mark('slide')}Se hva som skjer når vi "
            f"flytter parabelen oppover. Nå skjærer den x-aksen to ganger. {mark('touch')}Så berører den x-aksen i "
            f"ett punkt, {mark('miss')}og til slutt treffer den ikke x-aksen i det hele tatt. {mark('d')}Ett tall "
            "forteller deg hvilket tilfelle du har, uten at du løser likningen. Det heter diskriminanten."
        ):
            self.wait_until_bookmark("slide")
            self.play(Indicate(live, color=ACCENT, scale_factor=1.05), run_time=1)
            self.wait_until_bookmark("touch")
            self.play(c.animate.set_value(1), run_time=2.5)
            self.wait_until_bookmark("miss")
            self.play(c.animate.set_value(2), run_time=1.5)
            self.wait_until_bookmark("d")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)
        for m in (graph, dots, live):
            m.clear_updaters()

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        times = VGroup()
        for name, t in zip(names, AGENDA):
            shown = self.chapters.shown(t)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.45), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi {mark('r1')}hva diskriminanten er, {mark('r2')}regner et eksempel, "
            f"{mark('r3')}og ser på grafen hvorfor den virker. {mark('r4')}Så finner vi en ukjent konstant, "
            f"{mark('r5')}tar de vanligste feilene, {mark('r6')}løser en ekte eksamensoppgave {mark('r7')}og "
            "oppsummerer."
        ):
            self.play(
                FadeOut(VGroup(axes, graph, dots, live, brand)),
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
        f = MathTex(ABC, font_size=84).shift(UP * 1.0)
        inside = f[0][INSIDE]
        box = SurroundingRectangle(inside, color=ACCENT, buff=0.1, corner_radius=0.06)
        d = MathTex("D", "=", "b^2 - 4ac", font_size=84).shift(DOWN * 1.9)
        d[0].set_color(ACCENT)
        d_box = SurroundingRectangle(d, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.3)
        name = Text("diskriminanten", font_size=30, color=ACCENT).next_to(d_box, RIGHT, 0.4)
        with self.voiceover(
            f"Se på a-b-c-formelen. {mark('under')}Uttrykket under rottegnet, b i andre minus fire a c, har et "
            f"eget navn: diskriminanten. {mark('d')}Vi kaller den D. Du regner den ut med de samme tallene a, b og "
            "c som i formelen."
        ):
            self.play(Write(f), run_time=2.5)
            self.wait_until_bookmark("under")
            self.play(inside.animate.set_color(ACCENT), Create(box))
            self.wait_until_bookmark("d")
            self.play(FadeIn(d_box), TransformFromCopy(inside, d[2]), FadeIn(d[:2]), run_time=1.5)
            self.play(FadeIn(name, shift=LEFT * 0.2))
        self.clear()

        self.heading(1)
        f2 = MathTex(r"x = \frac{-b \pm \sqrt{D}}{2a}", font_size=64).shift(UP * 1.85)
        f2[0][7].set_color(ACCENT)  # D
        cases = [
            (-0.5, r"D > 0", "to løsninger", "+√D og −√D gir to ulike svar"),
            (0.0, r"D = 0", "én løsning", "+0 og −0 gir samme svar"),
            (0.35, r"D < 0", "ingen løsning", "ingen kvadratrot av et negativt tall"),
        ]
        rows = VGroup()
        for i, (lift, cond, result, why) in enumerate(cases):
            y = 0.25 - 1.45 * i
            icon = mini(lift).move_to([-5.7, y, 0])
            tex = MathTex(cond, font_size=48).move_to([-4.6, y, 0], aligned_edge=LEFT)
            res = Text(result, font_size=32, color=ACCENT).move_to([-2.3, y, 0], aligned_edge=LEFT)
            reason = Text(why, font_size=24, color=MUTED).move_to([0.6, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(icon, tex, res, reason))
        with self.voiceover(
            f"Med D inni står det minus b, pluss minus kvadratroten av D, delt på to a. {mark('pos')}Er D positiv, "
            f"gir pluss og minus kvadratroten av D to ulike svar. Altså to løsninger. {mark('zero')}Er D null, er "
            f"kvadratroten også null, og pluss null og minus null gir samme svar: én løsning. {mark('neg')}Er D "
            "negativ, finnes det ingen kvadratrot, og likningen har ingen løsning."
        ):
            self.play(Write(f2), run_time=1.8)
            for key, row in zip(("pos", "zero", "neg"), rows):
                self.wait_until_bookmark(key)
                self.play(LaggedStart(*(FadeIn(p, shift=RIGHT * 0.2) for p in row), lag_ratio=0.25), run_time=1.4)
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        task = VGroup(
            Text("Hvor mange løsninger har", font_size=32), MathTex(r"x^2 - 2x - 3 = 0\,?", font_size=48),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.25)
        coeffs = MathTex(r"a = 1", r"\qquad b = -2", r"\qquad c = -3", font_size=42, color=ACCENT)
        coeffs.next_to(task, DOWN, 0.45).to_edge(LEFT, buff=0.8)
        with self.voiceover(
            f"Hvor mange løsninger har x i andre minus to x minus tre er lik null? {mark('a')}a er én, "
            f"{mark('b')}b er minus to, {mark('c')}og c er minus tre. Fortegnene hører med."
        ):
            self.play(Write(task))
            for key, part in (("a", coeffs[0]), ("b", coeffs[1]), ("c", coeffs[2])):
                self.wait_until_bookmark(key)
                self.play(FadeIn(part, shift=DOWN * 0.15), run_time=0.5)

        lines = VGroup(
            MathTex(r"D = (-2)^2 - 4 \cdot 1 \cdot (-3)", font_size=44),
            MathTex(r"\phantom{D} = 4 + 12 = 16", font_size=44),
            VGroup(MathTex(r"16 > 0", font_size=44), Text("to løsninger", font_size=30, color=ACCENT)).arrange(
                RIGHT, buff=0.4
            ),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(coeffs, DOWN, 0.5, LEFT)
        lines[1].align_to(lines[0], LEFT)
        with self.voiceover(
            f"{mark('d1')}D blir minus to i andre, minus fire ganger én ganger minus tre. {mark('d2')}Det er fire "
            f"pluss tolv, for minus ganger minus blir pluss. Altså seksten. {mark('pos')}Seksten er større enn "
            "null, så likningen har to løsninger."
        ):
            for key, line in zip(("d1", "d2", "pos"), lines):
                self.wait_until_bookmark(key)
                self.play(Write(line), run_time=1.4)
            self.play(Create(SurroundingRectangle(lines[2], color=ACCENT, buff=0.15, corner_radius=0.06)))

        axes = family_axes(5.4, 4.6, 22).move_to(RIGHT * 3.7 + DOWN * 0.5)
        graph = family(axes, -3)
        dots = root_dots(axes, -3)
        roots = MathTex(r"x = \frac{2 \pm 4}{2} = 3", r"\ \text{ eller }\ ", r"x = -1", font_size=42)
        roots.next_to(lines, DOWN, 0.5, LEFT)
        with self.voiceover(
            f"{mark('graph')}Grafen bekrefter det: den skjærer x-aksen to ganger. {mark('roots')}Vil du ha selve "
            "løsningene, er D allerede regnet ut. Kvadratroten av seksten er fire, så x er to pluss minus fire, "
            "delt på to. Det gir tre eller minus én."
        ):
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(graph), run_time=1.5)
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4))
            self.wait_until_bookmark("roots")
            self.play(Write(roots), run_time=2)
        self.clear()

    # --- 3 · se det på grafen ------------------------------------------------------------------

    def on_the_graph(self):
        self.section(3)
        axes = family_axes().shift(LEFT * 3.4 + DOWN * 0.4)
        c = ValueTracker(-3)
        graph, dots = self.live_family(axes, c)
        mid_line = DashedLine(axes.c2p(1, -5), axes.c2p(1, 5), color=AXIS, dash_length=0.12)

        def spread():
            xs = family_roots(c.get_value())
            if not xs or xs[1] - xs[0] < 1e-3:
                return VGroup()
            return VGroup(*(Line(axes.c2p(1, 0), axes.c2p(x, 0), color=ACCENT, stroke_width=9) for x in xs))

        arms = always_redraw(spread)

        label = MathTex(r"y = x^2 - 2x + c", font_size=40)
        split = MathTex(SPLIT, font_size=60)
        mid_note = Text("midten", font_size=24, color=MUTED).next_to(split[0][MID], DOWN, 0.25)
        dist_note = Text("avstand fra midten", font_size=24, color=ACCENT).next_to(split[0][DIST], DOWN, 0.25, LEFT)
        here = MathTex(r"x = 1 \pm \frac{\sqrt{D}}{2}", font_size=52)
        right = VGroup(label, VGroup(split, mid_note, dist_note), here).arrange(DOWN, buff=0.55)
        right.move_to(RIGHT * 3.7 + UP * 0.75)
        mid_note.next_to(split[0][MID], DOWN, 0.25)
        dist_note.next_to(split[0][DIST], DOWN, 0.25, LEFT)
        spot = right.get_bottom() + DOWN * 0.8
        live = always_redraw(lambda: readout(c.get_value()).move_to(spot))

        with self.voiceover(
            "Nå til grafen. Her er y lik x i andre minus to x pluss c, med c lik minus tre. Det er eksemplet "
            f"vårt. {mark('split')}Del brøken i a-b-c-formelen i to. {mark('mid')}Den første delen, minus b delt "
            f"på to a, er midten av parabelen. {mark('dist')}Den andre, kvadratroten av D delt på to a, er hvor "
            "langt løsningene ligger fra midten, én til hver side."
        ):
            first = family(axes, -3)
            self.play(Create(axes), FadeIn(label), run_time=1.2)
            self.play(Create(first), run_time=1)
            self.remove(first)
            self.add(graph)  # the same curve, now following c
            self.wait_until_bookmark("split")
            self.play(Write(split), run_time=2)
            self.wait_until_bookmark("mid")
            self.play(split[0][MID].animate.set_color(MUTED), FadeIn(mid_note), Create(mid_line))
            self.wait_until_bookmark("dist")
            self.play(split[0][DIST].animate.set_color(ACCENT), FadeIn(dist_note))
            first_dots = root_dots(axes, -3)
            self.play(Create(arms), LaggedStart(*(GrowFromCenter(d) for d in first_dots), lag_ratio=0.4))
            self.remove(*first_dots)  # LaggedStart added the dots one by one, not their group
            self.add(dots)

        with self.voiceover(
            f"{mark('here')}Her er midten x lik én, og avstanden er kvadratroten av D delt på to. {mark('d')}D er "
            "seksten, så avstanden er fire delt på to, altså to. Løsningene ligger i minus én og tre."
        ):
            self.wait_until_bookmark("here")
            self.play(Write(here))
            self.wait_until_bookmark("d")
            self.play(FadeIn(live, shift=UP * 0.15))

        with self.voiceover(
            f"{mark('up')}Flytter vi parabelen oppover, blir D mindre, og løsningene glir mot midten. "
            f"{mark('zero')}Når D er null, er avstanden null. De to løsningene smelter sammen til én, i "
            f"bunnpunktet, og parabelen bare berører x-aksen. {mark('neg')}Enda høyere blir D negativ. Da finnes "
            "ingen kvadratrot, og parabelen treffer ikke x-aksen."
        ):
            self.wait_until_bookmark("up")
            self.play(c.animate.set_value(0), run_time=2.5)
            self.wait_until_bookmark("zero")
            self.play(c.animate.set_value(1), run_time=2)
            self.wait_until_bookmark("neg")
            self.play(c.animate.set_value(2), run_time=2)

        with self.voiceover(
            f"Fortegnet til D forteller altså hvor mange ganger parabelen treffer x-aksen. {mark('back')}Flytter "
            "du den ned igjen, kommer løsningene tilbake."
        ):
            self.wait_until_bookmark("back")
            self.play(c.animate.set_value(-3), run_time=3)
        for m in (graph, dots, arms, live):
            m.clear_updaters()
        self.clear()

    # --- 4 · finn en ukjent konstant -------------------------------------------------------------

    def constant(self):
        self.section(4)
        task = fit(VGroup(
            Text("For hvilke verdier av k har", font_size=32), MathTex(r"x^2 + kx + 4 = 0", font_size=46),
            Text("nøyaktig én løsning?", font_size=32),
        ).arrange(RIGHT, buff=0.25), 12.6).to_edge(UP, buff=1.25)
        steps = VGroup(
            VGroup(Text("Én løsning", font_size=30), MathTex(r"\Rightarrow\; D = 0", font_size=44)).arrange(
                RIGHT, buff=0.25
            ),
            MathTex(r"D = k^2 - 4 \cdot 1 \cdot 4 = k^2 - 16", font_size=44),
            MathTex(r"k^2 - 16 = 0 \;\Leftrightarrow\; k^2 = 16", font_size=44),
            MathTex(r"k = 4", r"\ \text{ eller }\ ", r"k = -4", font_size=48),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(task, DOWN, 0.6).to_edge(LEFT, buff=0.8)
        answer_box = SurroundingRectangle(steps[3], color=ACCENT, buff=0.2, corner_radius=0.08)

        axes = Axes(
            x_range=[-5, 5, 1], y_range=[-1, 6, 1], x_length=5.4, y_length=3.8,
            axis_config={"color": AXIS, "font_size": 22},
        ).move_to(RIGHT * 3.75 + DOWN * 1.0)
        axes.x_axis.add_numbers([-4, -2, 2, 4], font_size=22)
        axes.y_axis.add_numbers([2, 4], font_size=22)
        reach = 5.5**0.5  # where (x ± 2)² reaches the top of the axes, y = 5.5
        left = axes.plot(lambda x: (x + 2) ** 2, x_range=[-2 - reach, -2 + reach], color=FG, stroke_width=4)
        rght = axes.plot(lambda x: (x - 2) ** 2, x_range=[2 - reach, 2 + reach], color=ACCENT, stroke_width=4)
        touch = VGroup(*(Dot(axes.c2p(x, 0), radius=0.1, color=ACCENT) for x in (-2, 2)))
        names = VGroup(
            MathTex(r"k = 4", font_size=34).next_to(axes.c2p(-4.3, 5.5), UP, 0.1),
            MathTex(r"k = -4", font_size=34, color=ACCENT).next_to(axes.c2p(4.3, 5.5), UP, 0.1),
        )

        with self.voiceover(
            f"D hjelper også når likningen har en ukjent konstant. {mark('task')}For hvilke verdier av k har x i "
            f"andre pluss k x pluss fire er lik null nøyaktig én løsning? {mark('d0')}Én løsning betyr at D er "
            f"null. {mark('d')}Her er b lik k og c lik fire, så D blir k i andre minus seksten."
        ):
            self.wait_until_bookmark("task")
            self.play(Write(task), run_time=2)
            self.wait_until_bookmark("d0")
            self.play(FadeIn(steps[0], shift=RIGHT * 0.2))
            self.wait_until_bookmark("d")
            self.play(Write(steps[1]), run_time=1.6)

        with self.voiceover(
            f"{mark('eq')}k i andre minus seksten er null når k i andre er seksten. {mark('k')}Altså er k lik fire "
            f"eller minus fire. {mark('graph')}Med k lik fire får du x pluss to i andre, som berører x-aksen i "
            f"minus to. {mark('neg')}Med minus fire får du x minus to i andre, som berører i to."
        ):
            self.wait_until_bookmark("eq")
            self.play(Write(steps[2]), run_time=1.6)
            self.wait_until_bookmark("k")
            self.play(Write(steps[3]), Create(answer_box))
            self.wait_until_bookmark("graph")
            self.play(Create(axes), run_time=1)
            self.play(Create(left), FadeIn(names[0]), GrowFromCenter(touch[0]), run_time=1.2)
            self.wait_until_bookmark("neg")
            self.play(Create(rght), FadeIn(names[1]), GrowFromCenter(touch[1]), run_time=1.2)
        self.clear()

        self.heading(4)
        task2 = VGroup(
            Text("For hvilke c har", font_size=32), MathTex(r"x^2 - 2x + c = 0", font_size=46),
            Text("to løsninger?", font_size=32),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.25)
        ineq = VGroup(
            VGroup(Text("To løsninger", font_size=30), MathTex(r"\Rightarrow\; D > 0", font_size=44)).arrange(
                RIGHT, buff=0.25
            ),
            MathTex(r"D = (-2)^2 - 4 \cdot 1 \cdot c = 4 - 4c", font_size=44),
            MathTex(r"4 - 4c > 0 \;\Leftrightarrow\; 4 > 4c", font_size=44),
            MathTex(r"c < 1", font_size=52),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(task2, DOWN, 0.6).to_edge(LEFT, buff=0.8)
        c_box = SurroundingRectangle(ineq[3], color=ACCENT, buff=0.2, corner_radius=0.08)
        axes2 = family_axes(5.0, 4.3, 22).move_to(RIGHT * 3.9 + DOWN * 0.9)
        c = ValueTracker(1)
        graph, dots = self.live_family(axes2, c)
        c_label = always_redraw(
            lambda: MathTex(f"c = {round(c.get_value())}", font_size=36).next_to(axes2, UP, 0.1)
        )
        with self.voiceover(
            f"Spør oppgaven etter to løsninger, krever du at D er større enn null. {mark('task')}Ta parabelen fra "
            f"i stad: x i andre minus to x pluss c. {mark('d')}Her er D fire minus fire c. {mark('ineq')}Fire "
            f"minus fire c større enn null gir fire større enn fire c, {mark('c')}altså c mindre enn én."
        ):
            self.wait_until_bookmark("task")
            self.play(Write(task2), run_time=1.6)
            self.play(FadeIn(ineq[0], shift=RIGHT * 0.2))
            self.wait_until_bookmark("d")
            self.play(Write(ineq[1]), run_time=1.6)
            self.wait_until_bookmark("ineq")
            self.play(Write(ineq[2]), run_time=1.4)
            self.wait_until_bookmark("c")
            self.play(Write(ineq[3]), Create(c_box))

        with self.voiceover(
            f"{mark('graph')}Det stemmer med grafen: ved c lik én berører parabelen x-aksen, {mark('down')}og for "
            "alle c under én skjærer den to ganger."
        ):
            self.wait_until_bookmark("graph")
            self.play(Create(axes2), FadeIn(c_label), run_time=1)
            first, first_dots = family(axes2, 1), root_dots(axes2, 1)
            self.play(Create(first), GrowFromCenter(first_dots), run_time=1)
            self.remove(first, first_dots)
            self.add(graph, dots)
            self.wait_until_bookmark("down")
            self.play(c.animate.set_value(-3), run_time=2.5)
        for m in (graph, dots, c_label):
            m.clear_updaters()
        self.clear()

    # --- 5 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(5)
        eq = VGroup(MathTex(r"x^2 - 2x - 3 = 0", font_size=48), MathTex(r"c = -3", font_size=44, color=ACCENT))
        eq.arrange(RIGHT, buff=0.9).to_edge(UP, buff=1.3)
        wrong = VGroup(
            MathTex(r"D = (-2)^2 - 4 \cdot 1 \cdot 3 = 4 - 12 = -8", font_size=46, color=RED),
            Text("ingen løsning?", font_size=30, color=RED),
        ).arrange(RIGHT, buff=0.4)
        right = VGroup(
            MathTex(r"D = (-2)^2 - 4 \cdot 1 \cdot (-3) = 4 + 12 = 16", font_size=46, color=GREEN),
            Text("to løsninger", font_size=30, color=GREEN),
        ).arrange(RIGHT, buff=0.4)
        tip = Text("Parentes rundt negative tall: minus ganger minus blir pluss", font_size=28, color=MUTED)
        VGroup(wrong, right, tip).arrange(DOWN, buff=0.9).next_to(eq, DOWN, 0.9)
        for row in (wrong, right, tip):
            fit(row, config.frame_width - 1.2)
        with self.voiceover(
            f"Den vanligste feilen er å miste fortegnet til c. {mark('wrong')}Glemmer du minustegnet i minus tre, "
            "får du fire minus tolv, altså minus åtte, og tror at likningen ikke har noen løsning. Men grafen "
            f"skjærte jo x-aksen to ganger. {mark('right')}Riktig er minus fire ganger én ganger minus tre, som er "
            f"pluss tolv, og D er seksten. {mark('tip')}Sett parentes rundt negative tall."
        ):
            self.play(FadeIn(eq))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.8)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.8)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(5)
        wrong2 = MathTex(r"k^2 = 16 \;\Rightarrow\; k = 4", font_size=54, color=RED)
        right2 = MathTex(r"k^2 = 16 \;\Rightarrow\; k = 4", r"\ \text{ eller }\ ", r"k = -4", font_size=54, color=GREEN)
        check = MathTex(r"k = -4:\quad D = (-4)^2 - 16 = 16 - 16 = 0", font_size=44, color=MUTED)
        VGroup(wrong2, right2, check).arrange(DOWN, buff=0.9).shift(DOWN * 0.1)
        with self.voiceover(
            f"Den andre feilen: {mark('wrong')}fra k i andre lik seksten skriver mange bare k lik fire. "
            f"{mark('right')}Men minus fire i andre er også seksten, så k kan være fire eller minus fire. "
            f"{mark('check')}Sjekk: med k lik minus fire blir D seksten minus seksten, altså null."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=1.8)
        self.clear()

    # --- 6 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(6)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 1 · Oppgave 3", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            MarkupText("En andregradsfunksjon <i>f</i> har ett nullpunkt. Grafen til <i>f</i> skjærer <i>y</i>-aksen",
                       font_size=30),
            MarkupText("i punktet (0, 9).", font_size=30),
            MarkupText("Bestem et mulig funksjonsuttrykk <i>f</i>(<i>x</i>) for andregradsfunksjonen.", font_size=30),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        task[2].shift(DOWN * 0.3)
        fit(task, config.frame_width - 2.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            f"Nå en ekte eksamensoppgave, fra 1T våren 2025. {mark('task')}En andregradsfunksjon f har ett "
            "nullpunkt. Grafen til f skjærer y-aksen i punktet null, ni. Bestem et mulig funksjonsuttrykk f av x "
            "for andregradsfunksjonen. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=3)
        self.wait(1)
        self.clear()

        self.heading(6)
        rows = VGroup(
            MathTex(r"f(x) = ax^2 + bx + c", font_size=44),
            VGroup(MathTex(r"f(0) = c = 9", font_size=44), Text("grafen går gjennom (0, 9)", font_size=26,
                                                                  color=MUTED)).arrange(RIGHT, buff=0.5),
            VGroup(Text("Ett nullpunkt", font_size=30),
                   MathTex(r"\Rightarrow\; D = 0:\quad b^2 - 4 \cdot a \cdot 9 = 0", font_size=44)).arrange(
                RIGHT, buff=0.25
            ),
            MathTex(r"b^2 = 36a", font_size=44),
            VGroup(Text("Vi velger", font_size=30), MathTex(r"a = 1:\quad b^2 = 36,\ \ b = 6", font_size=44)).arrange(
                RIGHT, buff=0.25
            ),
            MathTex(r"f(x) = x^2 + 6x + 9", font_size=52),
        ).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        rows.next_to(UP * 2.7, DOWN, 0).set_x(0)
        answer_box = SurroundingRectangle(rows[5], color=ACCENT, buff=0.2, corner_radius=0.08)
        with self.voiceover(
            f"Vi skriver f av x som a x i andre pluss b x pluss c. {mark('c')}Grafen skjærer y-aksen der x er "
            "null, og f av null er c. Så c er ni."
        ):
            self.play(Write(rows[0]), run_time=1.4)
            self.wait_until_bookmark("c")
            self.play(Write(rows[1]), run_time=1.4)
        with self.voiceover(
            f"{mark('d')}Ett nullpunkt betyr at f av x lik null har nøyaktig én løsning, altså er D null: b i "
            f"andre minus fire ganger a ganger ni er null. {mark('b2')}Det gir b i andre er lik trettiseks a."
        ):
            self.wait_until_bookmark("d")
            self.play(Write(rows[2]), run_time=1.8)
            self.wait_until_bookmark("b2")
            self.play(Write(rows[3]))
        with self.voiceover(
            f"{mark('a')}Vi skal bare finne ett mulig uttrykk, så vi velger a lik én. Da er b i andre trettiseks, "
            f"og b kan være seks. {mark('f')}Svaret blir f av x er lik x i andre pluss seks x pluss ni."
        ):
            self.wait_until_bookmark("a")
            self.play(Write(rows[4]), run_time=1.6)
            self.wait_until_bookmark("f")
            self.play(Write(rows[5]), Create(answer_box))
        self.clear()

        self.heading(6)
        checks = VGroup(
            Text("Kontroll", font_size=30, color=MUTED),
            MathTex(r"D = 6^2 - 4 \cdot 1 \cdot 9 = 36 - 36 = 0", font_size=40),
            MathTex(r"x^2 + 6x + 9 = (x + 3)^2", font_size=40),
            Text("Andre riktige svar:", font_size=26, color=MUTED),
            MathTex(r"x^2 - 6x + 9 \qquad 4x^2 + 12x + 9", font_size=40),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(LEFT * 3.4 + DOWN * 0.1)
        checks[3].shift(DOWN * 0.3)
        checks[4].shift(DOWN * 0.3)
        axes = Axes(
            x_range=[-7, 1, 1], y_range=[0, 10, 3], x_length=5.2, y_length=4.8,
            axis_config={"color": AXIS, "font_size": 22},
        ).move_to(RIGHT * 3.7 + DOWN * 0.3)
        axes.x_axis.add_numbers([-6, -5, -4, -2, -1], font_size=22)  # −3 is labelled by the point
        axes.y_axis.add_numbers([3, 6, 9], font_size=22)
        graph = axes.plot(lambda x: (x + 3) ** 2, x_range=[-6.1, 0.1], color=FG, stroke_width=4)
        bottom = Dot(axes.c2p(-3, 0), radius=0.11, color=ACCENT)
        y_hit = Dot(axes.c2p(0, 9), radius=0.11, color=ACCENT)
        y_label = MathTex(r"(0,\ 9)", font_size=34).next_to(y_hit, RIGHT, 0.15)
        x_label = MathTex(r"(-3,\ 0)", font_size=34).next_to(bottom, DOWN, 0.55)  # below the axis numbers
        with self.voiceover(
            f"{mark('check')}Kontroll: D er seks i andre minus fire ganger én ganger ni, altså trettiseks minus "
            f"trettiseks, som er null. {mark('sq')}Uttrykket er x pluss tre i andre, {mark('graph')}så grafen "
            f"berører x-aksen bare i minus tre, og den går gjennom null, ni. {mark('other')}Andre svar er også "
            "riktige, som x i andre minus seks x pluss ni, eller fire x i andre pluss tolv x pluss ni. Begge har "
            "D lik null og c lik ni."
        ):
            self.play(FadeIn(checks[0]))
            self.wait_until_bookmark("check")
            self.play(Write(checks[1]), run_time=1.6)
            self.wait_until_bookmark("sq")
            self.play(Write(checks[2]), run_time=1.4)
            self.wait_until_bookmark("graph")
            self.play(Create(axes), Create(graph), run_time=1.6)
            self.play(GrowFromCenter(bottom), FadeIn(x_label), GrowFromCenter(y_hit), FadeIn(y_label))
            self.wait_until_bookmark("other")
            self.play(FadeIn(checks[3]), Write(checks[4]), run_time=1.6)
        self.clear()

    # --- 7 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(7)
        d = MathTex(r"D = b^2 - 4ac", font_size=68).shift(UP * 1.9)
        box = SurroundingRectangle(d, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        cols = VGroup(
            *(
                VGroup(mini(lift), MathTex(cond, font_size=44), Text(result, font_size=28, color=ACCENT)).arrange(
                    DOWN, buff=0.25
                )
                for lift, cond, result in (
                    (-0.5, r"D > 0", "to løsninger"),
                    (0.0, r"D = 0", "én løsning"),
                    (0.35, r"D < 0", "ingen løsning"),
                )
            )
        )
        for col, x in zip(cols, (-4.2, 0, 4.2)):
            col.move_to([x, -0.3, 0])
        tip = Text("Ukjent konstant: sett D = 0, D > 0 eller D < 0", font_size=26, color=MUTED).move_to(DOWN * 2.35)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            f"Kort oppsummert: diskriminanten er D lik b i andre minus fire a c. {mark('c1')}Er D positiv, har "
            f"likningen to løsninger. {mark('c2')}Er D null, har den én. {mark('c3')}Er D negativ, har den ingen. "
            f"{mark('tip')}Skal du finne en ukjent konstant, setter du D lik null, større enn null eller mindre "
            f"enn null, alt etter hva oppgaven spør om. {mark('more')}Vil du øve mer, finner du oppgaver med hint "
            "og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(d))
            for key, col in zip(("c1", "c2", "c3"), cols):
                self.wait_until_bookmark(key)
                self.play(FadeIn(col, shift=UP * 0.2), run_time=0.6)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
