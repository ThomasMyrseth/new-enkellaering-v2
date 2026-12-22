"""Den trigonometriske identiteten · Matematikk 1T · Trigonometri · Sinus, cosinus og tangens.

Content: server/knowledge_base/1t/trigonometri/sinus-cosinus-og-tangens.md, rule «Den trigonometriske identiteten»
(why: P = (cos v, sin v) on the unit circle and Pythagoras; use: cos v from sin v; mistakes: the sign and
sin v + cos v = 1), plus the short form sin²v from common usage.
Exam task: Eksamen 1T vår 2023 (MAT1021, LK20), del 1, oppgave 1, Utdanningsdirektoratet, PDF page 13.
In the PDF figure the right angle is bottom left and u bottom right, between 6 and 10, so 8 is opposite u.
The solutions are our own. Every number was checked with sympy: sin²v + cos²v simplifies to 1; 3² + 4² = 5²,
(3/5)² = 9/25, (4/5)² = 16/25, 9/25 + 16/25 = 1; the 3-4-5 angle atan2(3, 4) ≈ 36.87° has cos 4/5 = 0,80,
sin 3/5 = 0,60 (squares 0,64 and 0,36); 120° has cos −1/2, sin √3/2 ≈ 0,87 and (sin 120°)² = 3/4;
1 − 9/25 = 16/25 and x² = 16/25 gives ±4/5, √(16/25) = 4/5; cos 60° = 1/2 gives 1 − 1/4 = 3/4 and
√(3/4) = √3/2 = sin 60°; the obtuse angle 180° − 36.87° ≈ 143.13° has sin 3/5 and cos −4/5; 3/5 + 4/5 = 7/5;
(sin 30°)² = 1/4, 30² = 900 and sin 900° = 0; exam: 8² + 6² = 10², sin u = 8/10 = 4/5, cos u = 6/10 = 3/5,
(8/10)² = 64/100, (6/10)² = 36/100, 64/100 + 36/100 = 100/100 = 1.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1t/sinus-cosinus-og-tangens/den_trigonometriske_identiteten.py TrigonometriskIdentitet
With voice:            ./render.sh scenes/1t/sinus-cosinus-og-tangens/den_trigonometriske_identiteten.py TrigonometriskIdentitet
Final:                 ./render.sh scenes/1t/sinus-cosinus-og-tangens/den_trigonometriske_identiteten.py TrigonometriskIdentitet final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"(\sin v)^2 + (\cos v)^2 = 1"
V345 = np.degrees(np.arctan2(3, 4))  # the angle of the 3-4-5 triangle: sin 3/5, cos 4/5
TOPIC_URL = "enkellaering.no/pensum/1t/trigonometri/sinus-cosinus-og-tangens"
AGENDA = [
    "Hva sier identiteten?",
    "Finn cosinus fra sinus",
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


class Komma(DecimalNumber):
    """A DecimalNumber with a Norwegian decimal comma."""

    def __init__(self, number=0, **kwargs):
        super().__init__(number, group_with_commas=False, **kwargs)

    def _get_num_string(self, number):
        return super()._get_num_string(number).replace(".", ",")


def outside(m: Mobject, p, q, centre) -> Mobject:
    """Put a side label just outside the side pq, on the far side from the triangle's centre."""
    d = q - p
    n = np.array([-d[1], d[0], 0.0]) / np.linalg.norm(d)
    if np.dot(n, centre - (p + q) / 2) > 0:
        n = -n
    return m.move_to((p + q) / 2 + n * (0.15 + 0.5 * (abs(n[0]) * m.width + abs(n[1]) * m.height)))


