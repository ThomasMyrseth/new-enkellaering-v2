"""Skalarprodukt og vinkel · Matematikk R1 · Vektorer i planet · Skalarprodukt.

Content: server/knowledge_base/r1/vektorer/skalarprodukt.md, rule «Skalarprodukt og vinkel».
Exam task: Eksamen R1 vår 2026 (REA3056, LK20), del 1, oppgave 7a, Utdanningsdirektoratet, PDF page 15
(bokmål).
The solutions are our own. Every number on screen was checked with sympy: [2, 1] · [1, 3] = 5, lengths √5 and
√10, √5 · √10 = √50 = 5√2, cos v = 1/√2 = √2/2 and v = 45°; 3 · 4 · cos 120° = −6; in the triangle
A(1, 1), B(3, 2), C(2, 4), AB = [2, 1] and AC = [1, 3] give 45°, while BA = [−2, −1] gives BA · AC = −5,
cos v = −1/√2 and 135° = 180° − 45°; arccos(−1/√2) = 135°; the exam's A(1, −3), B(4, 1), C(−2, a) give
AB = [3, 4], AC = [−3, a + 3], AB · AC = −9 + 4a + 12 = 4a + 3 and a = −3/4 (then AB · AC = 0).

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/r1/skalarprodukt/skalarprodukt_og_vinkel.py SkalarproduktOgVinkel
With voice:            uv run manim -ql scenes/r1/skalarprodukt/skalarprodukt_og_vinkel.py SkalarproduktOgVinkel
Final:                 uv run manim -qh scenes/r1/skalarprodukt/skalarprodukt_og_vinkel.py SkalarproduktOgVinkel
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, FONT, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it, split so the parts can be marked: 0 skalarproduktet, 2 lengdene, 3 cos v.
RULE = [r"\vec{u} \cdot \vec{v}", "=", r"|\vec{u}|\,|\vec{v}|", r"\cos v"]
DOT, LENGTHS, COS = 0, 2, 3
SOLVED = r"\cos v = \frac{\vec{u} \cdot \vec{v}}{|\vec{u}|\,|\vec{v}|}"
TITLE = "Hvordan finner du vinkelen mellom to vektorer? | R1 matematikk"
TOPIC_URL = "enkellaering.no/pensum/r1/vektorer/skalarprodukt"
AGENDA = [
    "Hva sier formelen?",
    "Finn vinkelen",
    "Fortegnet avslører vinkelen",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
U, V = (2, 1), (1, 3)  # the worked example: 45°


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def plane(x_range, y_range, unit: float) -> NumberPlane:
    """A light grid with the same scale on both axes, so angles on screen are the real angles."""
    return NumberPlane(
        x_range=[*x_range, 1], y_range=[*y_range, 1],
        x_length=(x_range[1] - x_range[0]) * unit, y_length=(y_range[1] - y_range[0]) * unit,
        background_line_style={"stroke_color": LINE, "stroke_width": 2, "stroke_opacity": 1},
        axis_config={"stroke_color": AXIS, "stroke_width": 2},
    )


def arrow(start, end, color=FG) -> Arrow:
    return Arrow(start, end, buff=0, color=color, stroke_width=6, max_tip_length_to_length_ratio=0.18)


def sweep(o, p, q) -> tuple[float, float]:
    """Start angle of the ray o→p and the signed turn to the ray o→q, in (−π, π]: the angle between them."""
    a1 = angle_of_vector(p - o)
    turn = (angle_of_vector(q - o) - a1 + PI) % TAU - PI
    return a1, turn


def angle_mark(o, p, q, radius: float = 0.6, color=ACCENT) -> VMobject:
    """The angle at o between the rays to p and q: an arc, or a square corner when it is 90°."""
    a1, turn = sweep(o, p, q)
    if abs(abs(turn) - PI / 2) < 1e-3:
        d1, d2 = normalize(p - o) * radius * 0.6, normalize(q - o) * radius * 0.6
        return VMobject(color=color, stroke_width=4).set_points_as_corners([o + d1, o + d1 + d2, o + d2])
    return Arc(radius=radius, start_angle=a1, angle=turn, arc_center=o, color=color, stroke_width=4)


def angle_label(o, p, q, tex: str, radius: float = 0.6, font_size: float = 32, color=ACCENT) -> MathTex:
    a1, turn = sweep(o, p, q)
    label = MathTex(tex, font_size=font_size, color=color)
    r = radius + 0.15 + 0.5 * max(label.width, label.height)
    return label.move_to(o + r * np.array([np.cos(a1 + turn / 2), np.sin(a1 + turn / 2), 0.0]))


def degrees(o, p, q) -> float:
    return abs(sweep(o, p, q)[1]) / DEGREES


class SkalarproduktOgVinkel(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.sign()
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

    def example_picture(self, unit: float, label: str = "?") -> VGroup:
        """u = [2, 1] and v = [1, 3] from the origin, with the angle between them. Parts: .grid .u .v .arc .label"""
        g = VGroup()
        g.grid = plane((-0.5, 3.5), (-0.5, 3.5), unit)
        o, p, q = (g.grid.c2p(0, 0), g.grid.c2p(*U), g.grid.c2p(*V))
        g.u, g.v = arrow(o, p), arrow(o, q, color=ACCENT)
        g.lu = MathTex(r"\vec{u}", font_size=40).next_to(p, RIGHT, 0.15)
        g.lv = MathTex(r"\vec{v}", font_size=40, color=ACCENT).next_to(q, UP, 0.15)
        g.arc = angle_mark(o, p, q, radius=0.75)
        g.label = angle_label(o, p, q, label, radius=0.75, font_size=34)
        g.add(g.grid, g.arc, g.u, g.v, g.lu, g.lv, g.label)
        return g

    # --- intro: two vectors and an unknown angle, then the agenda ---------------------------

    def intro(self):
        pic = self.example_picture(1.15).move_to(LEFT * 3.7 + DOWN * 0.1)

        title = fit(Text("Skalarprodukt og vinkel", font_size=64, weight=BOLD), 6.4)
        sub = Text("Matematikk R1 · Vektorer", font_size=26, color=MUTED)
        rule = MathTex(*RULE, font_size=50)
        rule_card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                         fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(rule_card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(pic, right, brand)

        with self.voiceover(
            "Her er to vektorer, u og v, tegnet fra samme punkt. "
            f"{mark('ang')}Hvor stor er vinkelen mellom dem? "
            f"{mark('measure')}Du kan måle med vinkelmåler, men da får du bare et omtrentlig svar. "
            f"{mark('rule')}Med skalarproduktet regner du ut vinkelen nøyaktig, bare fra koordinatene."
        ):
            self.play(Indicate(VGroup(pic.u, pic.lu), color=FG, scale_factor=1.05),
                      Indicate(VGroup(pic.v, pic.lv), color=ACCENT, scale_factor=1.05), run_time=1.2)
            self.wait_until_bookmark("ang")
            self.play(Indicate(VGroup(pic.arc, pic.label), color=ACCENT, scale_factor=1.4), run_time=1.2)
            self.wait_until_bookmark("rule")
            self.play(Circumscribe(rule_card, color=ACCENT, fade_out=True), run_time=1.5)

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
            f"I denne videoen ser vi først {mark('r1')}hva formelen sier. {mark('r2')}Så finner vi vinkelen mellom "
            f"disse to vektorene, steg for steg, {mark('r3')}og ser hva fortegnet til skalarproduktet forteller. "
            f"{mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte eksamensoppgave, "
            f"{mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(pic, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva sier formelen ---------------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        rule = MathTex(*RULE, font_size=80).move_to(UP * 1.7)
        labels = VGroup()
        for i, text, color in ((DOT, "skalarproduktet:\net tall", FG), (LENGTHS, "lengdene", FG),
                               (COS, "cosinus til\nvinkelen", ACCENT)):
            brace = Brace(rule[i], DOWN, buff=0.2, color=MUTED if color == FG else ACCENT)
            t = Text(text, font_size=26, color=MUTED if color == FG else ACCENT, line_spacing=0.8)
            labels.add(VGroup(brace, t.next_to(brace, DOWN, 0.15)))
        o = LEFT * 1.6 + DOWN * 2.9
        p, q = o + RIGHT * 3.2, o + rotate_vector(RIGHT * 2.4, 50 * DEGREES)
        pic = VGroup(arrow(o, p), arrow(o, q, color=ACCENT), angle_mark(o, p, q, radius=0.7),
                     angle_label(o, p, q, "v", radius=0.7, font_size=40),
                     MathTex(r"\vec{u}", font_size=40).next_to(p, RIGHT, 0.15),
                     MathTex(r"\vec{v}", font_size=40, color=ACCENT).next_to(q, UP, 0.15),
                     Dot(o, radius=0.07))
        start = Text("samme startpunkt", font_size=24, color=MUTED).next_to(o, LEFT, 0.25)
        bounds = MathTex(r"0^\circ \leq v \leq 180^\circ", font_size=44, color=ACCENT).next_to(pic, RIGHT, 0.9)
        with self.voiceover(
            "Her er formelen. "
            f"{mark('f')}Skalarproduktet av vektor u og vektor v er lik lengden av u, ganger lengden av v, ganger "
            f"cosinus til vinkelen v. {mark('dot')}Til venstre står skalarproduktet. Det er et tall, ikke en vektor. "
            f"{mark('len')}Så kommer lengdene av de to vektorene, {mark('cos')}og til slutt cosinus til vinkelen "
            f"mellom dem. {mark('pic')}Vinkelen v måler du når begge vektorene starter i samme punkt. "
            f"{mark('range')}Den ligger alltid mellom null og hundreogåtti grader."
        ):
            self.wait_until_bookmark("f")
            self.play(Write(rule), run_time=2.5)
            for key, lab in zip(("dot", "len", "cos"), labels):
                self.wait_until_bookmark(key)
                self.play(GrowFromCenter(lab[0]), FadeIn(lab[1], shift=UP * 0.1), run_time=0.6)
            self.wait_until_bookmark("pic")
            self.play(FadeIn(pic), FadeIn(start), run_time=1.2)
            self.wait_until_bookmark("range")
            self.play(Write(bounds))
        self.clear()

        self.heading(1)
        small = MathTex(*RULE, font_size=52).to_edge(UP, buff=1.2)
        fw_head = Text("Kjenner du lengdene og vinkelen:", font_size=28, color=MUTED)
        fw = MathTex(r"|\vec{u}| = 3, \quad |\vec{v}| = 4, \quad v = 120^\circ", font_size=40)
        fw2 = MathTex(r"\vec{u} \cdot \vec{v} = 3 \cdot 4 \cdot \cos 120^\circ", r"= 3 \cdot 4 \cdot \left(-\frac{1}{2}\right)",
                      r"= -6", font_size=40)
        bw_head = Text("Kjenner du koordinatene: finn vinkelen", font_size=28, color=ACCENT)
        bw = MathTex(SOLVED, font_size=48)
        bw_box = SurroundingRectangle(bw, color=ACCENT, buff=0.25, corner_radius=0.08)
        VGroup(
            VGroup(fw_head, fw, fw2).arrange(DOWN, aligned_edge=LEFT, buff=0.3),
            VGroup(bw_head, VGroup(bw_box, bw)).arrange(DOWN, aligned_edge=LEFT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).next_to(small, DOWN, 0.45)
        with self.voiceover(
            f"Formelen virker begge veier. {mark('fw')}Kjenner du lengdene og vinkelen, får du skalarproduktet. "
            f"Er lengdene tre og fire, og vinkelen hundreogtjue grader, {mark('fw2')}blir skalarproduktet tre ganger "
            f"fire ganger cosinus til hundreogtjue grader. {mark('half')}Cosinus til hundreogtjue grader er minus en "
            f"halv, {mark('six')}så svaret er minus seks. "
            f"{mark('bw')}Men oftest bruker du formelen baklengs, til å finne vinkelen. Del begge sider på lengdene. "
            f"{mark('bw2')}Da er cosinus til v lik skalarproduktet delt på lengdene ganget sammen."
        ):
            self.play(FadeIn(small))
            self.wait_until_bookmark("fw")
            self.play(FadeIn(fw_head), Write(fw))
            for key, part in zip(("fw2", "half", "six"), fw2):
                self.wait_until_bookmark(key)
                self.play(Write(part), run_time=1.2)
            self.wait_until_bookmark("bw")
            self.play(FadeIn(bw_head))
            self.wait_until_bookmark("bw2")
            self.play(TransformFromCopy(small, bw), run_time=1.5)
            self.play(Create(bw_box))
        self.clear()

    # --- 2 · finn vinkelen ----------------------------------------------------------------------

    def example(self):
        self.section(2)
        pic = self.example_picture(1.15).move_to(LEFT * 4.1 + DOWN * 0.5)
        given = MathTex(r"\vec{u} = [2, 1] \qquad \vec{v} = [1, 3]", font_size=40).next_to(pic, UP, 0.3)
        left = -1.2
        s1 = MathTex(r"\vec{u} \cdot \vec{v} = 2 \cdot 1 + 1 \cdot 3 = 5", font_size=42)
        s2 = MathTex(r"|\vec{u}| = \sqrt{2^2 + 1^2} = \sqrt{5}", font_size=42)
        s3 = MathTex(r"|\vec{v}| = \sqrt{1^2 + 3^2} = \sqrt{10}", font_size=42)
        s4 = MathTex(SOLVED, r"= \frac{5}{\sqrt{5} \cdot \sqrt{10}}", font_size=42)
        s5 = MathTex(r"= \frac{5}{\sqrt{50}}", r"= \frac{5}{5\sqrt{2}}", r"= \frac{1}{\sqrt{2}}", font_size=42)
        s6 = MathTex(r"v = 45^\circ", font_size=46)
        stack = VGroup(s1, s2, s3, s4, s5, s6).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        s5.align_to(s4[1], LEFT)
        stack.set_y(2.6, UP).set_x(left, LEFT)
        fit(stack, 7.9 - 0.4)
        box = SurroundingRectangle(s6, color=ACCENT, buff=0.18, corner_radius=0.08)
        with self.voiceover(
            "La oss finne vinkelen mellom vektorene fra starten: u med koordinatene to og én, og v med "
            f"koordinatene én og tre. {mark('dot')}Først skalarproduktet. Du ganger x-koordinatene og "
            f"y-koordinatene hver for seg, og legger sammen: to ganger én pluss én ganger tre. Det er fem. "
            f"{mark('u')}Så lengdene. Lengden av u er kvadratroten av to i andre pluss én i andre, altså roten av fem. "
            f"{mark('v')}Lengden av v er kvadratroten av én i andre pluss tre i andre, altså roten av ti."
        ):
            self.play(FadeIn(pic), Write(given), run_time=1.2)
            for key, s in (("dot", s1), ("u", s2), ("v", s3)):
                self.wait_until_bookmark(key)
                self.play(Write(s), run_time=1.4)

        with self.voiceover(
            f"{mark('cos')}Nå setter vi inn i formelen. Cosinus til v er fem delt på roten av fem ganger roten av ti. "
            f"{mark('fifty')}Roten av fem ganger roten av ti er roten av femti, {mark('five')}og roten av femti er "
            f"fem ganger roten av to. {mark('one')}Femmerne forkorter seg, og cosinus til v blir én delt på roten av to."
        ):
            self.wait_until_bookmark("cos")
            self.play(Write(s4), run_time=2)
            for key, part in zip(("fifty", "five", "one"), s5):
                self.wait_until_bookmark(key)
                self.play(Write(part), run_time=1)

        o, p, q = pic.grid.c2p(0, 0), pic.grid.c2p(*U), pic.grid.c2p(*V)
        found = angle_label(o, p, q, r"45^\circ", radius=0.75, font_size=34)
        with self.voiceover(
            f"{mark('ans')}Hvilken vinkel har cosinus én delt på roten av to? Det er førtifem grader. "
            "Den verdien må du kunne utenat til del én, akkurat som at cosinus til seksti grader er en halv. "
            f"{mark('check')}Og ser du på tegningen, ser vinkelen ut som førtifem grader. Svaret er rimelig."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(s6), Create(box))
            self.wait_until_bookmark("check")
            self.play(Transform(pic.label, found), Indicate(pic.arc, color=ACCENT, scale_factor=1.3))
        self.wait(0.5)
        self.clear()

    # --- 3 · fortegnet ------------------------------------------------------------------------

    def sign(self):
        self.section(3)
        rule = MathTex(r"\vec{u} \cdot \vec{v}", "=", r"|\vec{u}|\,|\vec{v}|", r"\cos v", font_size=56)
        rule.move_to(RIGHT * 3.3 + UP * 2.3)
        brace = Brace(rule[2], DOWN, buff=0.15, color=MUTED)
        positive = Text("alltid positive", font_size=24, color=MUTED).next_to(brace, DOWN, 0.1)

        rows = VGroup(*(
            VGroup(MathTex(tex, font_size=44), Text(text, font_size=28)).arrange(RIGHT, buff=0.5)
            for tex, text in ((r"\vec{u} \cdot \vec{v} > 0", "spiss vinkel"),
                              (r"\vec{u} \cdot \vec{v} = 0", "rett vinkel"),
                              (r"\vec{u} \cdot \vec{v} < 0", "stump vinkel"))
        )).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        for r in rows:
            r[1].align_to(rows[0][1], LEFT)
        rows.next_to(positive, DOWN, 0.55).set_x(rule.get_x())
        cards = [SurroundingRectangle(r, color=ACCENT, buff=0.15, corner_radius=0.08, fill_color=FILL,
                                      fill_opacity=0.5) for r in rows]

        # The turning picture: u lies still, v turns about the common starting point.
        o = LEFT * 4.2 + DOWN * 1.0
        p = o + RIGHT * 3.4
        turn = ValueTracker(55)

        def tip():
            return o + rotate_vector(RIGHT * 2.6, turn.get_value() * DEGREES)

        u_arrow = arrow(o, p)
        u_label = MathTex(r"\vec{u}", font_size=40).next_to(p, DOWN, 0.15)
        v_arrow = always_redraw(lambda: arrow(o, tip(), color=ACCENT))
        v_label = always_redraw(lambda: MathTex(r"\vec{v}", font_size=40, color=ACCENT).move_to(
            o + rotate_vector(RIGHT * 3.0, turn.get_value() * DEGREES)))
        arc = always_redraw(lambda: angle_mark(o, p, tip(), radius=0.7))
        readout = always_redraw(lambda: angle_label(o, p, tip(), f"{round(turn.get_value())}^\\circ", radius=0.7))
        moving = VGroup(v_arrow, v_label, arc, readout)

        with self.voiceover(
            "Fortegnet til skalarproduktet sier noe om vinkelen, før du har regnet den ut. "
            f"{mark('why')}Lengdene er alltid positive. Derfor har skalarproduktet samme fortegn som cosinus til "
            f"vinkelen. {mark('acute')}Er vinkelen spiss, altså under nitti grader, er cosinus positiv, og "
            f"skalarproduktet er positivt. {mark('right')}Ved nitti grader er cosinus null, og skalarproduktet er "
            f"null. Da står vektorene vinkelrett på hverandre. {mark('obtuse')}Og er vinkelen stump, er cosinus "
            "negativ, og skalarproduktet er negativt."
        ):
            self.add(u_arrow, u_label, Dot(o, radius=0.07), moving)
            self.play(Write(rule), run_time=1.5)
            self.wait_until_bookmark("why")
            self.play(GrowFromCenter(brace), FadeIn(positive, shift=UP * 0.1))
            self.wait_until_bookmark("acute")
            self.add(cards[0], rows[0])
            self.play(FadeIn(cards[0]), FadeIn(rows[0], shift=LEFT * 0.2), turn.animate.set_value(35), run_time=1.5)
            self.wait_until_bookmark("right")
            self.add(rows[1])
            self.play(turn.animate.set_value(90), ReplacementTransform(cards[0], cards[1]),
                      FadeIn(rows[1], shift=LEFT * 0.2), run_time=1.8)
            self.wait_until_bookmark("obtuse")
            self.add(rows[2])
            self.play(turn.animate.set_value(135), ReplacementTransform(cards[1], cards[2]),
                      FadeIn(rows[2], shift=LEFT * 0.2), run_time=1.8)
        self.wait(0.5)

        checks = VGroup(*(
            VGroup(MathTex(tex, font_size=38), Text(text, font_size=26, color=MUTED)).arrange(RIGHT, buff=0.3)
            for tex, text in ((r"5 > 0 \;\Rightarrow\; 45^\circ", "spiss"), (r"-6 < 0 \;\Rightarrow\; 120^\circ", "stump"))
        )).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(rows, DOWN, 0.6).align_to(rows, LEFT)
        with self.voiceover(
            f"{mark('ex1')}Sjekk med tallene vi har sett. Skalarproduktet fem er positivt, og vinkelen var "
            f"førtifem grader, spiss. {mark('ex2')}Minus seks er negativt, og vinkelen var hundreogtjue grader, "
            "stump. Bruk fortegnet som en rask kontroll hver gang du har regnet ut en vinkel."
        ):
            self.wait_until_bookmark("ex1")
            self.play(FadeOut(cards[2]), FadeIn(checks[0], shift=UP * 0.1), turn.animate.set_value(45), run_time=1.5)
            self.wait_until_bookmark("ex2")
            self.play(FadeIn(checks[1], shift=UP * 0.1), turn.animate.set_value(120), run_time=1.5)
        self.wait(0.5)
        for m in moving:
            m.clear_updaters()
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        grid = plane((-1.5, 4), (-0.5, 4.5), 0.82).move_to(LEFT * 4.4 + DOWN * 0.75)
        A, B, C = grid.c2p(1, 1), grid.c2p(3, 2), grid.c2p(2, 4)
        body = Polygon(A, B, C, stroke_width=0, fill_color=FILL, fill_opacity=0.45)
        ab, ac = arrow(A, B), arrow(A, C)
        names = VGroup(
            MathTex("A(1, 1)", font_size=30, color=MUTED).next_to(A, DOWN + RIGHT * 0.4, 0.12),
            MathTex("B(3, 2)", font_size=30, color=MUTED).next_to(B, RIGHT, 0.12),
            MathTex("C(2, 4)", font_size=30, color=MUTED).next_to(C, UP, 0.12),
        )
        good_arc = angle_mark(A, B, C, radius=0.6)
        good_label = angle_label(A, B, C, r"45^\circ", radius=0.6, font_size=30)
        ba = arrow(B, A, color=RED)
        moved_end = A + (A - B)
        ba_moved = arrow(A, moved_end, color=RED)
        bad_arc = angle_mark(A, moved_end, C, radius=0.45, color=RED)
        bad_label = angle_label(A, moved_end, C, r"135^\circ", radius=0.45, font_size=30, color=RED)

        head = Text("Vinkelen ved A", font_size=30, color=MUTED)
        wrong = MathTex(r"\overrightarrow{BA} \cdot \overrightarrow{AC} = [-2, -1] \cdot [1, 3] = -5",
                        r"\;\Rightarrow\; 135^\circ", font_size=40, color=RED)
        right = MathTex(r"\overrightarrow{AB} \cdot \overrightarrow{AC} = [2, 1] \cdot [1, 3] = 5",
                        r"\;\Rightarrow\; 45^\circ", font_size=40, color=GREEN)
        tip = Text("Bruk vektorer som starter i A", font_size=28, color=MUTED)
        for m in (wrong, right):
            fit(m, 7.6)
        col = VGroup(head, wrong, right, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        col.move_to(RIGHT * 2.75 + DOWN * 0.3)
        with self.voiceover(
            "Den vanligste feilen er å bruke en vektor som ikke starter i riktig punkt. "
            f"{mark('tri')}Se på trekanten A-B-C. Vi skal finne vinkelen ved A. "
            f"{mark('wrong')}Mange regner med vektor B-A, fra B til A, sammen med vektor A-C. Skalarproduktet blir "
            f"minus fem, og vinkelen hundreogtrettifem grader. {mark('flip')}Men vektor B-A peker inn mot A, ikke ut "
            "fra A. Flytter du den så den starter i A, ser du at den peker feil vei. Da får du nabovinkelen, "
            "hundreogåtti grader minus den riktige."
        ):
            self.play(FadeIn(grid), FadeIn(body), FadeIn(names), FadeIn(head), run_time=1.2)
            self.wait_until_bookmark("tri")
            self.play(Indicate(names[0], color=ACCENT, scale_factor=1.3))
            self.wait_until_bookmark("wrong")
            self.play(GrowArrow(ba), GrowArrow(ac), Write(wrong), run_time=2)
            self.wait_until_bookmark("flip")
            self.play(TransformFromCopy(ba, ba_moved), run_time=1.5)
            self.play(Create(bad_arc), FadeIn(bad_label))
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))

        with self.voiceover(
            f"{mark('right')}Bruk vektorer som starter i A: A-B og A-C. Det er de samme vektorene som i eksemplet, "
            f"to, én og én, tre. Skalarproduktet er pluss fem, og vinkelen ved A er førtifem grader. "
            f"{mark('sum')}Hundreogtrettifem pluss førtifem er hundreogåtti. Den feile vinkelen er nabovinkelen."
        ):
            self.wait_until_bookmark("right")
            self.play(FadeOut(ba), GrowArrow(ab), Write(right), Create(good_arc), FadeIn(good_label), run_time=1.8)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("sum")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(4)
        wrong2 = MathTex(r"\cos v = -\frac{1}{\sqrt{2}}", r"\quad\Rightarrow\quad", r"v = -45^\circ",
                         font_size=56, color=RED)
        tip2 = MathTex(r"0^\circ \leq v \leq 180^\circ", font_size=44, color=MUTED)
        right2 = MathTex(r"\cos v = -\frac{1}{\sqrt{2}}", r"\quad\Rightarrow\quad", r"v = 180^\circ - 45^\circ = 135^\circ",
                         font_size=56, color=GREEN)
        VGroup(wrong2, tip2, right2).arrange(DOWN, buff=0.7).shift(DOWN * 0.2)
        fit(right2, config.frame_width - 1.5)
        with self.voiceover(
            "Den andre feilen kommer når skalarproduktet er negativt. "
            f"{mark('wrong')}Her er cosinus til v minus én delt på roten av to. Noen svarer minus førtifem grader. "
            f"{mark('tip')}Men vinkelen mellom to vektorer er aldri negativ. Den ligger alltid mellom null og "
            f"hundreogåtti grader. {mark('right')}Negativt skalarprodukt betyr stump vinkel. Riktig svar er "
            "hundreogåtti minus førtifem, altså hundreogtrettifem grader. Invers cosinus på kalkulatoren gir det samme."
        ):
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong2))
            self.play(Create(Cross(wrong2[2], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip2))
            self.wait_until_bookmark("right")
            self.play(Write(right2))
            self.play(Create(SurroundingRectangle(right2, color=GREEN, buff=0.15)))
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen R1 vår 2026 · Del 1 · Oppgave 7a", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # MarkupText, not Text with t2s: t2s shifts the baseline after the italic letters.
        task = VGroup(
            MarkupText("Gitt punktene <i>A</i>(1, −3), <i>B</i>(4, 1) og <i>C</i>(−2, <i>a</i>), der <i>a</i> ∈ ℝ.",
                       font=FONT, font_size=32, color=FG),
            MarkupText("a) Bestem <i>a</i> slik at vinkel <i>BAC</i> blir 90°.", font=FONT, font_size=32, color=FG),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én av R1-eksamen våren 2026. Del én er uten hjelpemidler. "
            f"{mark('task')}Gitt punktene A med koordinatene én og minus tre, B med koordinatene fire og én, og C med "
            "koordinatene minus to og a, der a er et reelt tall. Bestem a slik at vinkel B-A-C blir nitti grader. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(task), run_time=2.5)
        self.wait(1)
        self.clear()

        self.heading(5)
        grid = plane((-3, 5), (-4, 3), 0.68).move_to(LEFT * 4.2 + DOWN * 0.55)
        A, B = grid.c2p(1, -3), grid.c2p(4, 1)
        a = ValueTracker(2)

        def C():
            return grid.c2p(-2, a.get_value())

        track = DashedLine(grid.c2p(-2, -4), grid.c2p(-2, 3), color=AXIS, stroke_width=2)
        ab = arrow(A, B)
        a_name = MathTex("A(1, -3)", font_size=30, color=MUTED).next_to(A, DOWN, 0.12)
        b_name = MathTex("B(4, 1)", font_size=30, color=MUTED).next_to(B, UP, 0.12)
        ac = always_redraw(lambda: arrow(A, C(), color=ACCENT))
        c_dot = always_redraw(lambda: Dot(C(), radius=0.08, color=ACCENT))
        c_name = always_redraw(lambda: MathTex("C", font_size=32, color=ACCENT).next_to(C(), LEFT, 0.15))
        arc = always_redraw(lambda: angle_mark(A, B, C(), radius=0.55))
        readout = always_redraw(lambda: angle_label(A, B, C(), f"{round(degrees(A, B, C()))}^\\circ", radius=0.55,
                                                    font_size=30))
        moving = VGroup(ac, c_dot, c_name, arc, readout)

        left = -0.9
        s1 = MathTex(r"\overrightarrow{AB} = [4 - 1,\ 1 - (-3)] = [3, 4]", font_size=40)
        s2 = MathTex(r"\overrightarrow{AC} = [-2 - 1,\ a - (-3)] = [-3,\ a + 3]", font_size=40)
        s3 = MathTex(r"\overrightarrow{AB} \cdot \overrightarrow{AC} = |\overrightarrow{AB}|\,|\overrightarrow{AC}|"
                     r"\cos 90^\circ = 0", font_size=40)
        s4 = MathTex(r"3 \cdot (-3) + 4(a + 3) = 0", font_size=40)
        s5 = MathTex(r"-9 + 4a + 12 = 0", font_size=40)
        s6 = MathTex(r"4a = -3", r"\quad\Rightarrow\quad a = -\frac{3}{4}", font_size=40)
        for s in (s1, s2, s3, s4, s5, s6):
            fit(s, 6.6)
        stack = VGroup(s1, s2, s3, s4, s5, s6).arrange(DOWN, aligned_edge=LEFT, buff=0.36)
        stack.set_y(2.55, UP).set_x(left, LEFT)
        box = SurroundingRectangle(s6[1][1:], color=ACCENT, buff=0.15, corner_radius=0.08)

        with self.voiceover(
            f"Start med en skisse. {mark('pts')}Vinkel B-A-C er vinkelen ved A, så vi trenger vektorene som starter i "
            f"A: A-B og A-C. {mark('slide')}Punktet C ligger et sted på linja x lik minus to. Flytter du C opp og "
            "ned, endrer vinkelen ved A seg. Vi skal finne den verdien av a som gjør vinkelen rett."
        ):
            self.play(FadeIn(grid), Create(track), run_time=1)
            self.wait_until_bookmark("pts")
            self.play(FadeIn(a_name), FadeIn(b_name), GrowArrow(ab), FadeIn(moving), run_time=1.2)
            self.wait_until_bookmark("slide")
            self.play(a.animate.set_value(-2), run_time=2.5)
            self.play(a.animate.set_value(1), run_time=2)

        with self.voiceover(
            f"{mark('ab')}A-B er fire minus én og én minus minus tre. Det gir tre og fire. "
            f"{mark('ac')}A-C er minus to minus én og a minus minus tre. Det gir minus tre og a pluss tre. "
            f"{mark('zero')}Vinkelen skal være nitti grader, og cosinus til nitti grader er null. Da blir hele "
            "høyresiden i formelen null, så skalarproduktet må være null."
        ):
            for key, s in (("ab", s1), ("ac", s2), ("zero", s3)):
                self.wait_until_bookmark(key)
                self.play(Write(s), run_time=1.8)

        with self.voiceover(
            f"{mark('mult')}Gang koordinatene: tre ganger minus tre, pluss fire ganger a pluss tre, er lik null. "
            f"{mark('open')}Det gir minus ni pluss fire a pluss tolv er lik null. "
            f"{mark('solve')}Altså er fire a lik minus tre, {mark('ans')}og a er minus tre fjerdedeler."
        ):
            for key, s in (("mult", s4), ("open", s5), ("solve", s6[0]), ("ans", s6[1])):
                self.wait_until_bookmark(key)
                self.play(Write(s), run_time=1.4)
            self.play(Create(box))

        with self.voiceover(
            f"{mark('move')}Flytter vi C til minus to, minus tre fjerdedeler, står A-B og A-C vinkelrett på "
            "hverandre. Vinkelen ved A er nitti grader, akkurat som oppgaven krever."
        ):
            self.wait_until_bookmark("move")
            self.play(a.animate.set_value(-0.75), run_time=2)
        self.wait(0.5)
        for m in moving:
            m.clear_updaters()
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = MathTex(*RULE, font_size=60)
        solved = MathTex(SOLVED, font_size=52)
        pair = VGroup(rule, solved).arrange(RIGHT, buff=1.0).shift(UP * 1.6)
        fit(pair, config.frame_width - 1.6)
        box = SurroundingRectangle(pair, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Tegn begge vektorene fra samme punkt", font_size=28),
            Text("2. Regn ut skalarproduktet og lengdene", font_size=28),
            Text("3. Del skalarproduktet på lengdene, og finn v", font_size=28),
            Text("4. Negativt skalarprodukt gir stump vinkel, null gir rett vinkel", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.2)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: skalarproduktet er lik lengden av u ganger lengden av v ganger cosinus til vinkelen. "
            "Tegn begge vektorene fra samme punkt. Regn ut skalarproduktet og lengdene, del, og finn vinkelen. "
            "Fortegnet er en rask kontroll: negativt skalarprodukt gir stump vinkel, og null gir rett vinkel. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(pair))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
