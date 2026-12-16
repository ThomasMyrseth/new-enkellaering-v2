"""Cosinussetningen · Matematikk 1T · Trigonometri · Sinus-, cosinus- og arealsetningen.

Content: server/knowledge_base/1t/trigonometri/sinus-cosinus-og-arealsetningen.md, rule «Cosinussetningen».
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 5c, Utdanningsdirektoratet, PDF page 15 (bokmål).
The solutions are our own. Every number was checked with sympy: b = 5, c = 8, A = 60° gives
a² = 89 − 40 = 49 and a = 7 (√89 ≈ 9,4 with a right angle); back from a = 7, cos A = 40/80 = 1/2 and A = 60°;
multiplying (25 + 64 − 80) by cos 60° gives 4,5 and a ≈ 2,1 < 8 − 5; a = 49 > 5 + 8;
PQ = 8, PR = 3, ∠P = 60° gives QR² = 73 − 24 = 49 and QR = 7.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/sinus-cosinus-og-arealsetningen/cosinussetningen.py Cosinussetningen
With voice:            uv run manim -ql scenes/1t/sinus-cosinus-og-arealsetningen/cosinussetningen.py Cosinussetningen
Final:                 uv run manim -qh scenes/1t/sinus-cosinus-og-arealsetningen/cosinussetningen.py Cosinussetningen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, FG, FILL, FONT, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

COS = r"a^2 = b^2 + c^2 - 2bc \cdot \cos A"
# Glyph indices in MathTex(COS)[0]: 0 is a, 3..7 is b² + c², 8..16 the last term, 16 is A.
SIDE_A, PYTH, LAST, ANGLE_A = 0, slice(3, 8), slice(8, 17), 16
TOPIC_URL = "enkellaering.no/pensum/1t/trigonometri/sinus-cosinus-og-arealsetningen"
AGENDA = [
    "Hva er cosinussetningen?",
    "Finn en side",
    "Finn en vinkel",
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


def cos_formula(font_size: float) -> MathTex:
    """The rule, with the pair that belongs together (side a, angle A) in the accent colour."""
    f = MathTex(COS, font_size=font_size)
    f[0][SIDE_A].set_color(ACCENT)
    f[0][ANGLE_A].set_color(ACCENT)
    return f


def tri(b: float, c: float, angle: float, unit: float = 0.5, sides=("a", "b", "c"), arc_label=None,
        names=("A", "B", "C"), font_size: float = 36) -> VGroup:
    """A triangle with `angle` (degrees) at its first corner, which sits at ORIGIN: side c runs right, side b up.

    sides: MathTex labels for (the side opposite the angle, b, c); the opposite side and the angle are in ACCENT,
    because they are the pair the rule ties together. The parts are attributes: .a .b .c, .la .lb .lc, .arc, .larc.
    """
    t = angle * DEGREES
    A, B = ORIGIN, RIGHT * c * unit
    C = b * unit * np.array([np.cos(t), np.sin(t), 0.0])
    centre = (A + B + C) / 3
    g = VGroup()
    g.body = Polygon(A, B, C, stroke_width=0, fill_color=FILL, fill_opacity=0.45)
    g.a = Line(B, C, color=ACCENT, stroke_width=6)
    g.b = Line(A, C, color=FG, stroke_width=4)
    g.c = Line(A, B, color=FG, stroke_width=4)
    if abs(angle - 90) < 0.5:
        g.arc = RightAngle(g.c, g.b, length=0.32, color=ACCENT, stroke_width=4)
    else:
        g.arc = Angle(g.c, g.b, radius=0.55, color=ACCENT, stroke_width=4)

    def outside(m: Mobject, p, q) -> Mobject:
        d = q - p
        n = np.array([-d[1], d[0], 0.0]) / np.linalg.norm(d)
        if np.dot(n, centre - (p + q) / 2) > 0:
            n = -n
        return m.move_to((p + q) / 2 + n * (0.15 + 0.5 * (abs(n[0]) * m.width + abs(n[1]) * m.height)))

    g.la, g.lb, g.lc = (
        outside(MathTex(s, font_size=font_size, color=ACCENT if i == 0 else FG), p, q) if s else VGroup()
        for i, (s, p, q) in enumerate(zip(sides, (B, A, A), (C, C, B)))
    )
    g.larc = VGroup()
    if arc_label:
        g.larc = MathTex(arc_label, font_size=font_size - 4, color=ACCENT)
        r = 0.67 + 0.5 * max(g.larc.width, g.larc.height)
        g.larc.move_to(r * np.array([np.cos(t / 2), np.sin(t / 2), 0.0]))
    g.names = VGroup(
        *(MathTex(n, font_size=font_size - 4, color=MUTED).move_to(p + normalize(p - centre) * 0.36)
          for n, p in zip(names or (), (A, B, C)))
    )
    g.add(g.body, g.b, g.c, g.a, g.arc, g.la, g.lb, g.lc, g.larc, g.names)
    return g


class Cosinussetningen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.find_side()
        self.find_angle()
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

    def steps(self, lines, top: float, left: float, font_size: float = 46, width: float = 7.5) -> VGroup:
        """Write equation lines one under the other, each with its own narration; top is the first line's top edge."""
        stack = VGroup()
        for tex, speech in lines:
            eq = fit(MathTex(tex, font_size=font_size), width)
            if stack:
                eq.next_to(stack, DOWN, 0.4, LEFT)
            else:
                eq.set_y(top, UP).set_x(left, LEFT)
            with self.voiceover(speech):
                self.play(Write(eq), run_time=1.6)
            stack.add(eq)
        return stack

    # --- intro: a triangle worth solving, then the agenda ------------------------------------

    def intro(self):
        t = tri(5, 8, 60, unit=0.62, sides=("?", "5", "8"), arc_label=r"60^\circ", names=None, font_size=44)
        t.shift(LEFT * 6.0 + DOWN * 1.5)

        title = fit(Text("Cosinussetningen", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Trigonometri", font_size=26, color=MUTED)
        formula = cos_formula(46)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.5 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(t, right, brand)

        with self.voiceover(
            f"Du kjenner to sider i en trekant, fem og åtte, {mark('ang')}og vinkelen mellom dem: seksti grader. "
            f"{mark('q')}Hvor lang er den tredje siden? Trekanten er ikke rettvinklet, så du kan ikke bruke "
            f"Pytagoras. {mark('f')}Men cosinussetningen virker i alle trekanter."
        ):
            self.play(Indicate(VGroup(t.b, t.lb), color=FG, scale_factor=1.05),
                      Indicate(VGroup(t.c, t.lc), color=FG, scale_factor=1.05), run_time=1.2)
            self.wait_until_bookmark("ang")
            self.play(Indicate(VGroup(t.arc, t.larc), color=ACCENT), run_time=1)
            self.wait_until_bookmark("q")
            self.play(Indicate(t.la, color=ACCENT, scale_factor=1.6), ShowPassingFlash(
                t.a.copy().set_stroke(width=12), time_width=0.6), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(item, font_size=30) for item in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        times = VGroup()
        for name, title_ in zip(names, AGENDA):
            shown = self.chapters.shown(title_)
            time = Text(shown or "–:––", font_size=30, color=ACCENT if shown else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva cosinussetningen sier. {mark('r2')}Så regner vi ut "
            f"den ukjente siden, {mark('r3')}og bruker setningen baklengs for å finne en vinkel. "
            f"{mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(t, brand)),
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
        f = cos_formula(64).move_to(UP * 1.9)
        origin = LEFT * 5.0 + DOWN * 2.7
        t = tri(5, 8, 60, unit=0.5).shift(origin)
        with self.voiceover(
            "Her er cosinussetningen. "
            f"{mark('f')}a i andre er lik b i andre pluss c i andre, minus to b c ganger cosinus til A. "
            f"{mark('pair')}Det viktigste er å vite hva som hører sammen. Siden a står rett overfor vinkelen A. "
            f"{mark('bc')}Og b og c er de to sidene som møtes i A. Det er de som lager vinkelen."
        ):
            self.play(FadeIn(t.body), Create(VGroup(t.a, t.b, t.c)), FadeIn(VGroup(t.la, t.lb, t.lc, t.names)),
                      Create(t.arc), run_time=1.5)
            self.wait_until_bookmark("f")
            self.play(Write(f), run_time=3)
            self.wait_until_bookmark("pair")
            self.play(Indicate(f[0][SIDE_A], color=ACCENT, scale_factor=1.5),
                      Indicate(f[0][ANGLE_A], color=ACCENT, scale_factor=1.5),
                      Indicate(VGroup(t.a, t.la), color=ACCENT), Indicate(t.arc, color=ACCENT, scale_factor=1.5),
                      run_time=1.5)
            self.wait_until_bookmark("bc")
            self.play(Indicate(VGroup(t.b, t.lb), color=FG), Indicate(VGroup(t.c, t.lc), color=FG), run_time=1.2)

        # The same picture, now following the angle.
        angle = ValueTracker(60)
        moving = always_redraw(
            lambda: tri(5, 8, angle.get_value(), unit=0.5, arc_label=f"{round(angle.get_value())}^\\circ").shift(origin)
        )
        rows = VGroup(
            *(
                VGroup(MathTex(tex, font_size=42), Text(text, font_size=28, color=MUTED)).arrange(
                    DOWN, aligned_edge=LEFT, buff=0.12
                )
                for tex, text in (
                    (r"A = 90^\circ \;\Rightarrow\; \cos A = 0", "Pytagoras: a² = b² + c²"),
                    (r"A < 90^\circ \;\Rightarrow\; \cos A > 0", "a blir kortere"),
                    (r"A > 90^\circ \;\Rightarrow\; \cos A < 0", "a blir lengre"),
                )
            )
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.4 + DOWN * 1.35)
        with self.voiceover(
            f"Kjenner du igjen starten? {mark('pyth')}a i andre er lik b i andre pluss c i andre. Det er Pytagoras. "
            f"{mark('open')}Gjør vi vinkel A rett, altså nitti grader, {mark('zero')}blir cosinus til A null, "
            "og hele det siste leddet forsvinner. Da står bare Pytagoras igjen. "
            f"{mark('acute')}Er vinkelen spiss, er cosinus positiv. Da trekker du noe fra, og a blir kortere enn "
            f"med Pytagoras. {mark('obtuse')}Er vinkelen stump, er cosinus negativ. Minus ganger minus blir pluss, "
            "og a blir lengre. Cosinussetningen er altså Pytagoras for alle trekanter."
        ):
            self.remove(*t.get_family())  # Scene.remove skips families, and t's parts were added one by one
            self.add(moving)
            self.wait_until_bookmark("pyth")
            self.play(Circumscribe(f[0][0:8], color=ACCENT, fade_out=True), run_time=1.5)
            self.wait_until_bookmark("open")
            self.play(angle.animate.set_value(90), run_time=1.8)
            self.wait_until_bookmark("zero")
            self.play(f[0][LAST].animate.set_opacity(0.2), FadeIn(rows[0], shift=LEFT * 0.2))
            self.wait_until_bookmark("acute")
            self.play(f[0][LAST].animate.set_opacity(1), angle.animate.set_value(60), run_time=1.8)
            self.play(FadeIn(rows[1], shift=LEFT * 0.2))
            self.wait_until_bookmark("obtuse")
            self.play(angle.animate.set_value(120), run_time=2.2)
            self.play(FadeIn(rows[2], shift=LEFT * 0.2))
        moving.clear_updaters()
        self.clear()

    # --- 2 · finn en side --------------------------------------------------------------------

    def find_side(self):
        self.section(2)
        origin = LEFT * 6.4 + DOWN * 1.6
        t = tri(5, 8, 60, unit=0.55, sides=(r"a = \,?", "b = 5", "c = 8"), arc_label=r"60^\circ").shift(origin)
        known = Text("Kjent: to sider og vinkelen mellom", font_size=24, color=MUTED).next_to(t, DOWN, 0.45)
        known.set_x(t.get_x())
        f = MathTex(COS, font_size=40, color=MUTED).move_to(UP * 2.3).set_x(-1.0, LEFT)
        with self.voiceover(
            "Når du kjenner to sider og vinkelen mellom dem, gir cosinussetningen deg den tredje siden. "
            f"{mark('tri')}Vi tar trekanten fra starten: b er fem, c er åtte, og vinkelen A mellom dem er seksti "
            f"grader. {mark('opp')}Siden vi leter etter står rett overfor vinkelen. Det er a. "
            f"{mark('f')}Så setter vi tallene inn i formelen."
        ):
            self.play(FadeIn(t, shift=UP * 0.2), FadeIn(known), run_time=1.2)
            self.wait_until_bookmark("tri")
            self.play(Indicate(VGroup(t.b, t.lb), color=FG), Indicate(VGroup(t.c, t.lc), color=FG),
                      Indicate(VGroup(t.arc, t.larc), color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("opp")
            self.play(Indicate(VGroup(t.a, t.la), color=ACCENT), Indicate(t.arc, color=ACCENT, scale_factor=1.5))
            self.wait_until_bookmark("f")
            self.play(FadeIn(f))

        stack = self.steps(
            [
                (r"a^2 = 5^2 + 8^2 - 2 \cdot 5 \cdot 8 \cdot \cos 60^\circ",
                 "Fem og åtte går inn for b og c, og seksti grader for A."),
                (r"a^2 = 25 + 64 - 80 \cdot \frac{1}{2}",
                 "Fem i andre er tjuefem, og åtte i andre er sekstifire. To ganger fem ganger åtte er åtti. "
                 "Og cosinus til seksti grader er en halv. Den bør du kunne utenat, for på del én av eksamen "
                 "har du ikke kalkulator."),
                (r"a^2 = 89 - 40 = 49",
                 "Åtti ganger en halv er førti. Tjuefem pluss sekstifire er åttini, og åttini minus førti er førtini."),
            ],
            top=f.get_bottom()[1] - 0.45, left=-1.0,
        )
        root = MathTex(r"a = \sqrt{49} = 7", font_size=46).next_to(stack, DOWN, 0.4, LEFT)
        box = SurroundingRectangle(root, color=ACCENT, buff=0.18, corner_radius=0.08)
        found = tri(5, 8, 60, unit=0.55, sides=("a = 7", "b = 5", "c = 8"), arc_label=r"60^\circ").shift(origin)
        with self.voiceover(
            f"Nå har du a i andre, ikke a. {mark('root')}Kvadratroten av førtini er sju, så den tredje siden er sju. "
            f"{mark('check')}Stemmer det? Med en rett vinkel hadde a vært kvadratroten av åttini, litt over ni. "
            "Vinkelen vår er spiss, så a skal bli kortere. Og sju er kortere."
        ):
            self.wait_until_bookmark("root")
            self.play(Write(root))
            self.play(Create(box), Transform(t.la, found.la))
        self.clear()

    # --- 3 · finn en vinkel ------------------------------------------------------------------

    def find_angle(self):
        self.section(3)
        origin = LEFT * 6.4 + DOWN * 1.6
        t = tri(5, 8, 60, unit=0.55, sides=("a = 7", "b = 5", "c = 8"), arc_label="?").shift(origin)
        known = Text("Kjent: alle tre sidene", font_size=24, color=MUTED).next_to(t, DOWN, 0.45).set_x(t.get_x())
        with self.voiceover(
            "Cosinussetningen virker også baklengs. Kjenner du alle tre sidene, kan du finne en vinkel. "
            f"{mark('tri')}Vi tar den samme trekanten: sju, fem og åtte. Hvor stor er vinkel A? "
            f"{mark('opp')}Siden rett overfor A er sju, så sju står alene på venstre side."
        ):
            self.play(FadeIn(t, shift=UP * 0.2), FadeIn(known), run_time=1.2)
            self.wait_until_bookmark("tri")
            self.play(Indicate(VGroup(t.la, t.lb, t.lc), color=FG), run_time=1.2)
            self.wait_until_bookmark("opp")
            self.play(Indicate(VGroup(t.a, t.la), color=ACCENT), Indicate(t.larc, color=ACCENT, scale_factor=1.6))

        stack = self.steps(
            [
                (r"7^2 = 5^2 + 8^2 - 2 \cdot 5 \cdot 8 \cdot \cos A",
                 "Resten setter du inn som før. Nå er det cosinus til A som er ukjent."),
                (r"49 = 89 - 80 \cos A",
                 "Sju i andre er førtini. Tjuefem pluss sekstifire er åttini, og to ganger fem ganger åtte er åtti."),
                (r"80 \cos A = 89 - 49 = 40",
                 "Flytt leddet med cosinus over til venstre, og førtini over til høyre. Da står det åtti cosinus A "
                 "er lik åttini minus førtini, altså førti."),
                (r"\cos A = \frac{40}{80} = \frac{1}{2}",
                 "Del på åtti, så får du at cosinus til A er en halv."),
            ],
            top=2.5, left=-1.0,
        )
        answer = MathTex(r"A = 60^\circ", font_size=46).next_to(stack, DOWN, 0.4, LEFT)
        box = SurroundingRectangle(answer, color=ACCENT, buff=0.18, corner_radius=0.08)
        found = tri(5, 8, 60, unit=0.55, sides=("a = 7", "b = 5", "c = 8"), arc_label=r"60^\circ").shift(origin)
        with self.voiceover(
            f"{mark('ang')}Vinkelen med cosinus en halv er seksti grader. På kalkulatoren bruker du invers cosinus. "
            "Det er den samme vinkelen som vi startet med, så svaret stemmer."
        ):
            self.wait_until_bookmark("ang")
            self.play(Write(answer))
            self.play(Create(box), Transform(t.larc, found.larc))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        wrong1 = MathTex(r"a^2 = (25 + 64 - 80) \cdot \cos 60^\circ = 9 \cdot \frac{1}{2} = 4{,}5",
                         font_size=48, color=RED)
        check1 = MathTex(r"a = \sqrt{4{,}5} \approx 2{,}1", r"\;<\; 8 - 5 = 3", font_size=42, color=MUTED)
        check1[1].set_color(RED)
        right1 = MathTex(r"a^2 = 25 + 64 - 80 \cdot \frac{1}{2} = 89 - 40 = 49", font_size=48, color=GREEN)
        tip = Text("Gang 2bc med cos A først, og trekk det fra", font_size=30, color=MUTED)
        rows = VGroup(wrong1, check1, right1, tip).arrange(DOWN, buff=0.6).shift(DOWN * 0.25)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            "Den vanligste feilen er å regne fra venstre mot høyre. "
            f"{mark('wrong')}Først tjuefem pluss sekstifire minus åtti, som er ni, og så ganger du med cosinus til "
            f"seksti grader. Da får du fire komma fem, og a blir omtrent to komma en. {mark('check')}Men en side kan "
            "aldri være kortere enn forskjellen på de to andre, her åtte minus fem, altså tre. "
            f"{mark('right')}Cosinus til A hører bare til leddet to b c. Gang det sammen først: åtti ganger en halv "
            f"er førti. Så trekker du fra, og får førtini som før. {mark('tip')}Altså: gang to b c med cosinus "
            "først, og trekk det fra etterpå."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong1), run_time=2)
            self.wait_until_bookmark("check")
            self.play(Write(check1))
            self.play(Create(Cross(wrong1, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right1), run_time=2)
            self.play(Create(SurroundingRectangle(right1, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        wrong2 = MathTex(r"a^2 = 49", r"\quad \Rightarrow \quad", r"a = 49", font_size=60, color=RED)
        check2 = MathTex(r"49 \;>\; 5 + 8 = 13", font_size=44, color=MUTED)
        right2 = MathTex(r"a = \sqrt{49} = 7", font_size=60, color=GREEN)
        VGroup(wrong2, check2, right2).arrange(DOWN, buff=0.8).shift(DOWN * 0.2)
        with self.voiceover(
            "Den andre feilen er å glemme kvadratroten. Formelen gir deg a i andre, ikke a. "
            f"{mark('wrong')}Svarer du førtini, {mark('check')}blir siden lengre enn fem og åtte til sammen. "
            "Det går ikke: en side kan aldri være lengre enn de to andre til sammen. "
            f"{mark('right')}Ta kvadratroten til slutt. a er kvadratroten av førtini, altså sju."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.wait_until_bookmark("check")
            self.play(Write(check2))
            self.play(Create(Cross(wrong2[2], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 1 · Oppgave 5c", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # MarkupText, not Text with t2s: t2s shifts the baseline after the italic letters.
        task = VGroup(
            MarkupText("Gitt en trekant <i>PQR</i> der <i>PQ</i> = 8, <i>PR</i> = 3 og ∠<i>P</i> = 60°",
                       font=FONT, font_size=32, color=FG),
            MarkupText("c) Bestem lengden av siden <i>QR</i>.", font=FONT, font_size=32, color=FG),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én av 1T-eksamen våren 2025. Del én er uten hjelpemidler. "
            f"{mark('task')}Gitt en trekant P-Q-R der P-Q er åtte, P-R er tre og vinkel P er seksti grader. "
            "Bestem lengden av siden Q-R. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        origin = LEFT * 6.6 + DOWN * 1.8
        t = tri(3, 8, 60, unit=0.6, sides=("?", "3", "8"), arc_label=r"60^\circ", names=("P", "Q", "R"))
        t.shift(origin)
        with self.voiceover(
            f"Start med en skisse. {mark('tri')}Sidene P-Q og P-R møtes i P, og vinkelen mellom dem er seksti grader. "
            "To sider og vinkelen mellom: da er det cosinussetningen. "
            f"{mark('opp')}Siden Q-R står rett overfor vinkel P, så den står alene på venstre side."
        ):
            self.wait_until_bookmark("tri")
            self.play(FadeIn(t.body), Create(VGroup(t.a, t.b, t.c)), FadeIn(VGroup(t.lb, t.lc, t.names)),
                      Create(t.arc), FadeIn(t.larc), run_time=1.5)
            self.wait_until_bookmark("opp")
            self.play(FadeIn(t.la), Indicate(t.a, color=ACCENT), Indicate(t.arc, color=ACCENT, scale_factor=1.5))

        stack = self.steps(
            [
                (r"QR^2 = PQ^2 + PR^2 - 2 \cdot PQ \cdot PR \cdot \cos P",
                 "Med disse bokstavene blir setningen slik: Q-R i andre til venstre, og P-Q og P-R der b og c "
                 "sto."),
                (r"QR^2 = 8^2 + 3^2 - 2 \cdot 8 \cdot 3 \cdot \cos 60^\circ",
                 "Sett inn åtte, tre og seksti grader."),
                (r"QR^2 = 64 + 9 - 48 \cdot \frac{1}{2} = 73 - 24 = 49",
                 "Åtte i andre er sekstifire, og tre i andre er ni. To ganger åtte ganger tre er førtiåtte, og "
                 "cosinus til seksti grader er en halv. Det viste du faktisk i oppgave a. Førtiåtte ganger en halv "
                 "er tjuefire, og syttitre minus tjuefire er førtini."),
            ],
            top=2.5, left=-0.9, font_size=44, width=7.4,
        )
        answer = MathTex(r"QR = \sqrt{49} = 7", font_size=46).next_to(stack, DOWN, 0.45, LEFT)
        box = SurroundingRectangle(answer, color=ACCENT, buff=0.18, corner_radius=0.08)
        check = MathTex(r"8 - 3 \;<\; 7 \;<\; 8 + 3", font_size=36, color=MUTED).next_to(box, RIGHT, 0.6)
        found = tri(3, 8, 60, unit=0.6, sides=("7", "3", "8"), arc_label=r"60^\circ", names=("P", "Q", "R"))
        found.shift(origin)
        with self.voiceover(
            f"Og så kvadratroten. {mark('ans')}Q-R er sju. "
            f"{mark('check')}Sju ligger mellom åtte minus tre og åtte pluss tre, så svaret er rimelig."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Transform(t.la, found.la))
            self.play(Create(box))
            self.wait_until_bookmark("check")
            self.play(FadeIn(check, shift=LEFT * 0.2))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = cos_formula(72).shift(UP * 1.6)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Siden alene til venstre står rett overfor vinkelen", font_size=28),
            Text("2. To sider og vinkelen mellom: finn den tredje siden", font_size=28),
            Text("3. Tre sider: løs likningen for cos A", font_size=28),
            Text("4. Gang 2bc med cos A først, og husk kvadratroten", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1.0)
        with self.voiceover(
            "Kort oppsummert: cosinussetningen er Pytagoras med et ekstra ledd. Siden alene på venstre side står "
            "rett overfor vinkelen. Kjenner du to sider og vinkelen mellom dem, finner du den tredje siden. "
            "Kjenner du alle tre sidene, løser du for cosinus til vinkelen. Gang to b c med cosinus først, og husk "
            f"kvadratroten til slutt. {mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag "
            "på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