def right_tri(adj: float, opp: float, unit: float = 0.8, labels=("4", "3", "5"), angle: str = "v",
              flip: bool = False, font_size: float = 40) -> VGroup:
    """A right triangle with the angle at its first corner V (at ORIGIN) and the right angle at R.

    The adjacent leg runs from V along the x-axis (to the left if flip), the opposite leg straight up from R.
    labels: MathTex for (adjacent, opposite, hypotenuse). Parts: .body .adj .opp .hyp .ra .arc .larc
    and the labels .ladj .lopp .lhyp.
    """
    d = LEFT if flip else RIGHT
    V, R = ORIGIN, d * adj * unit
    T = R + UP * opp * unit
    centre = (V + R + T) / 3
    g = VGroup()
    g.body = Polygon(V, R, T, stroke_width=0, fill_color=FILL, fill_opacity=0.45)
    g.adj = Line(V, R, color=FG, stroke_width=5)
    g.opp = Line(R, T, color=FG, stroke_width=5)
    g.hyp = Line(V, T, color=FG, stroke_width=5)
    s = 0.24
    g.ra = VMobject(color=FG, stroke_width=3).set_points_as_corners([R - d * s, R - d * s + UP * s, R + UP * s])
    g.arc = Angle(*((g.hyp, g.adj) if flip else (g.adj, g.hyp)), radius=0.6, color=ACCENT, stroke_width=4)
    t = np.arctan2(opp, adj)
    g.larc = MathTex(angle, font_size=font_size, color=ACCENT)
    bis = np.array([np.cos(t / 2) * (-1 if flip else 1), np.sin(t / 2), 0.0])
    g.larc.move_to(bis * (0.78 + 0.5 * max(g.larc.width, g.larc.height)))
    g.ladj, g.lopp, g.lhyp = (
        outside(MathTex(s_, font_size=font_size), p, q, centre) if s_ else VGroup()
        for s_, p, q in zip(labels, (V, R, V), (R, T, T))
    )
    g.add(g.body, g.adj, g.opp, g.hyp, g.ra, g.arc, g.larc, g.ladj, g.lopp, g.lhyp)
    return g


# --- the unit circle -------------------------------------------------------------------------------


def unit_axes(centre) -> tuple[Axes, Circle]:
    """Axes from −1,3 to 1,3 with one unit = 2 scene units, and the unit circle on them. No axis numbers:
    the circle passes through ±1."""
    axes = Axes(x_range=[-1.3, 1.3, 1], y_range=[-1.3, 1.3, 1], x_length=5.2, y_length=5.2,
                axis_config={"color": AXIS, "include_ticks": False}).move_to(centre)
    circle = Circle(radius=2.0, color=MUTED, stroke_width=3).move_to(axes.c2p(0, 0))
    return axes, circle


def circle_triangle(axes: Axes, deg: float, font_size: float = 34) -> VGroup:
    """O, the foot F = (cos v, 0) and P = (cos v, sin v): legs cos v and sin v, hypotenuse the radius 1."""
    t = deg * DEGREES
    O, F, P = axes.c2p(0, 0), axes.c2p(np.cos(t), 0), axes.c2p(np.cos(t), np.sin(t))
    centre = (O + F + P) / 3
    toward = LEFT if np.cos(t) > 0 else RIGHT  # from the foot towards O
    g = VGroup(Polygon(O, F, P, stroke_width=0, fill_color=FILL, fill_opacity=0.5))
    g.add(Line(O, F, color=FG, stroke_width=6), Line(F, P, color=ACCENT, stroke_width=6),
          Line(O, P, color=FG, stroke_width=4))
    if abs(np.cos(t)) > 0.15:
        s = 0.2
        g.add(VMobject(color=FG, stroke_width=3).set_points_as_corners([F + toward * s, F + toward * s + UP * s,
                                                                         F + UP * s]))
    g.add(Angle(Line(O, O + RIGHT), Line(O, P), radius=0.45, color=ACCENT, stroke_width=4))
    g.add(MathTex("v", font_size=font_size, color=ACCENT).move_to(O + 0.75 * np.array([np.cos(t / 2), np.sin(t / 2), 0])))
    g.add(MathTex(r"\cos v", font_size=font_size).next_to(Line(O, F), DOWN, 0.15))
    g.add(MathTex(r"\sin v", font_size=font_size, color=ACCENT).next_to(Line(F, P), -toward, 0.15))
    g.add(outside(MathTex("1", font_size=font_size), O, P, centre))
    g.add(Dot(P, radius=0.09, color=ACCENT), MathTex("P", font_size=font_size).move_to(P + normalize(P - O) * 0.35))
    return g


