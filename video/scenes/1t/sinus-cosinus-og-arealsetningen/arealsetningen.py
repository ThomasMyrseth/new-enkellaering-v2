"""Arealsetningen · Matematikk 1T · Trigonometri · Sinus-, cosinus- og arealsetningen.

Content: server/knowledge_base/1t/trigonometri/sinus-cosinus-og-arealsetningen.md, rule «Arealsetningen»,
and the key point «Begrunnelsen for arealsetningen» (the height h = b · sin A).
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 5b, Utdanningsdirektoratet, PDF page 15 (bokmål).
The solutions are our own. Every number was checked with sympy: sin A = h/b gives h = b · sin A and
c · h / 2 = ½ · b · c · sin A; b = 4, c = 7, A = 30° gives ½ · 4 · 7 = 14, 14 · ½ = 7 and h = 2 (7 · 2 / 2 = 7);
A = 90° gives h = 4 and T = 14, A = 150° gives sin 150° = sin 30° = ½, h = 2 and T = 7 (foot of the height
outside AB); backwards, 7 = ½ · b · 7 · sin 30° gives ½ · 7 · ½ = 7/4 and b = 7 · 4/7 = 4; the mistake
½ · 7 · 4 = 14; ½bc sin A = ½ac sin B = ½ab sin C on the example triangle; AB = 10, AC = 6, ∠A = 30°
gives ½ · 10 · 6 = 30, 30 · ½ = 15 and h = 3 (10 · 3 / 2 = 15).

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/sinus-cosinus-og-arealsetningen/arealsetningen.py Arealsetningen
With voice:            uv run manim -ql scenes/1t/sinus-cosinus-og-arealsetningen/arealsetningen.py Arealsetningen
Final:                 uv run manim -qh scenes/1t/sinus-cosinus-og-arealsetningen/arealsetningen.py Arealsetningen
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, FONT, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = ("T", "=", r"\frac{1}{2}", r"\cdot", "b", r"\cdot", "c", r"\cdot", r"\sin", "A")
SIDE_B, SIDE_C, ANGLE_A = 4, 6, 9  # parts of MathTex(*RULE)
TOPIC_URL = "enkellaering.no/pensum/1t/trigonometri/sinus-cosinus-og-arealsetningen"
AGENDA = [
    "Hva er arealsetningen?",
    "Regn ut arealet",
    "Finn en side",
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


def rule_tex(font_size: float) -> MathTex:
    """The rule, with the angle in the accent colour: it must be the angle between b and c."""
    f = MathTex(*RULE, font_size=font_size)
    f[ANGLE_A].set_color(ACCENT)
    return f


class Komma(DecimalNumber):
    """A DecimalNumber with a Norwegian decimal comma."""

    def __init__(self, number=0, **kwargs):
        super().__init__(number, group_with_commas=False, **kwargs)

    def _get_num_string(self, number):
        return super()._get_num_string(number).replace(".", ",")


def tri(b: float, c: float, angle: float, unit: float = 0.5, sides=(None, "b", "c"), arc_label=None,
        names=("A", "B", "C"), font_size: float = 36, height: bool = False, h_label=None) -> VGroup:
    """A triangle with `angle` (degrees) at its first corner, which sits at ORIGIN: side c runs right, side b up.

    sides: MathTex labels for (a, b, c). height: also draw the height from C down onto c (or onto its extension,
    for an obtuse angle). The parts are attributes: .a .b .c, .la .lb .lc, .arc, .larc, .names, .h, .lh, .ra,
    .ext and .small (the right triangle A, foot, C, whose hypotenuse is b). .pts holds A, B, C and the foot.
    """
    t = angle * DEGREES
    A, B = ORIGIN, RIGHT * c * unit
    C = b * unit * np.array([np.cos(t), np.sin(t), 0.0])
    F = np.array([C[0], 0.0, 0.0])  # the foot of the height
    centre = (A + B + C) / 3
    g = VGroup()
    g.pts = (A, B, C, F)
    g.body = Polygon(A, B, C, stroke_width=0, fill_color=FILL, fill_opacity=0.45)
    g.a = Line(B, C, color=AXIS, stroke_width=4)
    g.b = Line(A, C, color=FG, stroke_width=5)
    g.c = Line(A, B, color=FG, stroke_width=5)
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
        outside(MathTex(s, font_size=font_size, color=AXIS if i == 0 else FG), p, q) if s else VGroup()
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
    g.h, g.lh, g.ra, g.ext, g.small = VGroup(), VGroup(), VGroup(), VGroup(), VGroup()
    if height:
        away = RIGHT if F[0] >= 0 else LEFT  # the side of the height that faces away from A
        g.small = Polygon(A, F, C, stroke_width=0, fill_color=ACCENT, fill_opacity=0.25)
        g.h = DashedLine(C, F, color=ACCENT, stroke_width=5, dash_length=0.12)
        if F[0] < -0.05:  # obtuse: the height lands on c extended past A
            g.ext = DashedLine(F, A, color=AXIS, stroke_width=3, dash_length=0.1)
        if abs(F[0]) > 0.3:
            s = 0.2
            g.ra = VMobject(color=ACCENT, stroke_width=3).set_points_as_corners(
                [F - away * s, F - away * s + UP * s, F + UP * s])
        if h_label:
            g.lh = MathTex(h_label, font_size=font_size, color=ACCENT)
            g.lh.next_to((C + F) / 2, away, 0.15)
    g.add(g.body, g.small, g.ext, g.b, g.c, g.a, g.h, g.ra, g.arc, g.la, g.lb, g.lc, g.larc, g.lh, g.names)
    return g


class Arealsetningen(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.area()
        self.find_side()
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

    def steps(self, lines, top: float, left: float, font_size: float = 46, width: float = 6.6) -> VGroup:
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

    # --- intro: a triangle whose area you can't get the usual way, then the agenda -------------

    def intro(self):
        t = tri(4, 7, 30, unit=0.8, sides=(None, "4", "7"), arc_label=r"30^\circ", names=None, font_size=44)
        t.shift(LEFT * 6.2 + DOWN * 0.9)
        ask = MathTex(r"T = \,?", font_size=40).move_to(t.body.get_center_of_mass() + DOWN * 0.05)

        title = fit(Text("Arealsetningen", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Trigonometri", font_size=26, color=MUTED)
        formula = rule_tex(48)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(t, ask, right, brand)

        with self.voiceover(
            f"Du kjenner to sider i en trekant, fire og sju, {mark('ang')}og vinkelen mellom dem: tretti grader. "
            f"{mark('q')}Hvor stort er arealet? Grunnlinje ganger høyde delt på to går ikke rett fram, for du "
            f"kjenner ikke høyden. {mark('f')}Men arealsetningen gir deg arealet rett fra de to sidene og vinkelen."
        ):
            self.play(Indicate(VGroup(t.b, t.lb), color=FG, scale_factor=1.05),
                      Indicate(VGroup(t.c, t.lc), color=FG, scale_factor=1.05), run_time=1.2)
            self.wait_until_bookmark("ang")
            self.play(Indicate(VGroup(t.arc, t.larc), color=ACCENT), run_time=1)
            self.wait_until_bookmark("q")
            self.play(Indicate(ask, color=ACCENT, scale_factor=1.4), run_time=1.2)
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
            f"I denne videoen ser vi først {mark('r1')}hva arealsetningen sier, og hvor den kommer fra. "
            f"{mark('r2')}Så regner vi ut arealet, også når vinkelen er stump, {mark('r3')}og bruker setningen "
            f"baklengs for å finne en side. {mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(t, ask, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er det: the height is b · sin A ----------------------------------------------

    def what_it_is(self):
        self.section(1)
        origin = LEFT * 6.4 + DOWN * 1.4
        t = tri(4, 7, 30, unit=0.85, height=True, h_label="h").shift(origin)
        g_line = MathTex(r"T = \frac{g \cdot h}{2}", font_size=48).move_to(UP * 2.2).set_x(1.0, LEFT)
        with self.voiceover(
            f"Du kjenner allerede arealet av en trekant: {mark('g')}grunnlinje ganger høyde, delt på to. "
            f"{mark('c')}Her velger vi siden c som grunnlinje. {mark('h')}Høyden er den rette streken fra C og "
            f"ned på grunnlinjen. {mark('known')}Men høyden kjenner vi ikke. Vi kjenner bare sidene b og c, og "
            "vinkelen A mellom dem."
        ):
            self.play(FadeIn(t.body), Create(VGroup(t.a, t.b, t.c)), FadeIn(VGroup(t.lb, t.lc, t.names)),
                      Create(t.arc), run_time=1.5)
            self.wait_until_bookmark("g")
            self.play(Write(g_line))
            self.wait_until_bookmark("c")
            self.play(Indicate(VGroup(t.c, t.lc), color=ACCENT), run_time=1)
            self.wait_until_bookmark("h")
            self.play(Create(t.h), FadeIn(t.lh), Create(t.ra), run_time=1.2)
            self.wait_until_bookmark("known")
            self.play(Indicate(VGroup(t.b, t.lb), color=FG), Indicate(VGroup(t.c, t.lc), color=FG),
                      Indicate(t.arc, color=ACCENT, scale_factor=1.5), run_time=1.5)

        sin_line = MathTex(r"\sin A = \frac{h}{b}", font_size=48).next_to(g_line, DOWN, 0.45, LEFT)
        h_line = MathTex(r"h = b \cdot \sin A", font_size=48).next_to(sin_line, DOWN, 0.45, LEFT)
        h_box = SurroundingRectangle(h_line, color=ACCENT, buff=0.15, corner_radius=0.06)
        with self.voiceover(
            f"{mark('small')}Se på den lille trekanten mellom A og høyden. Den er rettvinklet, og b er hypotenusen. "
            f"{mark('sin')}Høyden står rett overfor vinkel A, så sinus A er h delt på b. "
            f"{mark('h')}Gang med b på begge sider, så får du høyden: h er b ganger sinus A."
        ):
            self.wait_until_bookmark("small")
            self.play(FadeIn(t.small), Indicate(VGroup(t.b, t.lb), color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("sin")
            self.play(Write(sin_line), Indicate(VGroup(t.h, t.lh), color=ACCENT), run_time=1.5)
            self.wait_until_bookmark("h")
            self.play(Write(h_line))
            self.play(Create(h_box))

        t_line = MathTex(r"T = \frac{c \cdot b \cdot \sin A}{2}", font_size=48).next_to(h_line, DOWN, 0.45, LEFT)
        rule = rule_tex(54)
        card = VGroup(SurroundingRectangle(rule, color=ACCENT, buff=0.25, corner_radius=0.1, fill_color=FILL,
                                           fill_opacity=0.35), rule).next_to(t, DOWN, 0.55).set_x(t.get_x())
        with self.voiceover(
            f"{mark('t')}Sett det inn for høyden i arealformelen. Grunnlinjen er c, og høyden er b ganger sinus A. "
            f"{mark('rule')}Det er arealsetningen: T er lik en halv ganger b ganger c ganger sinus A. "
            f"{mark('pair')}Legg merke til hva som hører sammen. b og c er de to sidene som møtes i A, "
            "og A er vinkelen mellom dem. To sider og vinkelen mellom: da har du arealet."
        ):
            self.wait_until_bookmark("t")
            self.play(Write(t_line), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(FadeIn(card, shift=UP * 0.2), run_time=1.2)
            self.wait_until_bookmark("pair")
            self.play(Indicate(VGroup(t.b, t.lb), color=FG), Indicate(VGroup(t.c, t.lc), color=FG),
                      Indicate(rule[SIDE_B], scale_factor=1.5), Indicate(rule[SIDE_C], scale_factor=1.5), run_time=1.2)
            self.play(Indicate(t.arc, color=ACCENT, scale_factor=1.5),
                      Indicate(rule[ANGLE_A], color=ACCENT, scale_factor=1.5), run_time=1.2)
        self.clear()

    # --- 2 · regn ut arealet: the example, then the angle grows past 90° ------------------------

    def area(self):
        self.section(2)
        origin = LEFT * 6.4 + DOWN * 0.9
        t = tri(4, 7, 30, unit=0.85, sides=(None, "b = 4", "c = 7"), arc_label=r"30^\circ", names=None,
                height=True, h_label="h = 2").shift(origin)
        f = MathTex(*RULE, font_size=40, color=MUTED).move_to(UP * 2.3).set_x(0.9, LEFT)
        with self.voiceover(
            f"Tilbake til trekanten fra starten. {mark('tri')}b er fire, c er sju, og vinkelen mellom dem er "
            f"tretti grader. {mark('f')}Så setter vi tallene inn i arealsetningen."
        ):
            self.play(FadeIn(VGroup(t.body, t.a, t.b, t.c, t.lb, t.lc, t.arc, t.larc), shift=UP * 0.2), run_time=1.2)
            self.wait_until_bookmark("tri")
            self.play(Indicate(VGroup(t.b, t.lb), color=FG), Indicate(VGroup(t.c, t.lc), color=FG),
                      Indicate(VGroup(t.arc, t.larc), color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f))

        stack = self.steps(
            [
                (r"T = \frac{1}{2} \cdot 4 \cdot 7 \cdot \sin 30^\circ",
                 "Fire går inn for b, sju for c, og tretti grader for A."),
                (r"T = 14 \cdot \frac{1}{2}",
                 "En halv ganger fire ganger sju er fjorten. Og sinus til tretti grader er en halv. Den bør du kunne "
                 "utenat, for på del én av eksamen har du ikke kalkulator."),
            ],
            top=f.get_bottom()[1] - 0.45, left=0.9,
        )
        answer = MathTex(r"T = 7", font_size=46).next_to(stack, DOWN, 0.4, LEFT)
        box = SurroundingRectangle(answer, color=ACCENT, buff=0.18, corner_radius=0.08)
        check = MathTex(r"h = 4 \cdot \sin 30^\circ = 2", r"\qquad \frac{7 \cdot 2}{2} = 7", font_size=38,
                        color=MUTED).next_to(box, DOWN, 0.55).set_x(0.9, LEFT)
        with self.voiceover(
            f"{mark('ans')}Fjorten ganger en halv er sju. Arealet er sju. "
            f"{mark('h')}Vil du sjekke? Høyden er b ganger sinus A, fire ganger en halv, altså to. "
            f"{mark('g')}Grunnlinje sju ganger høyde to, delt på to, er sju. Det stemmer."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer))
            self.play(Create(box))
            self.wait_until_bookmark("h")
            self.play(Create(t.h), Create(t.ra), FadeIn(t.lh), Write(check[0]), run_time=1.5)
            self.wait_until_bookmark("g")
            self.play(Write(check[1]))
        self.clear()

        self.obtuse()

    def obtuse(self):
        """The angle grows from 30° to 150°: the height (and the area) peaks at 90° and is back to 2 at 150°."""
        self.heading(2)
        origin = LEFT * 3.9 + DOWN * 1.7
        angle = ValueTracker(30)
        moving = always_redraw(
            lambda: tri(4, 7, angle.get_value(), unit=0.72, sides=(None, "4", "7"), arc_label="A", names=None,
                        height=True).shift(origin)
        )
        rows = VGroup()
        for label, value, places, unit_ in (("A =", lambda: angle.get_value(), 0, r"^\circ"),
                                             ("h =", lambda: 4 * np.sin(angle.get_value() * DEGREES), 1, None),
                                             ("T =", lambda: 14 * np.sin(angle.get_value() * DEGREES), 1, None)):
            lab = MathTex(label, font_size=44)
            num = Komma(value(), num_decimal_places=places, unit=unit_, font_size=44)
            row = VGroup(lab, num).arrange(RIGHT, buff=0.2)
            num.add_updater(lambda d, v=value, lab=lab: d.set_value(v()).next_to(lab, RIGHT, 0.2))
            rows.add(row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.0 + UP * 1.6).set_x(2.2, LEFT)
        rows[0][1].set_color(ACCENT)
        rows[1][1].set_color(ACCENT)
        with self.voiceover(
            f"Hva skjer hvis vinkelen er stump? {mark('grow')}La vinkel A vokse. Høyden blir større, og arealet "
            f"også. {mark('right')}Ved nitti grader står b rett opp. Da er høyden hele b, altså fire, og arealet er "
            "fjorten. Det er det største arealet sidene fire og sju kan gi, for sinus blir aldri større enn én."
        ):
            self.play(FadeIn(moving), FadeIn(rows))
            self.wait_until_bookmark("grow")
            self.play(angle.animate.set_value(70), run_time=2)
            self.wait_until_bookmark("right")
            self.play(angle.animate.set_value(90), run_time=1.2)
            self.play(Indicate(rows[2], color=ACCENT), run_time=1.2)

        same = MathTex(r"\sin 150^\circ = \sin 30^\circ = \frac{1}{2}", font_size=44)
        general = MathTex(r"\sin(180^\circ - A) = \sin A", font_size=40, color=MUTED)
        calc = MathTex(r"T = \frac{1}{2} \cdot 4 \cdot 7 \cdot \sin 150^\circ = 7", font_size=44)
        for m in (same, general, calc):
            fit(m, 4.5)
        lines = VGroup(same, general, calc).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        lines.next_to(rows, DOWN, 0.6, LEFT)
        box = SurroundingRectangle(calc, color=ACCENT, buff=0.15, corner_radius=0.06)
        with self.voiceover(
            f"{mark('obtuse')}Gjør vi vinkelen stump, synker høyden igjen. {mark('150')}Ved hundre og femti grader "
            "havner foten av høyden utenfor trekanten, på forlengelsen av grunnlinjen. Men høyden er to, akkurat "
            f"som ved tretti grader. {mark('sin')}Det er fordi sinus til hundre og femti er lik sinus til tretti, "
            f"en halv. {mark('gen')}Det gjelder alltid: sinus til hundre og åtti minus A er lik sinus A. "
            f"{mark('T')}Så arealsetningen virker også for stumpe vinkler, og arealet blir sju igjen."
        ):
            self.wait_until_bookmark("obtuse")
            self.play(angle.animate.set_value(120), run_time=1.8)
            self.wait_until_bookmark("150")
            self.play(angle.animate.set_value(150), run_time=1.4)
            self.wait_until_bookmark("sin")
            self.play(Write(same))
            self.wait_until_bookmark("gen")
            self.play(FadeIn(general, shift=UP * 0.1))
            self.wait_until_bookmark("T")
            self.play(Write(calc), run_time=1.5)
            self.play(Create(box))
        moving.clear_updaters()
        for row in rows:
            row[1].clear_updaters()
        self.clear()

    # --- 3 · finn en side --------------------------------------------------------------------

    def find_side(self):
        self.section(3)
        origin = LEFT * 6.4 + DOWN * 0.9
        t = tri(4, 7, 30, unit=0.85, sides=(None, r"b = \,?", "c = 7"), arc_label=r"30^\circ", names=None)
        t.shift(origin)
        area = MathTex("T = 7", font_size=36).move_to(t.body.get_center_of_mass() + DOWN * 0.05)
        known = Text("Kjent: arealet, én side og vinkelen", font_size=24, color=MUTED).next_to(t, DOWN, 0.5)
        known.set_x(t.get_x())
        with self.voiceover(
            "Arealsetningen virker også baklengs. Kjenner du arealet, den ene siden og vinkelen, kan du finne "
            f"den andre siden. {mark('tri')}Si at arealet er sju, c er sju, og vinkel A er tretti grader. "
            f"{mark('q')}Hvor lang er b?"
        ):
            self.play(FadeIn(t, shift=UP * 0.2), FadeIn(area), FadeIn(known), run_time=1.2)
            self.wait_until_bookmark("tri")
            self.play(Indicate(area, color=ACCENT), Indicate(VGroup(t.c, t.lc), color=FG),
                      Indicate(VGroup(t.arc, t.larc), color=ACCENT), run_time=1.5)
            self.wait_until_bookmark("q")
            self.play(Indicate(t.lb, color=ACCENT, scale_factor=1.4))

        stack = self.steps(
            [
                (r"7 = \frac{1}{2} \cdot b \cdot 7 \cdot \sin 30^\circ",
                 "Sett inn det du kjenner. Arealet sju står på venstre side, og b er den ukjente."),
                (r"7 = \frac{7}{4} \cdot b",
                 "En halv ganger sju ganger en halv er sju fjerdedeler. Så sju er lik sju fjerdedeler b."),
            ],
            top=2.3, left=0.9,
        )
        answer = MathTex(r"b = 7 \cdot \frac{4}{7} = 4", font_size=46).next_to(stack, DOWN, 0.4, LEFT)
        box = SurroundingRectangle(answer, color=ACCENT, buff=0.18, corner_radius=0.08)
        found = tri(4, 7, 30, unit=0.85, sides=(None, "b = 4", "c = 7"), arc_label=r"30^\circ", names=None)
        found.shift(origin)
        with self.voiceover(
            f"{mark('ans')}Gang med fire sjuendedeler på begge sider. Da er b lik fire. "
            f"{mark('same')}Det er trekanten vi startet med, bare regnet baklengs."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer))
            self.play(Create(box), Transform(t.lb, found.lb))
            self.wait_until_bookmark("same")
            self.play(Indicate(VGroup(t.b, t.lb), color=ACCENT))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        origin = LEFT * 6.4 + DOWN * 0.6
        t = tri(4, 7, 30, unit=0.85, sides=(None, "4", "7"), arc_label=r"30^\circ", names=None,
                height=True, h_label="2").shift(origin)
        wrong = MathTex(r"T = \frac{1}{2} \cdot 7 \cdot 4 = 14", font_size=46, color=RED)
        why = Text("4 er den skrå siden, ikke høyden", font_size=26, color=MUTED)
        right = MathTex(r"T = \frac{1}{2} \cdot 4 \cdot 7 \cdot \sin 30^\circ = 7", font_size=46, color=GREEN)
        tip = Text("Høyden er b · sin A, ikke b", font_size=28, color=MUTED)
        rows = VGroup(wrong, why, right, tip).arrange(DOWN, buff=0.55)
        for row in rows:
            fit(row, 6.4)
        rows.move_to(RIGHT * 3.4 + DOWN * 0.2)
        with self.voiceover(
            f"Den vanligste feilen er å glemme sinus. {mark('wrong')}Da regner du en halv ganger sju ganger fire, "
            f"og får fjorten. {mark('why')}Men da har du brukt den skrå siden som høyde. Høyden står rett ned på "
            f"grunnlinjen, og den er bare to. Fjorten får du bare når vinkelen er nitti grader. {mark('right')}Ta "
            "med sinus A: en halv ganger fire ganger sju ganger sinus tretti er sju. "
            f"{mark('tip')}Husk: høyden er b ganger sinus A, ikke b."
        ):
            self.play(FadeIn(VGroup(t.body, t.a, t.b, t.c, t.lb, t.lc, t.arc, t.larc)))
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.6)
            self.wait_until_bookmark("why")
            self.play(Indicate(VGroup(t.b, t.lb), color=RED), FadeIn(why))
            self.play(Create(t.h), Create(t.ra), FadeIn(t.lh))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right), run_time=1.8)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.wrong_angle()

    def wrong_angle(self):
        """The second mistake: an angle that is not between the two sides. Letters only, any triangle."""
        self.heading(4)
        t = tri(5, 7, 70, unit=0.72, sides=("a", "b", "c")).shift(LEFT * 6.0 + DOWN * 1.9)
        A, B, C, _ = (p + LEFT * 6.0 + DOWN * 1.9 for p in t.pts)
        arc_b = Angle(Line(B, C), Line(B, A), radius=0.55, color=GREEN, stroke_width=5)
        given = Text("Du kjenner a og c", font_size=28, color=MUTED)
        wrong = MathTex(r"T = \frac{1}{2} \cdot a \cdot c \cdot \sin A", font_size=46, color=RED)
        right = MathTex(r"T = \frac{1}{2} \cdot a \cdot c \cdot \sin B", font_size=46, color=GREEN)
        three = MathTex(r"T = \tfrac{1}{2}\,bc \sin A = \tfrac{1}{2}\,ac \sin B = \tfrac{1}{2}\,ab \sin C",
                        font_size=38)
        tip = Text("Bruk vinkelen der de to sidene møtes", font_size=28, color=MUTED)
        rows = VGroup(given, wrong, right, three, tip).arrange(DOWN, buff=0.45)
        for row in rows:
            fit(row, 6.2)
        rows.move_to(RIGHT * 3.6 + DOWN * 0.2)
        with self.voiceover(
            "Den andre feilen er å bruke en vinkel som ikke ligger mellom de to sidene. "
            f"{mark('given')}Si at du kjenner sidene a og c. {mark('wrong')}Da er det fristende å bruke vinkel A, "
            f"fordi formelen står med A. {mark('meet')}Men følg sidene: a og c møtes i hjørnet B, ikke i A. "
            f"{mark('right')}Så her er det vinkel B du trenger."
        ):
            self.play(FadeIn(t))
            self.wait_until_bookmark("given")
            self.play(FadeIn(given), Indicate(VGroup(t.a, t.la), color=ACCENT), Indicate(VGroup(t.c, t.lc), color=ACCENT),
                      run_time=1.2)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), Indicate(t.arc, color=RED, scale_factor=1.5), run_time=1.5)
            self.wait_until_bookmark("meet")
            self.play(ShowPassingFlash(t.a.copy().set_stroke(GREEN, width=10), time_width=0.6),
                      ShowPassingFlash(t.c.copy().set_stroke(GREEN, width=10), time_width=0.6), run_time=1.2)
            self.play(Create(arc_b), Indicate(t.names[1], color=GREEN, scale_factor=1.6))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(Write(right))
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))

        with self.voiceover(
            f"{mark('three')}Arealsetningen kan skrives med alle tre vinklene. Se på bokstavene: vinkelen er alltid "
            f"den bokstaven som sidene ikke har. {mark('tip')}Så finn hjørnet der de to sidene møtes, og bruk "
            "vinkelen der."
        ):
            self.wait_until_bookmark("three")
            self.play(Write(three), run_time=2)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 1 · Oppgave 5b", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # MarkupText, not Text with t2s: t2s shifts the baseline after the italic letters.
        task = VGroup(
            MarkupText("Gitt en trekant <i>ABC</i> der <i>AB</i> = 10, <i>AC</i> = 6 og ∠<i>A</i> = 30°",
                       font=FONT, font_size=32, color=FG),
            MarkupText("b) Bestem arealet av trekanten.", font=FONT, font_size=32, color=FG),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én av 1T-eksamen våren 2025. Del én er uten hjelpemidler. "
            f"{mark('task')}Gitt en trekant A-B-C der A-B er ti, A-C er seks og vinkel A er tretti grader. "
            "Bestem arealet av trekanten. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        origin = LEFT * 6.6 + DOWN * 1.2
        t = tri(6, 10, 30, unit=0.58, sides=(None, "6", "10"), arc_label=r"30^\circ", height=True,
                h_label="3").shift(origin)
        with self.voiceover(
            f"Start med en skisse. {mark('tri')}Sidene A-B og A-C møtes i A, og vinkelen mellom dem er tretti "
            "grader. To sider og vinkelen mellom: da er det arealsetningen."
        ):
            self.play(FadeIn(t.body), Create(VGroup(t.a, t.b, t.c)), FadeIn(VGroup(t.lb, t.lc, t.names)),
                      run_time=1.5)
            self.wait_until_bookmark("tri")
            self.play(Indicate(VGroup(t.b, t.lb), color=FG), Indicate(VGroup(t.c, t.lc), color=FG), run_time=1.2)
            self.play(Create(t.arc), FadeIn(t.larc))

        stack = self.steps(
            [
                (r"T = \frac{1}{2} \cdot AB \cdot AC \cdot \sin A",
                 "Med disse bokstavene er arealet en halv ganger A-B ganger A-C ganger sinus A."),
                (r"T = \frac{1}{2} \cdot 10 \cdot 6 \cdot \sin 30^\circ",
                 "Sett inn ti, seks og tretti grader."),
                (r"T = 30 \cdot \frac{1}{2} = 15",
                 "En halv ganger ti ganger seks er tretti. Sinus til tretti grader er en halv. Det viste du faktisk "
                 "i oppgave a. Tretti ganger en halv er femten."),
            ],
            top=2.3, left=0.6, font_size=44, width=6.4,
        )
        box = SurroundingRectangle(stack[-1], color=ACCENT, buff=0.18, corner_radius=0.08)
        check = MathTex(r"h = 6 \cdot \frac{1}{2} = 3", r"\qquad \frac{10 \cdot 3}{2} = 15", font_size=36,
                        color=MUTED).next_to(box, DOWN, 0.5).set_x(0.6, LEFT)
        with self.voiceover(
            f"{mark('ans')}Arealet er femten. {mark('h')}Du kan sjekke med høyden: den er seks ganger en halv, "
            f"altså tre. {mark('g')}Ti ganger tre delt på to er femten. Det stemmer."
        ):
            self.wait_until_bookmark("ans")
            self.play(Create(box))
            self.wait_until_bookmark("h")
            self.play(Create(t.h), Create(t.ra), FadeIn(t.lh), Write(check[0]), run_time=1.5)
            self.wait_until_bookmark("g")
            self.play(Write(check[1]))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        f = rule_tex(72).shift(UP * 1.6)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. To sider og vinkelen mellom dem gir arealet", font_size=28),
            Text("2. Det er g · h / 2, med høyden h = b · sin A", font_size=28),
            Text("3. Stump vinkel går fint: sin(180° − A) = sin A", font_size=28),
            Text("4. Kjenner du arealet, finner du en side baklengs", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1.0)
        with self.voiceover(
            f"Kort oppsummert: {mark('r1')}Arealsetningen gir arealet når du kjenner to sider og vinkelen mellom "
            f"dem. {mark('r2')}Den er bare grunnlinje ganger høyde delt på to, der høyden er b ganger sinus A. "
            f"{mark('r3')}Den virker også for stumpe vinkler, fordi sinus til hundre og åtti minus A er lik sinus A. "
            f"{mark('r4')}Og kjenner du arealet, kan du bruke den baklengs og finne en side. {mark('more')}Vil du "
            "øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger "
            "i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            for i, row in enumerate(recap, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
