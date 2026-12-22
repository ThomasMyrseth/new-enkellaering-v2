"""Den deriverte til den omvendte funksjonen · Matematikk R1 · Omvendte funksjoner · Derivasjon av omvendt funksjon.

Content: server/knowledge_base/r1/omvendte-funksjoner/derivasjon-av-omvendt-funksjon.md, rule «Den deriverte til
den omvendte funksjonen».
Exam task: Eksamen R1 vår 2026 (REA3056, LK20), del 1, oppgave 6, Utdanningsdirektoratet, PDF page 14
(bokmål). The task text is copied word for word.
The solutions are our own. Every number on screen was checked with sympy:
f(x) = x³ + x has f'(x) = 3x² + 1 ≥ 1 > 0, f(1) = 2, a³ + a = 2 has the one real root a = 1, f'(1) = 4,
g'(2) = 1/4 (also by implicit differentiation of g³ + g = x), f'(2) = 13; the tangents y = 4x − 2 at (1, 2) and
y = x/4 + 1/2 at (2, 1) are mirror images (x = 4y − 2 solved for y); the slope triangles: the tangent of f
reaches y = 4 at x = 3/2 (2 ÷ 1/2 = 4) and the tangent of g reaches y = 3/2 at x = 4 (1/2 ÷ 2 = 1/4);
d/dx f(g(x)) = f'(g(x))·g'(x); f(x) = (x − 1)³ + 2 has f(1) = 2, f'(x) = 3(x − 1)², f'(1) = 0 and inverse
∛(x − 2) + 1. The exam's f(x) = ln(x + 2): ln(a + 2) = 1 gives a = e − 2, f'(x) = 1/(x + 2),
f'(e − 2) = 1/e, g'(1) = 1/(1/e) = e; check: y = ln(x + 2) gives x = eʸ − 2, g(x) = eˣ − 2 is the inverse
(both compositions give x), g'(x) = eˣ and g'(1) = e.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/r1/derivasjon-av-omvendt-funksjon/den_deriverte_til_den_omvendte_funksjonen.py DenDeriverteTilDenOmvendte preview
With voice:            ./render.sh scenes/r1/derivasjon-av-omvendt-funksjon/den_deriverte_til_den_omvendte_funksjonen.py DenDeriverteTilDenOmvendte
Final:                 ./render.sh scenes/r1/derivasjon-av-omvendt-funksjon/den_deriverte_til_den_omvendte_funksjonen.py DenDeriverteTilDenOmvendte final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hvordan deriverer du en omvendt funksjon? | R1 matematikk"
# The rule as the KB writes it.
RULE = r"g'(x) = \frac{1}{f'\big(g(x)\big)}"
TOPIC_URL = "enkellaering.no/pensum/r1/omvendte-funksjoner/derivasjon-av-omvendt-funksjon"
AGENDA = [
    "Hva sier regelen?",
    "Et eksempel",
    "Hvorfor stemmer den?",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# x³ + x stays inside −1 ≤ y ≤ 4,5 for −0,682 ≤ x ≤ 1,450.
F_LO, F_HI = -0.682, 1.450


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def f(x: float) -> float:
    return x**3 + x


def tangent(axes: Axes, x0: float, y0: float, slope: float, half: float = 1.6, color=ACCENT) -> Line:
    """The tangent through (x0, y0), drawn with the same length on screen however steep it is."""
    p = axes.c2p(x0, y0)
    d = axes.c2p(x0 + 1, y0 + slope) - p
    d = d / np.linalg.norm(d) * half
    return Line(p - d, p + d, color=color, stroke_width=5)


def mirror_axes(lo: float, hi: float, length: float, numbers: list[int]) -> Axes:
    """Equal scales on both axes, so y = x is at 45° and turning the picture over it is a true reflection."""
    axes = Axes(x_range=[lo, hi, 1], y_range=[lo, hi, 1], x_length=length, y_length=length,
                axis_config={"color": AXIS})
    axes.x_axis.add_numbers(numbers, font_size=22)
    axes.y_axis.add_numbers(numbers, font_size=22)
    return axes


def mirror_line(axes: Axes, lo: float, hi: float) -> DashedLine:
    return DashedLine(axes.c2p(lo, lo), axes.c2p(hi, hi), color=MUTED, stroke_width=3, dash_length=0.12)


def flip(mob: Mobject, axes: Axes, **kwargs) -> Animation:
    """Reflect in y = x by turning the picture over around that line."""
    return Rotate(mob, PI, axis=np.array([1.0, 1.0, 0.0]) / np.sqrt(2), about_point=axes.c2p(0, 0), **kwargs)


def example_graphs(axes: Axes) -> tuple[Mobject, Mobject, VGroup]:
    """f(x) = x³ + x, its inverse g as the mirrored curve (x, y) = (f(t), t), and the labels f, g and y = x."""
    fg = axes.plot(f, x_range=[F_LO, F_HI], color=FG, stroke_width=5)
    gg = axes.plot_parametric_curve(lambda t: np.array([f(t), t]), t_range=[F_LO, F_HI], color=FG, stroke_width=5)
    labels = VGroup(
        MathTex("f", font_size=40).next_to(axes.c2p(F_HI, 4.5), RIGHT, 0.15),
        MathTex("g", font_size=40).next_to(axes.c2p(4.5, F_HI), UP, 0.15),
        MathTex("y = x", font_size=32, color=MUTED).move_to(axes.c2p(3.1, 4.0)),
    )
    return fg, gg, labels


class DenDeriverteTilDenOmvendte(VoiceoverScene):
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
        rule = MathTex(RULE, font_size=font_size)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
        return VGroup(card, rule)

    # --- intro: f and g mirrored, slopes 4 and 1/4; then the agenda ----------------------------

    def intro(self):
        axes = mirror_axes(-1, 4.5, 5.6, [1, 2, 3, 4]).move_to(LEFT * 3.6 + DOWN * 0.35)
        fg, _, labels = example_graphs(axes)
        line = mirror_line(axes, -1, 4.5)
        f_tan = VGroup(tangent(axes, 1, 2, 4, 2.4), Dot(axes.c2p(1, 2), radius=0.09, color=ACCENT))
        f_m = MathTex("m = 4", font_size=34, color=ACCENT).move_to(axes.c2p(0.64, 3.55))  # between the y-axis and f
        g_m = MathTex(r"m = \tfrac{1}{4}", font_size=34, color=ACCENT).next_to(axes.c2p(3.4, 1.1), DOWN, 0.15)

        title = fit(Text("Den deriverte til\nden omvendte funksjonen", font_size=52, weight=BOLD, line_spacing=0.9), 6.3)
        sub = Text("Matematikk R1 · Omvendte funksjoner", font_size=26, color=MUTED)
        card = self.rule_card(46)
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(axes, fg, labels[0], right, brand)

        g_copy, tan_copy = fg.copy(), f_tan.copy()
        with self.voiceover(
            "Funksjonen f av x lik x i tredje pluss x har en omvendt funksjon, g. "
            f"{mark('mirror')}Grafen til g er grafen til f speilet om linja y lik x. "
            f"{mark('hard')}Men prøver du å finne et uttrykk for g, står du fast. Likevel kan du regne ut hvor bratt "
            f"g er. {mark('tan')}Har tangenten til f stigningstall fire i ett punkt, {mark('tan2')}har tangenten "
            f"til g stigningstall én fjerdedel i det speilede punktet. {mark('rule')}Det er regelen for den "
            "deriverte til den omvendte funksjonen."
        ):
            self.play(Indicate(fg, color=ACCENT, scale_factor=1.03), run_time=1.2)
            self.wait_until_bookmark("mirror")
            self.play(Create(line), FadeIn(labels[2]))
            self.play(flip(g_copy, axes), run_time=1.8)
            self.play(FadeIn(labels[1]))
            self.wait_until_bookmark("tan")
            self.play(Create(f_tan), FadeIn(f_m))
            self.wait_until_bookmark("tan2")
            self.play(flip(tan_copy, axes), run_time=1.5)
            self.play(FadeIn(g_m))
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
            f"I denne videoen ser vi først {mark('r1')}hva regelen sier. {mark('r2')}Så regner vi ut stigningstallet "
            f"du så nå, {mark('r3')}og ser hvorfor regelen stemmer. {mark('r4')}Vi går gjennom feilene som koster "
            f"flest poeng, {mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(axes, fg, labels, line, f_tan, f_m, g_m, g_copy, tan_copy, brand)),
                right.animate.move_to(LEFT * 3.5),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier regelen -------------------------------------------------------------------

    def the_rule(self):
        self.section(1)
        rule = MathTex(RULE, font_size=72).move_to(UP * 1.35)
        inner = rule[0][-5:-1]  # g(x) inside f'( ), the last glyphs of the denominator
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1)
        note = MathTex(r"f' \text{ regnes ut i } g(x)\text{, ikke i } x", font_size=36, color=ACCENT)
        note.next_to(box, DOWN, 0.3)
        cond = MathTex(r"f'\big(g(x)\big) \neq 0", font_size=36, color=MUTED).next_to(box, RIGHT, 0.5)
        pt_head = Text("I et punkt:", font_size=28, color=MUTED)
        pt_swap = MathTex(r"f(a) = b \;\Rightarrow\; g(b) = a", font_size=46)
        pt_rule = MathTex(r"g'(b) = \frac{1}{f'(a)}", font_size=56)
        pt_box = SurroundingRectangle(pt_rule, color=ACCENT, buff=0.2, corner_radius=0.08)
        VGroup(pt_head, pt_swap, VGroup(pt_box, pt_rule)).arrange(RIGHT, buff=0.6).move_to(DOWN * 2.1)
        with self.voiceover(
            "Er g den omvendte funksjonen til f, er g derivert av x lik én delt på f derivert av g av x. "
            f"{mark('den')}Legg merke til nevneren. f derivert skal regnes ut i g av x, ikke i x. "
            f"{mark('zero')}Og nevneren kan ikke være null."
        ):
            self.play(Write(rule), run_time=2)
            self.play(Create(box))
            self.wait_until_bookmark("den")
            self.play(inner.animate.set_color(ACCENT), FadeIn(note, shift=UP * 0.1))
            self.wait_until_bookmark("zero")
            self.play(FadeIn(cond, shift=LEFT * 0.2))
        with self.voiceover(
            f"{mark('pt')}På eksamen spør de nesten alltid etter g derivert i ett bestemt tall, b. Da finner du først "
            f"tallet a der f av a er b. {mark('swap')}Den omvendte funksjonen bytter om x og y, så da er g av b lik a. "
            f"{mark('pt2')}Setter du det inn i regelen, blir g derivert av b lik én delt på f derivert av a. "
            "Du trenger altså ikke noe uttrykk for g."
        ):
            self.wait_until_bookmark("pt")
            self.play(FadeIn(pt_head), Write(pt_swap[0][:6]))
            self.wait_until_bookmark("swap")
            self.play(Write(pt_swap[0][6:]))
            self.wait_until_bookmark("pt2")
            self.play(Write(pt_rule), Create(pt_box))
        self.wait(0.5)
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        lines = VGroup(
            MathTex(r"f(x) = x^3 + x \qquad \text{Finn } g'(2)", font_size=48),
            MathTex(r"f'(x) = 3x^2 + 1 > 0", font_size=48),
            MathTex(r"f(a) = 2\colon\quad a^3 + a = 2 \;\Rightarrow\; a = 1", font_size=48),
            MathTex(r"f'(1) = 3 \cdot 1^2 + 1 = 4", font_size=48),
            MathTex(r"g'(2) = \frac{1}{f'(1)} = \frac{1}{4}", font_size=56),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to(LEFT * 1.6 + DOWN * 0.35)
        notes = VGroup(
            MathTex(r"\text{strengt voksende, så } g \text{ finnes}", font_size=32, color=MUTED),
            MathTex(r"\text{prøv } a = 1\text{: } 1^3 + 1 = 2", font_size=32, color=MUTED),
        )
        notes[0].next_to(lines[1], RIGHT, 0.6)
        notes[1].next_to(lines[2], RIGHT, 0.6)
        swap = MathTex(r"g(2) = 1", font_size=40, color=ACCENT).next_to(notes[1], DOWN, 0.2, aligned_edge=LEFT)
        answer_box = SurroundingRectangle(lines[4], color=ACCENT, buff=0.22, corner_radius=0.08)
        with self.voiceover(
            "La oss finne g derivert av to når f av x er x i tredje pluss x. "
            f"{mark('d1')}Først deriverer vi f: tre x i andre pluss én. Den er alltid positiv, så f er strengt "
            f"voksende, og derfor har f en omvendt funksjon. {mark('a')}Så trenger vi a der f av a er to. Likningen "
            f"a i tredje pluss a lik to løser du ved å prøve enkle tall. {mark('try')}Prøv én: én pluss én er to. "
            f"{mark('swap')}Altså er a lik én, og g av to er én."
        ):
            self.play(Write(lines[0]))
            self.wait_until_bookmark("d1")
            self.play(Write(lines[1]))
            self.play(FadeIn(notes[0], shift=LEFT * 0.2))
            self.wait_until_bookmark("a")
            self.play(Write(lines[2][0][:13]), run_time=1.2)
            self.wait_until_bookmark("try")
            self.play(FadeIn(notes[1], shift=LEFT * 0.2))
            self.wait_until_bookmark("swap")
            self.play(Write(lines[2][0][13:]), FadeIn(swap, shift=UP * 0.1))
        with self.voiceover(
            f"{mark('fa')}Nå regner vi ut f derivert av én: tre ganger én pluss én, altså fire. "
            f"{mark('ans')}Da er g derivert av to lik én delt på fire, altså én fjerdedel. Det er stigningstallet "
            "du så i starten, og du fant det uten noe uttrykk for g."
        ):
            self.wait_until_bookmark("fa")
            self.play(Write(lines[3]))
            self.wait_until_bookmark("ans")
            self.play(Write(lines[4]), Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 3 · hvorfor stemmer den ----------------------------------------------------------------

    def why(self):
        self.section(3)
        axes = mirror_axes(-1, 4.5, 5.6, [1, 2, 3, 4]).move_to(LEFT * 3.6 + DOWN * 0.45)
        fg, gg, labels = example_graphs(axes)
        line = mirror_line(axes, -1, 4.5)
        f_tan = tangent(axes, 1, 2, 4, 2.4)
        f_dot = Dot(axes.c2p(1, 2), radius=0.09, color=ACCENT)
        run = Line(axes.c2p(1, 2), axes.c2p(1.5, 2), color=MUTED, stroke_width=4)
        rise = Line(axes.c2p(1.5, 2), axes.c2p(1.5, 4), color=MUTED, stroke_width=4)
        f_half = MathTex(r"\tfrac{1}{2}", font_size=30, color=MUTED).next_to(run, DOWN, 0.1)
        f_two = MathTex("2", font_size=30, color=MUTED).next_to(rise, RIGHT, 0.1)
        g_half = f_half.copy().next_to(Line(axes.c2p(2, 1), axes.c2p(2, 1.5)), LEFT, 0.1).shift(UP * 0.12)
        g_two = f_two.copy().next_to(Line(axes.c2p(2, 1.5), axes.c2p(4, 1.5)), UP, 0.1)
        f_pt = MathTex(r"(1,\ 2)", font_size=28, color=ACCENT).next_to(f_dot, LEFT, 0.1).shift(UP * 0.22)  # above the tick
        g_pt = MathTex(r"(2,\ 1)", font_size=30, color=ACCENT).next_to(axes.c2p(2, 1), DOWN, 0.3)

        rows = VGroup(
            MathTex(r"f:\quad \frac{\Delta y}{\Delta x} = \frac{2}{1/2} = 4", font_size=44),
            MathTex(r"g:\quad \frac{\Delta y}{\Delta x} = \frac{1/2}{2} = \frac{1}{4}", font_size=44),
            MathTex(r"m \;\longrightarrow\; \frac{1}{m}", font_size=60, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(RIGHT * 3.4 + DOWN * 0.3)
        rows[2].set_x(rows.get_x())
        rule_box = SurroundingRectangle(rows[2], color=ACCENT, buff=0.25, corner_radius=0.08)

        flipping = VGroup(f_tan.copy(), f_dot.copy(), run.copy(), rise.copy())
        with self.voiceover(
            "Hvorfor én delt på? Se på tangenten til f i punktet én, to. "
            f"{mark('tri')}Går du en halv til høyre langs tangenten, går du to opp. Stigningstallet er to delt på "
            f"en halv, altså fire. {mark('flip')}Speil nå alt om linja y lik x. {mark('swap')}Speilingen bytter om "
            f"x og y, så den halve og toeren bytter plass. {mark('g')}Langs tangenten til g går du to til høyre og "
            f"en halv opp. Stigningstallet er en halv delt på to, altså én fjerdedel. {mark('rule')}Sånn er det "
            "alltid: når grafen speiles, snus stigningstallet på hodet. m blir én delt på m."
        ):
            self.play(Create(axes), Create(fg), FadeIn(labels[0]), run_time=1.2)
            self.play(Create(f_tan), GrowFromCenter(f_dot), FadeIn(f_pt))
            self.wait_until_bookmark("tri")
            self.play(Create(run), FadeIn(f_half))
            self.play(Create(rise), FadeIn(f_two))
            self.play(Write(rows[0]))
            self.wait_until_bookmark("flip")
            self.play(Create(line), FadeIn(labels[2]))
            self.play(flip(flipping, axes), FadeIn(gg), FadeIn(labels[1]), run_time=1.8)
            self.wait_until_bookmark("swap")
            self.play(TransformFromCopy(f_half, g_half, path_arc=-PI / 2), TransformFromCopy(f_two, g_two, path_arc=PI / 2),
                      FadeIn(g_pt), run_time=1.5)
            self.wait_until_bookmark("g")
            self.play(Write(rows[1]))
            self.wait_until_bookmark("rule")
            self.play(Write(rows[2]), Create(rule_box))
        self.wait(0.5)
        self.clear()

        self.heading(3)
        steps = VGroup(
            MathTex(r"f\big(g(x)\big) = x", font_size=56),
            MathTex(r"f'\big(g(x)\big) \cdot g'(x) = 1", font_size=56),
            MathTex(RULE, font_size=56),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(LEFT * 2.2 + DOWN * 0.2)
        notes = VGroup(
            Text("g opphever det f gjør", font_size=26, color=MUTED),
            Text("deriver begge sider:\nkjerneregelen, kjerne g(x)", font_size=26, color=MUTED, line_spacing=0.8),
            MathTex(r"\text{del på } f'\big(g(x)\big)", font_size=34, color=MUTED),
        )
        for n, s in zip(notes, steps):
            n.match_y(s).align_to(RIGHT * 1.9, LEFT)  # one column, clear of the widest step
        answer_box = SurroundingRectangle(steps[2], color=ACCENT, buff=0.22, corner_radius=0.08)
        with self.voiceover(
            "Du kan også vise regelen med kjerneregelen. "
            f"{mark('id')}Setter du g av x inn i f, får du tilbake x, fordi g opphever det f gjør. "
            f"{mark('diff')}Deriver begge sider. Venstre side er sammensatt, med kjernen g av x. Kjerneregelen gir "
            "f derivert av g av x, ganger g derivert av x. Høyre side blir én. "
            f"{mark('div')}Del på f derivert av g av x, så står regelen der. Og nå ser du hvorfor f derivert skal "
            "regnes ut i g av x: det er kjernen."
        ):
            self.wait_until_bookmark("id")
            self.play(Write(steps[0]), FadeIn(notes[0], shift=LEFT * 0.2))
            self.wait_until_bookmark("diff")
            self.play(Write(steps[1]), FadeIn(notes[1], shift=LEFT * 0.2), run_time=1.5)
            self.wait_until_bookmark("div")
            self.play(Write(steps[2]), FadeIn(notes[2], shift=LEFT * 0.2), run_time=1.5)
            self.play(Create(answer_box))
        self.wait(0.5)
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        task = MathTex(r"f(x) = x^3 + x \qquad g'(2) = \,?", font_size=40, color=MUTED)
        wrong = MathTex(r"g'(2) = \frac{1}{f'(2)} = \frac{1}{13}", font_size=48, color=RED)
        note = MathTex(r"2 \text{ er en } y\text{-verdi for } f", font_size=32, color=RED)
        right = MathTex(r"f(1) = 2 \;\Rightarrow\; g'(2) = \frac{1}{f'(1)} = \frac{1}{4}", font_size=44, color=GREEN)
        col = VGroup(task, VGroup(wrong, note).arrange(DOWN, buff=0.2), right).arrange(DOWN, buff=0.6)
        fit(col, 6.0).move_to(LEFT * 3.3 + DOWN * 0.3)

        axes = Axes(x_range=[0, 4.5, 1], y_range=[0, 2, 1], x_length=5.4, y_length=3.6,
                    axis_config={"color": AXIS, "include_numbers": True, "font_size": 22}).move_to(RIGHT * 3.6 + DOWN * 0.3)
        gg = axes.plot_parametric_curve(lambda t: np.array([f(t), t]), t_range=[0, F_HI], color=FG, stroke_width=5)
        g_lab = MathTex("g", font_size=36).next_to(gg.get_end(), UP, 0.15)
        dot = Dot(axes.c2p(2, 1), radius=0.09, color=ACCENT)
        pt = MathTex(r"(2,\ 1)", font_size=28, color=ACCENT).next_to(dot, DOWN, 0.3)
        good = tangent(axes, 2, 1, 1 / 4, 2.0, GREEN)
        bad = tangent(axes, 2, 1, 1 / 13, 2.0, RED)
        good_lab = MathTex(r"\tfrac{1}{4}", font_size=30, color=GREEN).next_to(good.get_end(), UP, 0.1)
        bad_lab = MathTex(r"\tfrac{1}{13}", font_size=30, color=RED).next_to(bad.get_end(), DOWN, 0.1)
        with self.voiceover(
            "Den vanligste feilen er å sette feil tall inn i f derivert. "
            f"{mark('wrong')}Skal du finne g derivert av to, er det fristende å regne ut f derivert av to. Det gir "
            f"én delt på tretten. {mark('why')}Men to er en y-verdi for f, ikke en x-verdi. {mark('right')}f derivert "
            "skal regnes ut i a, der f av a er to. Det er a lik én, og svaret er én fjerdedel. "
            f"{mark('graph')}På grafen ser du forskjellen. Linja med stigningstall én fjerdedel følger g i punktet "
            f"to, én. {mark('bad')}Linja med én trettendedel er altfor slak."
        ):
            self.play(FadeIn(task), Create(axes), Create(gg), FadeIn(g_lab), run_time=1.2)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("why")
            self.play(FadeIn(note))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("graph")
            self.play(GrowFromCenter(dot), FadeIn(pt), Create(good), FadeIn(good_lab))
            self.wait_until_bookmark("bad")
            self.play(Create(bad), FadeIn(bad_lab))
        self.clear()

        self.heading(4)
        task2 = MathTex(r"\text{Tangenten til } f \text{ i } (1,\ 2) \text{ har } m = 4", font_size=40, color=MUTED)
        wrong2 = MathTex(r"g'(2) = -\frac{1}{4}", font_size=56, color=RED)
        note2 = MathTex(r"-\frac{1}{m} \text{ er stigningstallet til en normal}", font_size=34, color=RED)
        right2 = MathTex(r"g'(2) = \frac{1}{4}", font_size=56, color=GREEN)
        note3 = Text("Speilingen snur brøken, ikke fortegnet", font_size=28, color=GREEN)
        VGroup(task2, VGroup(wrong2, note2).arrange(DOWN, buff=0.25), VGroup(right2, note3).arrange(DOWN, buff=0.25)
               ).arrange(DOWN, buff=0.7).move_to(DOWN * 0.3)
        with self.voiceover(
            "En annen feil er å svare minus én fjerdedel. "
            f"{mark('wrong')}Minus én delt på m er stigningstallet til en normal, en linje som står vinkelrett på "
            f"tangenten. {mark('right')}Speilingen snur brøken, men ikke fortegnet. Stiger f, så stiger g også. "
            "Svaret er pluss én fjerdedel."
        ):
            self.play(FadeIn(task2), Write(wrong2))
            self.wait_until_bookmark("wrong")
            self.play(Create(Cross(wrong2, stroke_color=RED, stroke_width=5)), FadeIn(note2))
            self.wait_until_bookmark("right")
            self.play(Write(right2), FadeIn(note3))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

        self.heading(4)

        def h(x: float) -> float:
            return (x - 1) ** 3 + 2

        lo, hi = -0.5, 3.5
        axes2 = mirror_axes(lo, hi, 5.2, [2, 3]).move_to(LEFT * 3.7 + DOWN * 0.45)
        # (x − 1)³ + 2 stays inside −0,5 ≤ y ≤ 3,5 for −0,357 ≤ x ≤ 2,144.
        hg = axes2.plot(h, x_range=[-0.357, 2.144], color=FG, stroke_width=5)
        hinv = axes2.plot_parametric_curve(lambda t: np.array([h(t), t]), t_range=[-0.357, 2.144], color=FG,
                                           stroke_width=5)
        line2 = mirror_line(axes2, lo, hi)
        h_lab = MathTex("f", font_size=36).next_to(axes2.c2p(2.144, 3.5), RIGHT, 0.15)
        hinv_lab = MathTex("g", font_size=36).next_to(axes2.c2p(3.5, 2.144), UP, 0.15)
        flat = VGroup(Line(axes2.c2p(0.3, 2), axes2.c2p(1.7, 2), color=ACCENT, stroke_width=5),
                      Dot(axes2.c2p(1, 2), radius=0.09, color=ACCENT))
        flat_pt = MathTex(r"(1,\ 2)", font_size=28, color=ACCENT).next_to(axes2.c2p(1, 2), UP, 0.2).shift(LEFT * 0.35)
        upright = flat.copy()
        up_pt = MathTex(r"(2,\ 1)", font_size=28, color=ACCENT).next_to(axes2.c2p(2, 1), RIGHT, 0.2).shift(DOWN * 0.3)
        col3 = VGroup(
            MathTex(r"f(x) = (x - 1)^3 + 2", font_size=44),
            MathTex(r"f'(1) = 3(1 - 1)^2 = 0", font_size=44),
            MathTex(r"g'(2) = \frac{1}{f'(1)} = \frac{1}{0}", font_size=44, color=MUTED),
            MathTex(r"g'(2) = 0", font_size=48, color=RED),
            Text("Loddrett tangent:\ng er ikke deriverbar i 2", font_size=30, color=GREEN, line_spacing=0.8),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to(RIGHT * 3.4 + DOWN * 0.35)
        with self.voiceover(
            "Til slutt et spesialtilfelle. "
            f"{mark('f')}Her er f av x lik x minus én, i tredje, pluss to. I punktet én, to er tangenten vannrett, "
            f"så f derivert av én er null. {mark('flip')}Speiler du, blir den vannrette tangenten loddrett. "
            f"{mark('div')}Formelen gir én delt på null, og det går ikke. {mark('wrong')}Mange svarer da at g "
            f"derivert av to er null. Men det er f som har vannrett tangent, ikke g. {mark('right')}En loddrett "
            "linje har ikke noe stigningstall, så g er ikke deriverbar i to."
        ):
            self.play(Create(axes2), Create(hg), FadeIn(h_lab), Write(col3[0]), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(Create(flat), FadeIn(flat_pt), Write(col3[1]))
            self.wait_until_bookmark("flip")
            self.play(Create(line2))
            self.play(flip(upright, axes2), FadeIn(hinv), FadeIn(hinv_lab), FadeIn(up_pt), run_time=1.8)
            self.wait_until_bookmark("div")
            self.play(Write(col3[2]))
            self.wait_until_bookmark("wrong")
            self.play(Write(col3[3]))
            self.play(Create(Cross(col3[3], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(FadeIn(col3[4], shift=UP * 0.1))
        self.wait(0.5)
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2026 · Del 1 · Oppgave 6", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        task = VGroup(
            VGroup(
                Text("En funksjon f gitt ved", font_size=32),
                MathTex(r"f(x) = \ln(x + 2),", font_size=46),
                Text("har en omvendt funksjon g.", font_size=32),
            ).arrange(RIGHT, buff=0.2),
            VGroup(Text("Bestem", font_size=32), MathTex(r"g'(1).", font_size=46)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        fit(task, config.frame_width - 2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra R1 våren 2026. Den er fra del 1, så du har ingen hjelpemidler. "
            f"{mark('task')}En funksjon f gitt ved f av x lik l-n av parentesen x pluss to, har en omvendt funksjon g. "
            "Bestem g derivert av én. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        steps = VGroup(
            MathTex(r"f(a) = 1\colon\quad \ln(a + 2) = 1", font_size=46),
            MathTex(r"a + 2 = e \;\Rightarrow\; a = e - 2", font_size=46),
            MathTex(r"f'(x) = \frac{1}{x + 2}", font_size=46),
            MathTex(r"f'(e - 2) = \frac{1}{e - 2 + 2} = \frac{1}{e}", font_size=46),
            MathTex(r"g'(1) = \frac{1}{f'(e - 2)} = \frac{1}{1/e} = e", font_size=50),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to(LEFT * 1.4 + DOWN * 0.4)
        notes = VGroup(
            MathTex(r"\text{så } g(1) = e - 2", font_size=32, color=MUTED),
            MathTex(r"\text{kjerne } x + 2\text{, indre derivert } 1", font_size=32, color=MUTED),
        )
        notes[0].next_to(steps[1], RIGHT, 0.7)
        notes[1].next_to(steps[2], RIGHT, 0.7)
        answer_box = SurroundingRectangle(steps[4], color=ACCENT, buff=0.22, corner_radius=0.08)
        with self.voiceover(
            f"{mark('a')}Vi følger oppskriften. Først finner vi a slik at f av a er én. Det betyr at l-n av a pluss "
            f"to er én. {mark('e')}l-n av et tall er én når tallet er e. Så a pluss to er e, og a er e minus to. Det er "
            "ikke et pent tall, men det går helt fint."
        ):
            self.wait_until_bookmark("a")
            self.play(Write(steps[0]), run_time=1.5)
            self.wait_until_bookmark("e")
            self.play(Write(steps[1]), run_time=1.5)
            self.play(FadeIn(notes[0], shift=LEFT * 0.2))
        with self.voiceover(
            f"{mark('d')}Så deriverer vi f. Med kjerneregelen blir f derivert én delt på x pluss to, fordi kjernen har "
            f"den deriverte én. {mark('fa')}Setter vi inn e minus to, blir nevneren e, så f derivert av a er én delt "
            f"på e. {mark('ans')}Da er g derivert av én lik én delt på én delt på e. Det er e."
        ):
            self.wait_until_bookmark("d")
            self.play(Write(steps[2]), FadeIn(notes[1], shift=LEFT * 0.2))
            self.wait_until_bookmark("fa")
            self.play(Write(steps[3]), run_time=1.5)
            self.wait_until_bookmark("ans")
            self.play(Write(steps[4]), run_time=1.5)
            self.play(Create(answer_box))
        self.wait(0.5)
        self.clear()

        self.heading(5)
        check_head = Text("Kontroll: her kan du finne g", font_size=30, color=MUTED)
        check = VGroup(
            MathTex(r"y = \ln(x + 2) \;\Rightarrow\; x = e^y - 2", font_size=50),
            MathTex(r"g(x) = e^x - 2", font_size=50),
            MathTex(r"g'(x) = e^x \qquad g'(1) = e", font_size=50),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        VGroup(check_head, check).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(DOWN * 0.2)
        same = Text("samme svar", font_size=30, color=ACCENT).next_to(check[2], RIGHT, 0.7)
        with self.voiceover(
            "Her kan du faktisk finne g, så la oss sjekke svaret. "
            f"{mark('solve')}Løser du y lik l-n av x pluss to med hensyn på x, får du x lik e opphøyd i y, minus to. "
            f"{mark('g')}Bytter du om x og y, er g av x lik e opphøyd i x, minus to. {mark('dg')}Den deriverte er "
            "e opphøyd i x, og g derivert av én er e. Samme svar."
        ):
            self.play(FadeIn(check_head))
            self.wait_until_bookmark("solve")
            self.play(Write(check[0]), run_time=1.5)
            self.wait_until_bookmark("g")
            self.play(Write(check[1]))
            self.wait_until_bookmark("dg")
            self.play(Write(check[2]), FadeIn(same, shift=LEFT * 0.2))
        self.wait(0.5)
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card = self.rule_card(56).shift(UP * 1.6)
        recap = VGroup(
            MathTex(r"\text{1. Finn } a \text{ slik at } f(a) = b\text{. Da er } g(b) = a", font_size=36),
            MathTex(r"\text{2. Regn ut } f'(a)", font_size=36),
            MathTex(r"\text{3. } g'(b) = \frac{1}{f'(a)}", font_size=36),
            MathTex(r"\text{4. } f'(a) = 0\text{: loddrett tangent, } g \text{ er ikke deriverbar i } b", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(card, DOWN, 0.45)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.4)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            f"Kort oppsummert: {mark('s1')}finn først a slik at f av a er b. Da er g av b lik a. "
            f"{mark('s2')}Regn ut f derivert av a. {mark('s3')}Da er g derivert av b lik én delt på f derivert av a. "
            f"{mark('s4')}Og er f derivert av a lik null, har g en loddrett tangent, og er ikke deriverbar der. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card[0]), Write(card[1]))
            for i in range(1, 5):
                self.wait_until_bookmark(f"s{i}")
                self.play(FadeIn(recap[i - 1], shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