class TrigonometriskIdentitet(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.cos_from_sin()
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

    def steps(self, lines, top: float, left: float, font_size: float = 44, width: float = 7.0) -> VGroup:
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

    # --- intro: a 3-4-5 triangle whose squares add up to 1, then the agenda ---------------------------

    def intro(self):
        t = right_tri(4, 3, unit=0.85, font_size=44).shift(LEFT * 6.1 + UP * 0.2)
        calc1 = MathTex(r"\sin v = \frac{3}{5}", r"\qquad \cos v = \frac{4}{5}", font_size=44)
        calc2 = MathTex(r"\left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2", r"= \frac{9}{25} + \frac{16}{25}",
                        r"= 1", font_size=42)
        fit(calc2, 6.2)
        calc1.next_to(t, DOWN, 0.55).set_x(-6.1, LEFT)
        calc2.next_to(calc1, DOWN, 0.4).set_x(-6.1, LEFT)
        one_box = SurroundingRectangle(calc2[2], color=ACCENT, buff=0.12, corner_radius=0.06)

        title = fit(VGroup(Text("Den trigonometriske", font_size=56, weight=BOLD),
                           Text("identiteten", font_size=56, weight=BOLD)).arrange(DOWN, buff=0.2), 6.2)
        sub = Text("Matematikk 1T · Trigonometri", font_size=26, color=MUTED)
        formula = MathTex(RULE, font_size=48)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.7 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(t, right, brand)

        with self.voiceover(
            f"Her er en rettvinklet trekant med sidene tre, fire og fem. {mark('sin')}Sinus v er motstående katet "
            f"delt på hypotenusen, altså tre femtedeler. {mark('cos')}Cosinus v er hosliggende katet delt på "
            f"hypotenusen, fire femtedeler. {mark('sq')}Kvadrer begge, og legg dem sammen. Ni tjuefemtedeler pluss "
            f"seksten tjuefemtedeler {mark('one')}er nøyaktig én. {mark('f')}Det er ikke tilfeldig. Det gjelder for "
            "alle vinkler, og det heter den trigonometriske identiteten."
        ):
            self.play(Indicate(VGroup(t.adj, t.opp, t.hyp, t.ladj, t.lopp, t.lhyp), color=FG, scale_factor=1.03),
                      run_time=1.2)
            self.wait_until_bookmark("sin")
            self.play(Indicate(VGroup(t.opp, t.lopp), color=ACCENT), Indicate(VGroup(t.hyp, t.lhyp), color=ACCENT),
                      Write(calc1[0]), run_time=1.4)
            self.wait_until_bookmark("cos")
            self.play(Indicate(VGroup(t.adj, t.ladj), color=ACCENT), Indicate(VGroup(t.hyp, t.lhyp), color=ACCENT),
                      Write(calc1[1]), run_time=1.4)
            self.wait_until_bookmark("sq")
            self.play(Write(calc2[0]), run_time=1.2)
            self.play(Write(calc2[1]), run_time=1.2)
            self.wait_until_bookmark("one")
            self.play(Write(calc2[2]), Create(one_box))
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
            f"I denne videoen ser vi først {mark('r1')}hva identiteten sier, og hvorfor den gjelder. {mark('r2')}Så "
            f"bruker vi den til å finne cosinus når du kjenner sinus. {mark('r3')}Vi tar de vanligste feilene, "
            f"{mark('r4')}løser en ekte eksamensoppgave, {mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(t, calc1, calc2, one_box, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier identiteten: the rule, the short form, and Pythagoras in the unit circle -----------

    def what_it_is(self):
        self.section(1)
        f = MathTex(RULE, font_size=72).shift(UP * 1.2)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.3)
        all_v = Text("for alle vinkler v", font_size=30, color=ACCENT).next_to(box, DOWN, 0.35)
        short = MathTex(r"\sin^2 v + \cos^2 v = 1", font_size=52, color=MUTED).shift(DOWN * 1.3)
        mean = MathTex(r"\sin^2 v = (\sin v)^2", font_size=44, color=MUTED).next_to(short, DOWN, 0.5)
        with self.voiceover(
            "Identiteten sier at sinus i andre til v, pluss cosinus i andre til v, er lik én. "
            f"{mark('all')}Det gjelder for alle vinkler, ikke bare for trekanten vi så på. {mark('short')}Du ser den "
            f"ofte skrevet kortere, med to-tallet rett etter sin og cos. {mark('mean')}Det betyr det samme: du "
            "regner ut sinus til v først, og så kvadrerer du svaret."
        ):
            self.play(FadeIn(box), Write(f), run_time=1.8)
            self.wait_until_bookmark("all")
            self.play(FadeIn(all_v, shift=UP * 0.15))
            self.wait_until_bookmark("short")
            self.play(Write(short), run_time=1.4)
            self.wait_until_bookmark("mean")
            self.play(Write(mean), run_time=1.2)
        self.clear()

        self.heading(1)
        axes, circle = unit_axes(LEFT * 3.4 + DOWN * 0.5)
        angle = ValueTracker(V345)
        first = circle_triangle(axes, V345)
        moving = always_redraw(lambda: circle_triangle(axes, angle.get_value()))
        x0 = 0.7
        p_line = MathTex(r"P = (\cos v,\ \sin v)", font_size=44).set_y(2.0).set_x(x0, LEFT)
        pyth = MathTex(r"(\sin v)^2 + (\cos v)^2 = 1^2", font_size=44).next_to(p_line, DOWN, 0.5, LEFT)
        rule = MathTex(RULE, font_size=44).move_to(pyth, aligned_edge=LEFT)
        rule_box = SurroundingRectangle(rule, color=ACCENT, buff=0.15, corner_radius=0.06)
        with self.voiceover(
            f"Hvorfor blir det alltid én? {mark('circle')}Se på enhetssirkelen. Den har sentrum i origo og radius én. "
            f"{mark('p')}Punktet P på sirkelen har koordinatene cosinus v og sinus v. {mark('legs')}Trekk en strek "
            "rett ned fra P til x-aksen. Da får du en rettvinklet trekant, der katetene er cosinus v og sinus v, "
            f"{mark('hyp')}og hypotenusen er radien, én. {mark('pyth')}Pytagoras gir: sinus i andre pluss cosinus i "
            f"andre er lik én i andre. {mark('one')}Og én i andre er én."
        ):
            self.wait_until_bookmark("circle")
            self.play(Create(axes), Create(circle), run_time=1.5)
            self.wait_until_bookmark("p")
            self.play(GrowFromCenter(first[10]), FadeIn(first[11]), Create(first[3]), Create(first[5]),
                      FadeIn(first[6]))
            self.play(Write(p_line))
            self.wait_until_bookmark("legs")
            self.play(FadeIn(first[0]), Create(first[1]), Create(first[2]), Create(first[4]), FadeIn(first[7]),
                      FadeIn(first[8]), run_time=1.5)
            self.wait_until_bookmark("hyp")
            self.play(FadeIn(first[9]), Indicate(first[3], color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("pyth")
            self.play(Write(pyth), run_time=1.6)
            self.wait_until_bookmark("one")
            self.play(ReplacementTransform(pyth, rule))
            self.play(Create(rule_box))
        self.remove(*first)  # its parts were animated one by one, so they sit in the scene on their own
        self.add(moving)  # the same picture, now following the angle

        rows = VGroup()
        values = (
            (r"\cos v =", lambda: np.cos(angle.get_value() * DEGREES), FG),
            (r"\sin v =", lambda: np.sin(angle.get_value() * DEGREES), ACCENT),
            (r"(\cos v)^2 =", lambda: np.cos(angle.get_value() * DEGREES) ** 2, FG),
            (r"(\sin v)^2 =", lambda: np.sin(angle.get_value() * DEGREES) ** 2, ACCENT),
        )
        for label, value, colour in values:
            lab = MathTex(label, font_size=40)
            num = Komma(value(), num_decimal_places=2, font_size=40, color=colour)
            row = VGroup(lab, num).arrange(RIGHT, buff=0.2)
            num.add_updater(lambda d, v=value, lab=lab: d.set_value(v()).next_to(lab, RIGHT, 0.2))
            rows.add(row)
        for row, (x, y) in zip(rows, ((x0, -0.3), (x0, -1.2), (3.6, -0.3), (3.6, -1.2))):
            row[0].set_y(y).set_x(x, LEFT)
            row[1].next_to(row[0], RIGHT, 0.2)
        always = Text("Summen er alltid 1", font_size=28, color=MUTED).set_y(-2.4).set_x(x0, LEFT)
        with self.voiceover(
            f"{mark('vals')}Med vinkelen fra trekanten vår er cosinus null komma åtte og sinus null komma seks. "
            f"{mark('sq')}I andre blir det null komma sekstifire og null komma trettiseks, til sammen én. "
            f"{mark('turn')}Drei punktet rundt. Katetene endrer lengde, men hypotenusen er alltid radien, én. "
            f"{mark('obtuse')}Ved hundre og tjue grader ligger P til venstre for y-aksen, så cosinus er negativ, minus "
            f"null komma fem. {mark('pos')}Men i andre blir den positiv, null komma tjuefem. {mark('sum')}Summen er "
            "fortsatt én. Derfor gjelder identiteten for alle vinkler."
        ):
            self.wait_until_bookmark("vals")
            self.play(FadeIn(rows[0]), FadeIn(rows[1]))
            self.wait_until_bookmark("sq")
            self.play(FadeIn(rows[2]), FadeIn(rows[3]))
            self.wait_until_bookmark("turn")
            self.play(angle.animate.set_value(75), run_time=2.5)
            self.wait_until_bookmark("obtuse")
            self.play(angle.animate.set_value(120), run_time=2.5)
            self.play(Indicate(rows[0], color=ACCENT), run_time=1)
            self.wait_until_bookmark("pos")
            self.play(Indicate(rows[2], color=ACCENT), run_time=1)
            self.wait_until_bookmark("sum")
            self.play(FadeIn(always), Indicate(rule, color=ACCENT, scale_factor=1.1), run_time=1.2)
        moving.clear_updaters()
        for row in rows:
            row[1].clear_updaters()
        self.clear()

    # --- 2 · finn cosinus fra sinus, and the other way round --------------------------------------------

    def cos_from_sin(self):
        self.section(2)
        task = VGroup(
            MarkupText("Vinkelen <i>v</i> er spiss, og", font_size=32), MathTex(r"\sin v = \frac{3}{5}.", font_size=46),
            Text("Finn", font_size=32), MathTex(r"\cos v.", font_size=46),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.25)
        t = right_tri(4, 3, unit=0.75, labels=(r"?", "3", "5"), font_size=40).shift(RIGHT * 2.9 + DOWN * 2.6)
        four = MathTex("4", font_size=40).move_to(t.ladj)
        with self.voiceover(
            "Identiteten er nyttig når du kjenner sinus til en vinkel og vil ha cosinus. "
            f"{mark('task')}Vinkelen v er spiss, og sinus v er tre femtedeler. Finn cosinus v."
        ):
            self.wait_until_bookmark("task")
            self.play(Write(task), run_time=2)

        stack = self.steps(
            [
                (r"(\cos v)^2 = 1 - (\sin v)^2",
                 "Trekk sinus i andre fra på begge sider. Da står cosinus i andre alene: én minus sinus i andre."),
                (r"(\cos v)^2 = 1 - \left(\frac{3}{5}\right)^2 = 1 - \frac{9}{25} = \frac{16}{25}",
                 "Sett inn tre femtedeler. Tre femtedeler i andre er ni tjuefemtedeler, og én minus ni "
                 "tjuefemtedeler er seksten tjuefemtedeler."),
                (r"\cos v = \pm\sqrt{\frac{16}{25}} = \pm\frac{4}{5}",
                 "Ta kvadratroten. Den gir pluss eller minus fire femtedeler."),
            ],
            top=task.get_bottom()[1] - 0.5, left=-6.4, width=7.6,
        )
        answer = VGroup(MathTex(r"\cos v = \frac{4}{5}", font_size=48),
                        Text("v er spiss, så cos v er positiv", font_size=26, color=MUTED)).arrange(RIGHT, buff=0.5)
        answer.next_to(stack, DOWN, 0.45, LEFT)
        box = SurroundingRectangle(answer[0], color=ACCENT, buff=0.15, corner_radius=0.06)
        with self.voiceover(
            f"{mark('ans')}Vinkelen er spiss, og da er cosinus positiv. Cosinus v er fire femtedeler. "
            f"{mark('tri')}Sjekk med en trekant: motstående katet tre og hypotenus fem. {mark('four')}Da må den siste "
            "kateten være fire. Det er trekanten fra starten."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer[0]), FadeIn(answer[1]))
            self.play(Create(box))
            self.wait_until_bookmark("tri")
            self.play(FadeIn(t, shift=UP * 0.2), run_time=1.2)
            self.wait_until_bookmark("four")
            self.play(Transform(t.ladj, four), Indicate(VGroup(t.adj), color=ACCENT), run_time=1.2)
        self.clear()

        self.heading(2)
        task2 = VGroup(
            Text("Omvendt:", font_size=32), MathTex(r"\cos 60^\circ = \frac{1}{2}.", font_size=46),
            Text("Finn", font_size=32), MathTex(r"\sin 60^\circ.", font_size=46),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=1.25)
        with self.voiceover(
            f"Det virker like godt andre veien. {mark('task')}Cosinus til seksti grader er en halv. Hva er sinus til "
            "seksti grader?"
        ):
            self.wait_until_bookmark("task")
            self.play(Write(task2), run_time=1.8)
        stack2 = self.steps(
            [
                (r"(\sin 60^\circ)^2 = 1 - \left(\frac{1}{2}\right)^2 = 1 - \frac{1}{4} = \frac{3}{4}",
                 "Sinus i andre er én minus en halv i andre. Det er én minus en fjerdedel, altså tre fjerdedeler."),
                (r"\sin 60^\circ = \sqrt{\frac{3}{4}} = \frac{\sqrt{3}}{2}",
                 "Sinus er positiv for alle vinkler mellom null og hundre og åtti grader, så her gjelder bare pluss. "
                 "Kvadratroten av tre fjerdedeler er kvadratroten av tre, delt på to."),
            ],
            top=task2.get_bottom()[1] - 0.6, left=-4.0, font_size=50, width=8.5,
        )
        box2 = SurroundingRectangle(stack2[-1], color=ACCENT, buff=0.18, corner_radius=0.08)
        tip = Text("Glemmer du en eksakt verdi, kan du finne den igjen slik", font_size=28, color=MUTED)
        tip.next_to(stack2, DOWN, 0.7).set_x(0)
        with self.voiceover(
            f"{mark('box')}Det er den eksakte verdien du skal kunne på del én. {mark('tip')}Glemmer du den, kan du "
            "finne den igjen med identiteten."
        ):
            self.wait_until_bookmark("box")
            self.play(Create(box2))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 3 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        axes, circle = unit_axes(LEFT * 3.7 + DOWN * 0.5)
        O = axes.c2p(0, 0)
        P1, P2 = axes.c2p(0.8, 0.6), axes.c2p(-0.8, 0.6)
        level = DashedLine(axes.c2p(-1.3, 0.6), axes.c2p(1.3, 0.6), color=AXIS, dash_length=0.1)
        level_label = MathTex(r"y = \frac{3}{5}", font_size=32, color=MUTED).next_to(level, RIGHT, 0.15)
        dots = VGroup(Dot(P1, radius=0.1, color=MUTED), Dot(P2, radius=0.1, color=ACCENT))
        drops = VGroup(DashedLine(P1, axes.c2p(0.8, 0), color=MUTED, dash_length=0.08),
                       DashedLine(P2, axes.c2p(-0.8, 0), color=ACCENT, dash_length=0.08))
        xs = VGroup(MathTex(r"\frac{4}{5}", font_size=32, color=MUTED).next_to(axes.c2p(0.8, 0), DOWN, 0.15),
                    MathTex(r"-\frac{4}{5}", font_size=32, color=ACCENT).next_to(axes.c2p(-0.8, 0), DOWN, 0.15))
        radius = Line(O, P2, color=ACCENT, stroke_width=4)
        arc = Angle(Line(O, O + RIGHT), radius, radius=0.45, color=ACCENT, stroke_width=4)
        half = np.radians(180 - V345) / 2
        v_label = MathTex("v", font_size=32, color=ACCENT).move_to(O + 0.72 * np.array([np.cos(half), np.sin(half), 0]))

        x0 = 1.2
        given = VGroup(MarkupText("<i>v</i> er stump, og", font_size=30), MathTex(r"\sin v = \frac{3}{5}", font_size=44))
        given.arrange(RIGHT, buff=0.25)
        sq = MathTex(r"(\cos v)^2 = 1 - \frac{9}{25} = \frac{16}{25}", font_size=44)
        wrong = MathTex(r"\cos v = \frac{4}{5}", font_size=48, color=RED)
        right = MathTex(r"\cos v = -\frac{4}{5}", font_size=48, color=GREEN)
        tip = Text("Stump vinkel: cos v er negativ", font_size=28, color=MUTED)
        col = VGroup(given, sq, wrong, right, tip).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        col.set_y(-0.3).set_x(x0, LEFT)
        with self.voiceover(
            f"Den første feilen er å glemme fortegnet. {mark('given')}Si at sinus v er tre femtedeler igjen, men nå "
            f"er v stump. {mark('sq')}Cosinus i andre blir seksten tjuefemtedeler, akkurat som før. {mark('wrong')}Da "
            "er det fristende å skrive at cosinus v er fire femtedeler."
        ):
            self.play(Create(axes), Create(circle), run_time=1.2)
            self.wait_until_bookmark("given")
            self.play(FadeIn(given, shift=RIGHT * 0.2))
            self.wait_until_bookmark("sq")
            self.play(Write(sq), run_time=1.6)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong))

        with self.voiceover(
            f"{mark('circle')}Men se på enhetssirkelen. To punkter har sinus tre femtedeler, ett til høyre for "
            f"y-aksen og ett til venstre. {mark('left')}Den stumpe vinkelen hører til punktet til venstre, der x er "
            f"negativ. {mark('right')}Så cosinus v er minus fire femtedeler. {mark('tip')}Kvadratroten gir pluss "
            "eller minus, og vinkelen bestemmer fortegnet."
        ):
            self.wait_until_bookmark("circle")
            self.play(Create(level), FadeIn(level_label), run_time=1)
            self.play(LaggedStart(*(GrowFromCenter(d) for d in dots), lag_ratio=0.4))
            self.remove(*dots)  # LaggedStart added the dots one by one, not their group
            self.add(dots)
            self.play(Create(drops[0]), FadeIn(xs[0]))
            self.wait_until_bookmark("left")
            self.play(Create(radius), Create(arc), FadeIn(v_label), run_time=1.2)
            self.play(Create(drops[1]), FadeIn(xs[1]), Indicate(dots[1], color=ACCENT, scale_factor=1.6))
            self.wait_until_bookmark("right")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.sum_mistake()
        self.notation_mistake()

    def sum_mistake(self):
        """The second mistake: sin v + cos v = 1, shown with the 3-4-5 numbers."""
        self.heading(3)
        wrong = MathTex(r"\sin v + \cos v = \frac{3}{5} + \frac{4}{5} = \frac{7}{5}", font_size=48, color=RED)
        right = MathTex(r"\left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{9}{25} + \frac{16}{25} = 1",
                        font_size=48, color=GREEN)
        tip = VGroup(MathTex(r"3 + 4 \neq 5", r"\qquad 3^2 + 4^2 = 5^2", font_size=44, color=MUTED),
                     Text("Det er kvadratene som blir 1", font_size=28, color=MUTED)).arrange(DOWN, buff=0.3)
        rows = VGroup(wrong, right, tip).arrange(DOWN, buff=0.8).shift(DOWN * 0.2)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            "Den andre feilen er å tro at sinus v pluss cosinus v er én. "
            f"{mark('wrong')}Prøv med trekanten fra starten: tre femtedeler pluss fire femtedeler er sju femtedeler. "
            f"Det er mer enn én. {mark('right')}Det er kvadratene som blir én: ni tjuefemtedeler pluss seksten "
            f"tjuefemtedeler. {mark('tip')}Det er som i Pytagoras. Tre pluss fire er ikke fem, {mark('sq')}men tre i "
            "andre pluss fire i andre er fem i andre."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.8)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.8)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip[0][0]))
            self.wait_until_bookmark("sq")
            self.play(FadeIn(tip[0][1]), FadeIn(tip[1]))
        self.clear()

    def notation_mistake(self):
        """The third mistake: squaring the angle instead of the sine value."""
        self.heading(3)
        wrong = VGroup(MathTex(r"\sin^2 30^\circ = \sin 900^\circ", font_size=48, color=RED),
                       Text("vinkelen i andre?", font_size=28, color=RED)).arrange(RIGHT, buff=0.5)
        right = MathTex(r"\sin^2 30^\circ = (\sin 30^\circ)^2 = \left(\frac{1}{2}\right)^2 = \frac{1}{4}",
                        font_size=48, color=GREEN)
        tip = VGroup(Text("Skriv gjerne", font_size=28, color=MUTED), MathTex(r"(\sin v)^2", font_size=40, color=MUTED),
                     Text("med parentes", font_size=28, color=MUTED)).arrange(RIGHT, buff=0.2)
        rows = VGroup(wrong, right, tip).arrange(DOWN, buff=0.9).shift(DOWN * 0.2)
        for row in rows:
            fit(row, config.frame_width - 1.5)
        with self.voiceover(
            f"Den tredje feilen gjelder skrivemåten. {mark('wrong')}Sinus i andre til tretti grader betyr ikke at du "
            "kvadrerer vinkelen. Tretti i andre er ni hundre, og sinus til ni hundre grader er noe helt annet. "
            f"{mark('right')}Du tar sinus først. Sinus til tretti grader er en halv, og en halv i andre er en "
            f"fjerdedel. {mark('tip')}Skriver du parentesen rundt sinus v, er det ingen tvil."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.6)
            self.play(Create(Cross(wrong[0], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.8)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        source = VGroup(
            Text("Eksamen 1T vår 2023 · Del 1 · Oppgave 1", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        text = VGroup(
            Text("En rettvinklet trekant har sidelengder", font_size=32),
            Text("8, 6 og 10. Se figuren til høyre.", font_size=32),
            Text("Vis at", font_size=32),
            MathTex(r"(\sin u)^2 + (\cos u)^2 = 1", font_size=44),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        text[2].shift(DOWN * 0.2)
        text[3].shift(RIGHT * 1.0 + DOWN * 0.2)
        fig = right_tri(6, 8, unit=0.3, labels=("6", "8", "10"), angle="u", flip=True, font_size=30)
        task = VGroup(text, fig).arrange(RIGHT, buff=1.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én av 1T-eksamen våren 2023. Del én er uten hjelpemidler. "
            f"{mark('task')}En rettvinklet trekant har sidelengder åtte, seks og ti. Se figuren til høyre. Vis at "
            "sinus u i andre pluss cosinus u i andre er lik én. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(text), FadeIn(fig), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(4)
        t = right_tri(6, 8, unit=0.5, labels=("6", "8", "10"), angle="u", flip=True, font_size=40)
        t.shift(LEFT * 2.4 + DOWN * 2.4)
        with self.voiceover(
            f"Start med figuren. {mark('u')}Vinkelen u ligger nede til høyre, mellom siden seks og hypotenusen ti. "
            f"{mark('opp')}Siden åtte står rett overfor u, så den er motstående katet. {mark('adj')}Seks ligger inntil "
            "u, så den er hosliggende katet."
        ):
            self.play(FadeIn(t, shift=UP * 0.2), run_time=1.2)
            self.wait_until_bookmark("u")
            self.play(Indicate(VGroup(t.arc, t.larc), color=ACCENT, scale_factor=1.4), run_time=1.2)
            self.wait_until_bookmark("opp")
            self.play(Indicate(VGroup(t.opp, t.lopp), color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("adj")
            self.play(Indicate(VGroup(t.adj, t.ladj), color=ACCENT), run_time=1.2)

        stack = self.steps(
            [
                (r"\sin u = \frac{8}{10} \qquad \cos u = \frac{6}{10}",
                 "Sinus u er åtte tideler, og cosinus u er seks tideler."),
                (r"(\sin u)^2 + (\cos u)^2 = \left(\frac{8}{10}\right)^2 + \left(\frac{6}{10}\right)^2",
                 "Sett inn i venstre side av identiteten: åtte tideler i andre, pluss seks tideler i andre."),
                (r"= \frac{64}{100} + \frac{36}{100} = \frac{100}{100} = 1",
                 "Det er sekstifire hundredeler pluss trettiseks hundredeler, som er hundre hundredeler. Altså én, og "
                 "det var det vi skulle vise."),
            ],
            top=2.3, left=-1.0, width=7.4,
        )
        box = SurroundingRectangle(stack[-1], color=ACCENT, buff=0.15, corner_radius=0.06)
        pyth = VGroup(MathTex(r"8^2 + 6^2 = 10^2", font_size=40, color=MUTED),
                      Text("Pytagoras", font_size=26, color=MUTED)).arrange(RIGHT, buff=0.4)
        pyth.next_to(box, DOWN, 0.6).set_x(-1.0, LEFT)
        with self.voiceover(
            f"{mark('box')}Legg merke til tellerne. {mark('pyth')}Åtte i andre pluss seks i andre er ti i andre. Det er "
            "Pytagoras for denne trekanten. Identiteten er bare Pytagoras, delt på hypotenusen i andre."
        ):
            self.wait_until_bookmark("box")
            self.play(Create(box))
            self.wait_until_bookmark("pyth")
            self.play(Write(pyth), run_time=1.4)
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        f = MathTex(RULE, font_size=68).shift(UP * 1.75)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Gjelder for alle vinkler v", font_size=28),
            Text("2. Kommer fra Pytagoras i enhetssirkelen", font_size=28),
            Text("3. Kjenner du sin v, finner du cos v, og omvendt", font_size=28),
            Text("4. Ta kvadratroten til slutt: stump vinkel gir negativ cos v", font_size=28),
            Text("5. Det er kvadratene som blir 1, ikke sin v + cos v", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.5)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1.0)
        with self.voiceover(
            f"Kort oppsummert: {mark('r1')}Sinus i andre pluss cosinus i andre er én, for alle vinkler. "
            f"{mark('r2')}Det er Pytagoras i enhetssirkelen, der hypotenusen er radien, én. {mark('r3')}Kjenner du "
            f"sinus, finner du cosinus, og omvendt. {mark('r4')}Ta kvadratroten til slutt, og husk at cosinus er "
            f"negativ når vinkelen er stump. {mark('r5')}Og det er kvadratene som blir én, ikke sinus pluss cosinus. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            for i, row in enumerate(recap, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
