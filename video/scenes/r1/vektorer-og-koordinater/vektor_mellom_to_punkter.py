"""Vektor mellom to punkter · Matematikk R1 · Vektorer i planet · Vektorer på koordinatform.

Content: server/knowledge_base/r1/vektorer/vektorer-og-koordinater.md, rule «Vektor mellom to punkter».
Exam task: Eksamen R1 vår 2025 (REA3056, LK20), del 1, oppgave 6a, Utdanningsdirektoratet, PDF page 13
(bokmål).
The solutions are our own. Every number on screen was checked with sympy: A(1, 1), B(5, 4) give
AB = [5 − 1, 4 − 1] = [4, 3] and |AB| = √(4² + 3²) = √25 = 5; A(−2, 1), B(3, −2) give
AB = [3 − (−2), −2 − 1] = [5, −3] (−(−2) = +2) and BA = [−2 − 3, 1 − (−2)] = [−5, 3] = −AB, and the
legs 5 right, 3 down end in B; start minus ende gives BA; the sign slip 3 − 2 = 1 gives [1, −3], which
ends in (−1, −2), not B; the exam's N(−1, 2), A(1, 1) give NA = [1 − (−1), 1 − 2] = [2, −1],
|NA| = √(2² + (−1)²) = √(4 + 1) = √5 (≈ 2,24), and AN = [−2, 1] with the same length √5.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/r1/vektorer-og-koordinater/vektor_mellom_to_punkter.py VektorMellomToPunkter
With voice:            uv run manim -ql scenes/r1/vektorer-og-koordinater/vektor_mellom_to_punkter.py VektorMellomToPunkter
Final:                 uv run manim -qh scenes/r1/vektorer-og-koordinater/vektor_mellom_to_punkter.py VektorMellomToPunkter
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, FONT, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

# The rule as the KB writes it, split so the end and start coordinates can be marked.
RULE = [r"\overrightarrow{AB}", "=", "[", "x_B", "-", "x_A", r",\;", "y_B", "-", "y_A", "]"]
ENDS, STARTS = (3, 7), (5, 9)
TITLE = "Hvordan finner du vektoren mellom to punkter? | R1 matematikk"
TOPIC_URL = "enkellaering.no/pensum/r1/vektorer/vektorer-og-koordinater"
AGENDA = [
    "Hva er vektoren fra A til B?",
    "Negative koordinater",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
P, Q = (1, 1), (5, 4)  # the first example: [4, 3], length 5
A, B = (-2, 1), (3, -2)  # negative coordinates, reused in the mistakes: [5, −3]
RIGHT_COL = -0.1  # left edge of the maths column, right of the grid


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def plane(x_range, y_range, unit: float) -> NumberPlane:
    """A light grid with the same scale on both axes, so one square is one unit both ways."""
    return NumberPlane(
        x_range=[*x_range, 1], y_range=[*y_range, 1],
        x_length=(x_range[1] - x_range[0]) * unit, y_length=(y_range[1] - y_range[0]) * unit,
        background_line_style={"stroke_color": LINE, "stroke_width": 2, "stroke_opacity": 1},
        axis_config={"stroke_color": AXIS, "stroke_width": 2},
    )


def arrow(start, end, color=FG) -> Arrow:
    return Arrow(start, end, buff=0, color=color, stroke_width=6, max_tip_length_to_length_ratio=0.12)


def point(grid, xy, name: str, direction, color=MUTED, font_size: float = 30) -> VGroup:
    """A dot with «Name(x, y)». Parts of .label: 1 is x, 3 is y, so a coordinate can be marked."""
    p = grid.c2p(*xy)
    g = VGroup(Dot(p, radius=0.07, color=FG))
    g.label = MathTex(f"{name}(", str(xy[0]), r",\,", str(xy[1]), ")", font_size=font_size, color=color)
    g.label.next_to(p, direction, 0.12)
    g.add(g.label)
    return g


def steps(grid, a, b, color=ACCENT, font_size: float = 26) -> VGroup:
    """The x-step and the y-step from a to b: the legs of a right angle. Parts: .x .y .corner .lx .ly"""
    pa, c, pb = grid.c2p(*a), grid.c2p(b[0], a[1]), grid.c2p(*b)
    g = VGroup()
    g.x = Line(pa, c, color=color, stroke_width=5)
    g.y = Line(c, pb, color=color, stroke_width=5)
    d1, d2 = normalize(pa - c) * 0.2, normalize(pb - c) * 0.2
    g.corner = VMobject(color=color, stroke_width=3).set_points_as_corners([c + d1, c + d1 + d2, c + d2])
    dx, dy = b[0] - a[0], b[1] - a[1]
    g.lx = Text(f"{abs(dx)} til {'høyre' if dx > 0 else 'venstre'}", font_size=font_size, color=color)
    g.ly = Text(f"{abs(dy)} {'opp' if dy > 0 else 'ned'}", font_size=font_size, color=color)
    # each label on the outside of the triangle the legs make with the arrow
    g.lx.next_to(g.x, DOWN if dy > 0 else UP, 0.12)
    g.ly.next_to(g.y, RIGHT if dx > 0 else LEFT, 0.12)
    g.add(g.x, g.y, g.corner, g.lx, g.ly)
    return g


def count(grid, a, b, axis: int, font_size: float = 24) -> VGroup:
    """Small numbers 1, 2, 3 … along one leg, one per square, for counting the step."""
    n = abs(b[axis] - a[axis])
    sign = 1 if b[axis] > a[axis] else -1
    nums = VGroup()
    for i in range(1, n + 1):
        if axis == 0:
            xy, side = (a[0] + sign * (i - 0.5), a[1]), DOWN if b[1] > a[1] else UP
        else:
            xy, side = (b[0], a[1] + sign * (i - 0.5)), RIGHT if b[0] > a[0] else LEFT
        nums.add(Text(str(i), font_size=font_size, color=MUTED).next_to(grid.c2p(*xy), side, 0.12))
    return nums


class VektorMellomToPunkter(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.negatives()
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

    def first_picture(self, unit: float) -> VGroup:
        """A(1, 1) and B(5, 4) with the arrow from A to B. Parts: .grid .a .b .ab"""
        g = VGroup()
        g.grid = plane((-0.5, 6), (-0.5, 5), unit)
        g.a = point(g.grid, P, "A", LEFT)
        g.b = point(g.grid, Q, "B", UP)
        g.ab = arrow(g.grid.c2p(*P), g.grid.c2p(*Q))
        g.add(g.grid, g.ab, g.a, g.b)
        return g

    def negative_picture(self) -> VGroup:
        """A(−2, 1) and B(3, −2) on a grid on the left. Parts: .grid .a .b"""
        g = VGroup()
        g.grid = plane((-3, 4), (-3, 2), 0.85).move_to(LEFT * 3.75 + DOWN * 0.6)
        g.a = point(g.grid, A, "A", UP)
        g.b = point(g.grid, B, "B", DOWN)
        g.add(g.grid, g.a, g.b)
        return g

    # --- intro: two points and the arrow between them, then the agenda ---------------------

    def intro(self):
        pic = self.first_picture(0.82).move_to(LEFT * 3.8 + DOWN * 0.1)
        legs = steps(pic.grid, P, Q)

        title = fit(Text("Vektor mellom to punkter", font_size=60, weight=BOLD), 6.6)
        sub = Text("Matematikk R1 · Vektorer", font_size=26, color=MUTED)
        rule = MathTex(*RULE, font_size=48)
        rule_card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                         fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(rule_card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(pic, right, brand)

        with self.voiceover(
            "Her er to punkter, A og B, og en pil fra A til B. Pilen er vektoren A-B. "
            f"{mark('how')}Men hvordan skriver du den med tall? "
            f"{mark('legs')}Du ser på hvor langt du går bortover, og hvor langt du går oppover. "
            f"{mark('rule')}Og regelen som gir deg de to tallene, er kort: ende minus start."
        ):
            self.play(Indicate(pic.ab, color=ACCENT, scale_factor=1.05), run_time=1.2)
            self.wait_until_bookmark("legs")
            self.play(Create(legs.x), FadeIn(legs.lx), run_time=0.9)
            self.play(Create(legs.y), FadeIn(legs.ly), Create(legs.corner), run_time=0.9)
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
            f"I denne videoen ser vi først {mark('r1')}hva vektoren fra A til B betyr, og hvor regelen kommer fra. "
            f"{mark('r2')}Så regner vi med negative koordinater, og ser hva som skjer når du går motsatt vei. "
            f"{mark('r3')}Vi tar de vanligste feilene, {mark('r4')}løser en ekte eksamensoppgave, "
            f"{mark('r5')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(pic, legs, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er vektoren fra A til B -----------------------------------------------------

    def what_it_is(self):
        self.section(1)
        pic = self.first_picture(0.92).move_to(LEFT * 3.75 + DOWN * 0.45)
        legs = steps(pic.grid, P, Q)
        count_x, count_y = count(pic.grid, P, Q, 0), count(pic.grid, P, Q, 1)

        vec = MathTex(r"\overrightarrow{AB}", "=", "[", "4", ",", "3", "]", font_size=60)
        vec.set_x(RIGHT_COL, LEFT).set_y(2.3)
        lab_x = Text("x-steget", font_size=24, color=ACCENT).next_to(vec[3], DOWN, 0.55).shift(LEFT * 0.55)
        lab_y = Text("y-steget", font_size=24, color=ACCENT).next_to(vec[5], DOWN, 0.55).shift(RIGHT * 0.55)
        tie_x = Line(vec[3].get_bottom() + DOWN * 0.06, lab_x.get_top() + UP * 0.04, color=ACCENT, stroke_width=2)
        tie_y = Line(vec[5].get_bottom() + DOWN * 0.06, lab_y.get_top() + UP * 0.04, color=ACCENT, stroke_width=2)

        with self.voiceover(
            "Vektoren A-B forteller hvordan du kommer fra A til B. "
            f"{mark('xs')}Først går du bortover, i x-retning. Tell rutene: én, to, tre, fire. Fire ruter til høyre. "
            f"{mark('ys')}Så går du oppover, i y-retning: én, to, tre. Tre ruter opp. "
            f"{mark('vec')}Vektoren skriver du med de to tallene i en hakeparentes: fire, tre. "
            f"{mark('x')}Det første tallet er steget i x-retning, {mark('y')}og det andre er steget i y-retning."
        ):
            self.play(FadeIn(pic.grid), FadeIn(pic.a), FadeIn(pic.b), GrowArrow(pic.ab), run_time=1.2)
            self.wait_until_bookmark("xs")
            self.play(Create(legs.x), LaggedStart(*(FadeIn(n) for n in count_x), lag_ratio=0.6), run_time=2.4)
            self.play(ReplacementTransform(count_x, legs.lx))
            self.wait_until_bookmark("ys")
            self.play(Create(legs.y), Create(legs.corner),
                      LaggedStart(*(FadeIn(n) for n in count_y), lag_ratio=0.6), run_time=1.8)
            self.play(ReplacementTransform(count_y, legs.ly))
            self.wait_until_bookmark("vec")
            self.play(Write(vec), run_time=1.5)
            self.wait_until_bookmark("x")
            self.play(Create(tie_x), FadeIn(lab_x), Indicate(legs.x, color=ACCENT, scale_factor=1.0), run_time=0.8)
            self.wait_until_bookmark("y")
            self.play(Create(tie_y), FadeIn(lab_y), Indicate(legs.y, color=ACCENT, scale_factor=1.0), run_time=0.8)

        sx = MathTex(r"x:", r"\quad 5 - 1 = 4", font_size=46)
        sy = MathTex(r"y:", r"\quad 4 - 1 = 3", font_size=46)
        VGroup(sx, sy).arrange(DOWN, aligned_edge=LEFT, buff=0.35).set_x(RIGHT_COL + 0.2, LEFT).set_y(0.15)
        rule = MathTex(*RULE, font_size=50)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.25, corner_radius=0.1, fill_color=FILL, fill_opacity=0.35)
        caption = Text("ende minus start", font_size=28, color=ACCENT)
        VGroup(VGroup(card, rule), caption).arrange(DOWN, buff=0.25).set_x(RIGHT_COL, LEFT).set_y(-2.0)
        with self.voiceover(
            "Men du vil ikke telle ruter hver gang, og på eksamen har du sjelden et rutenett. "
            f"{mark('xa')}Se på x-koordinatene. A har x lik én, og B har x lik fem. "
            f"{mark('xd')}Steget er fem minus én, altså fire. "
            f"{mark('ya')}Så y-koordinatene. B har y lik fire, og A har y lik én. {mark('yd')}Fire minus én er tre. "
            f"{mark('rule')}Du tar koordinaten der du ender, minus koordinaten der du starter. "
            f"{mark('cap')}Ende minus start, for hver koordinat. Det er hele regelen."
        ):
            self.wait_until_bookmark("xa")
            self.play(Indicate(pic.a.label[1], color=ACCENT, scale_factor=1.6),
                      Indicate(pic.b.label[1], color=ACCENT, scale_factor=1.6), run_time=1.2)
            self.wait_until_bookmark("xd")
            self.play(Write(sx))
            self.wait_until_bookmark("ya")
            self.play(Indicate(pic.b.label[3], color=ACCENT, scale_factor=1.6),
                      Indicate(pic.a.label[3], color=ACCENT, scale_factor=1.6), run_time=1.2)
            self.wait_until_bookmark("yd")
            self.play(Write(sy))
            self.wait_until_bookmark("rule")
            self.play(FadeIn(card), Write(rule), run_time=2)
            self.wait_until_bookmark("cap")
            self.play(FadeIn(caption, shift=UP * 0.1),
                      *(Indicate(rule[i], color=ACCENT, scale_factor=1.3) for i in ENDS))

        length = MathTex(r"|\overrightarrow{AB}|", r"= \sqrt{4^2 + 3^2}", r"= \sqrt{25}", r"= 5", font_size=46)
        fit(length, 6.4).set_x(RIGHT_COL + 0.2, LEFT).set_y(0.15)
        mid = pic.ab.get_center()
        five = MathTex("5", font_size=36).move_to(mid + rotate_vector(normalize(pic.ab.get_vector()), PI / 2) * 0.35)
        with self.voiceover(
            f"{mark('right')}Legg merke til at de to stegene står vinkelrett på hverandre. Pilen er hypotenusen i en "
            f"rettvinklet trekant, og stegene er katetene. {mark('pyt')}Da gir Pytagoras lengden av vektoren: "
            f"kvadratroten av fire i andre pluss tre i andre. {mark('25')}Det er roten av tjuefem, {mark('five')}altså "
            "fem. Den lengden får du bruk for i eksamensoppgaven."
        ):
            self.wait_until_bookmark("right")
            self.play(FadeOut(VGroup(sx, sy)), Indicate(legs.corner, color=ACCENT, scale_factor=2), run_time=1.2)
            self.play(Indicate(pic.ab, color=FG, scale_factor=1.05))
            for key, part in zip(("pyt", "25", "five"), (length[:2], length[2], length[3])):
                self.wait_until_bookmark(key)
                self.play(Write(part), run_time=1.2)
            self.play(FadeIn(five))
        self.wait(0.5)
        self.clear()

    # --- 2 · negative koordinater -----------------------------------------------------------

    def negatives(self):
        self.section(2)
        pic = self.negative_picture()
        pa, pb = pic.grid.c2p(*A), pic.grid.c2p(*B)
        ab = arrow(pa, pb)
        legs = steps(pic.grid, A, B)
        # B→A drawn a little beside A→B, so both arrows stay visible
        side = rotate_vector(normalize(pb - pa), PI / 2) * 0.16
        ba = arrow(pb + side, pa + side, color=ACCENT)

        given = MathTex(r"A(-2,\, 1)", r"\qquad", r"B(3,\, -2)", font_size=40).set_x(RIGHT_COL, LEFT).set_y(2.55)
        s1 = MathTex(r"\overrightarrow{AB}", "=", "[", r"3 - (-2)", r",\;", r"-2 - 1", "]", font_size=46)
        s2 = MathTex("=", r"[5,\; -3]", font_size=46)
        note = MathTex(r"-(-2) = +2", font_size=36, color=ACCENT)
        s3 = MathTex(r"\overrightarrow{BA}", "=", "[", r"-2 - 3", r",\;", r"1 - (-2)", "]", font_size=46)
        s4 = MathTex("=", r"[-5,\; 3]", font_size=46)
        s1.set_x(RIGHT_COL, LEFT).set_y(1.5)
        s2.next_to(s1, DOWN, 0.35).align_to(s1[1], LEFT)
        note.next_to(s2, RIGHT, 0.8)
        s3.set_x(RIGHT_COL, LEFT).set_y(-0.6)
        s4.next_to(s3, DOWN, 0.35).align_to(s3[1], LEFT)
        same = Text("Motsatt vei gir motsatt fortegn", font_size=28, color=ACCENT).set_x(RIGHT_COL, LEFT).set_y(-2.7)

        with self.voiceover(
            "Regelen virker like godt når koordinatene er negative. "
            f"{mark('pts')}Her har A koordinatene minus to og én, og B har koordinatene tre og minus to. "
            f"{mark('sx')}x-steget er ende minus start: tre minus minus to. "
            f"{mark('mm')}To minus etter hverandre blir pluss, så det er tre pluss to, altså fem. "
            f"{mark('sy')}y-steget er minus to minus én, altså minus tre. "
            f"{mark('res')}Vektoren A-B er fem, minus tre."
        ):
            self.play(FadeIn(pic.grid), run_time=0.8)
            self.wait_until_bookmark("pts")
            self.play(FadeIn(pic.a), FadeIn(pic.b), Write(given), GrowArrow(ab), run_time=1.5)
            self.wait_until_bookmark("sx")
            self.play(Write(s1[:4]), run_time=1.5)
            self.wait_until_bookmark("mm")
            self.play(Write(note))
            self.wait_until_bookmark("sy")
            self.play(Write(s1[4:]), run_time=1.2)
            self.wait_until_bookmark("res")
            self.play(Write(s2))

        with self.voiceover(
            f"{mark('check')}Sjekk på tegningen. Fra A går du fem ruter til høyre, {mark('down')}og tre ruter ned. "
            f"{mark('sign')}Et negativt tall betyr at du går mot venstre eller nedover. Fortegnet viser retningen, "
            "og tallet viser hvor langt."
        ):
            self.wait_until_bookmark("check")
            self.play(Create(legs.x), FadeIn(legs.lx), run_time=1.2)
            self.wait_until_bookmark("down")
            self.play(Create(legs.y), Create(legs.corner), FadeIn(legs.ly), run_time=1.2)
            self.wait_until_bookmark("sign")
            self.play(Indicate(s2[1], color=ACCENT, scale_factor=1.2), Indicate(legs.ly, color=ACCENT, scale_factor=1.3),
                      run_time=1.2)

        with self.voiceover(
            f"{mark('back')}Hva om du går motsatt vei, fra B til A? Da starter du i B og ender i A. "
            f"{mark('ba')}B-A er minus to minus tre, og én minus minus to. {mark('ans')}Det gir minus fem og tre. "
            f"{mark('same')}Samme tall som A-B, men med motsatt fortegn, fordi pilen peker motsatt vei."
        ):
            self.wait_until_bookmark("back")
            self.play(FadeOut(legs), ab.animate.set_color(LINE), GrowArrow(ba), run_time=1.2)
            self.wait_until_bookmark("ba")
            self.play(Write(s3), run_time=1.8)
            self.wait_until_bookmark("ans")
            self.play(Write(s4))
            self.wait_until_bookmark("same")
            self.play(ab.animate.set_color(FG), FadeIn(same, shift=UP * 0.1),
                      Indicate(s2[1], color=ACCENT, scale_factor=1.2), Indicate(s4[1], color=ACCENT, scale_factor=1.2),
                      run_time=1.5)
        self.wait(0.5)
        self.clear()

    # --- 3 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(3)
        pic = self.negative_picture()
        pa, pb = pic.grid.c2p(*A), pic.grid.c2p(*B)
        bad = arrow(pb, pa, color=RED)
        bad_name = MathTex(r"\overrightarrow{BA}", font_size=34, color=RED)
        bad_name.move_to(bad.get_center() + rotate_vector(normalize(pb - pa), -PI / 2) * 0.45)
        good = arrow(pa, pb, color=GREEN)

        wrong_head = Text("Start minus ende", font_size=28, color=RED)
        wrong = MathTex(r"\overrightarrow{AB} = [-2 - 3,\; 1 - (-2)]", r"= [-5,\; 3]", font_size=42, color=RED)
        right_head = Text("Ende minus start", font_size=28, color=GREEN)
        right = MathTex(r"\overrightarrow{AB} = [3 - (-2),\; -2 - 1]", r"= [5,\; -3]", font_size=42, color=GREEN)
        tip = Text("Pilen starter i A, så du trekker fra A", font_size=26, color=MUTED)
        col = VGroup(wrong_head, wrong, right_head, right, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        col[2].shift(DOWN * 0.35)
        col[3].shift(DOWN * 0.35)
        col[4].shift(DOWN * 0.7)
        for m in col:
            fit(m, 6.9)
        col.set_x(RIGHT_COL, LEFT).set_y(0.0)

        with self.voiceover(
            "Den vanligste feilen er å regne start minus ende. "
            f"{mark('wrong')}Da får du minus to minus tre, og én minus minus to. Altså minus fem og tre. "
            f"{mark('flip')}Men det er vektoren B-A. Den peker fra B til A, motsatt vei av det du skulle. "
            f"{mark('fix')}Riktig er ende minus start. Da er A-B fem, minus tre, og pilen går fra A til B. "
            f"{mark('tip')}Spør deg selv hvor pilen starter. Den koordinaten er den du trekker fra."
        ):
            self.play(FadeIn(pic), run_time=1)
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong_head), Write(wrong), run_time=2)
            self.wait_until_bookmark("flip")
            self.play(GrowArrow(bad), FadeIn(bad_name), run_time=1.2)
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("fix")
            self.play(FadeOut(VGroup(bad, bad_name)), GrowArrow(good), FadeIn(right_head), Write(right), run_time=2)
            self.play(Create(SurroundingRectangle(right, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(3)
        pic = self.negative_picture()
        pa, pb = pic.grid.c2p(*A), pic.grid.c2p(*B)
        miss_xy = (A[0] + 1, A[1] - 3)
        miss = arrow(pa, pic.grid.c2p(*miss_xy), color=RED)
        miss_dot = Dot(pic.grid.c2p(*miss_xy), radius=0.07, color=RED)
        miss_name = MathTex(r"(-1,\, -2)", font_size=30, color=RED).next_to(miss_dot, DOWN, 0.12)
        good = arrow(pa, pb, color=GREEN)

        head = Text("Minustegnene", font_size=28, color=MUTED)
        wrong = MathTex(r"3 - (-2) = 3 - 2 = 1", font_size=44, color=RED)
        wrong_v = MathTex(r"\overrightarrow{AB} = [1,\; -3]", font_size=44, color=RED)
        right = MathTex(r"3 - (-2) = 3 + 2 = 5", font_size=44, color=GREEN)
        right_v = MathTex(r"\overrightarrow{AB} = [5,\; -3]", font_size=44, color=GREEN)
        tip = Text("Sett negative koordinater i parentes", font_size=26, color=MUTED)
        col = VGroup(head, wrong, wrong_v, right, right_v, tip).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        right.shift(DOWN * 0.35)
        right_v.shift(DOWN * 0.35)
        tip.shift(DOWN * 0.7)
        col.set_x(RIGHT_COL, LEFT).set_y(0.0)
        with self.voiceover(
            "Den andre feilen gjelder minustegnene. "
            f"{mark('wrong')}Noen regner tre minus minus to som tre minus to, og får én. "
            f"{mark('vec')}Da blir vektoren én, minus tre. "
            f"{mark('miss')}Tegner du den fra A, bommer pilen på B. Den ender i minus én, minus to. "
            f"{mark('fix')}To minus etter hverandre blir pluss. Tre minus minus to er tre pluss to, altså fem. "
            f"{mark('vec2')}Da blir vektoren fem, minus tre, og pilen treffer B. "
            f"{mark('tip')}Sett negative koordinater i parentes når du setter inn. Da ser du minustegnene."
        ):
            self.play(FadeIn(pic), FadeIn(head), run_time=1)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong), run_time=1.5)
            self.wait_until_bookmark("vec")
            self.play(Write(wrong_v))
            self.wait_until_bookmark("miss")
            self.play(GrowArrow(miss), run_time=1.2)
            self.play(FadeIn(miss_dot), FadeIn(miss_name), Indicate(pic.b, color=FG, scale_factor=1.3))
            self.play(Create(Cross(VGroup(wrong, wrong_v), stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("fix")
            self.play(Write(right), run_time=1.5)
            self.wait_until_bookmark("vec2")
            self.play(FadeOut(VGroup(miss, miss_dot, miss_name)), GrowArrow(good), Write(right_v), run_time=1.5)
            self.play(Create(SurroundingRectangle(right_v, color=GREEN, buff=0.15)))
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 4 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(4)
        source = VGroup(
            Text("Eksamen R1 vår 2025 · Del 1 · Oppgave 6a", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        # MarkupText, not Text with t2s: t2s shifts the baseline after the italic letters.
        lines = [
            "Jelena, Nils og Ahmad spiller basketball. Tenk deg at vi legger et koordinatsystem over banen.",
            "Ved et tidspunkt befinner Jelena seg i punktet <i>J</i>(0, 0), Nils befinner seg i punktet "
            "<i>N</i>(−1, 2), og",
            "Ahmad befinner seg i punktet <i>A</i>(1, 1). Enheten langs aksene er meter.",
        ]
        intro = VGroup(*(MarkupText(t, font=FONT, font_size=26, color=FG) for t in lines))
        intro.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        part = VGroup(
            MarkupText("a) Hvor langt er det mellom Nils og Ahmad?", font=FONT, font_size=26, color=FG),
            MarkupText("Gi svaret eksakt.", font=FONT, font_size=26, color=FG),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        part[1].shift(RIGHT * 0.33)
        task = VGroup(intro, part).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        fit(task, config.frame_width - 1.6)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.6)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra del én av R1-eksamen våren 2025. Del én er uten hjelpemidler. "
            f"{mark('task')}Jelena, Nils og Ahmad spiller basketball, og vi legger et koordinatsystem over banen. "
            "Jelena står i J, null, null. Nils står i N, minus én, to. Og Ahmad står i A, én, én. Enheten er meter. "
            f"{mark('a')}Hvor langt er det mellom Nils og Ahmad? Gi svaret eksakt. "
            "Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), Write(intro), run_time=3)
            self.wait_until_bookmark("a")
            self.play(Write(part), run_time=1.5)
        self.wait(1)
        self.clear()

        self.heading(4)
        J, N, AH = (0, 0), (-1, 2), (1, 1)
        grid = plane((-2, 2.5), (-1, 3), 1.15).move_to(LEFT * 3.95 + DOWN * 0.5)
        pj = point(grid, J, "J", DL)
        pn = point(grid, N, "N", LEFT)
        pa = point(grid, AH, "A", DOWN)
        na = arrow(grid.c2p(*N), grid.c2p(*AH))
        legs = steps(grid, N, AH)

        s1 = MathTex(r"\overrightarrow{NA}", "=", r"[1 - (-1),\; 1 - 2]", font_size=44)
        s1b = MathTex("=", r"[2,\; -1]", font_size=44)
        s2 = MathTex(r"|\overrightarrow{NA}|", "=", r"\sqrt{2^2 + (-1)^2}", font_size=44)
        s3 = MathTex("=", r"\sqrt{4 + 1}", r"= \sqrt{5}", font_size=44)
        s1.set_x(RIGHT_COL, LEFT).set_y(2.4)
        s1b.next_to(s1, DOWN, 0.3).align_to(s1[1], LEFT)
        s2.next_to(s1b, DOWN, 0.45).set_x(RIGHT_COL, LEFT)
        s3.next_to(s2, DOWN, 0.3).align_to(s2[1], LEFT)
        answer = VGroup(Text("Det er", font_size=30), MathTex(r"\sqrt{5}", font_size=44),
                        Text("meter mellom Nils og Ahmad.", font_size=30)).arrange(RIGHT, buff=0.15)
        answer[1].align_to(answer[0], DOWN).shift(DOWN * 0.04)
        fit(answer, 6.3)
        answer.next_to(s3, DOWN, 0.5).set_x(RIGHT_COL, LEFT)
        box = SurroundingRectangle(answer, color=ACCENT, buff=0.18, corner_radius=0.08)
        other = MathTex(r"\overrightarrow{AN} = [-2,\; 1]", r"\qquad |\overrightarrow{AN}| = \sqrt{5}",
                        font_size=38, color=MUTED)
        other.next_to(answer, DOWN, 0.55).set_x(RIGHT_COL, LEFT)

        with self.voiceover(
            f"{mark('pts')}Her er de tre spillerne. Avstanden mellom Nils og Ahmad er lengden av vektoren "
            f"fra N til A. {mark('arrow')}Start i N, og ende i A. "
            f"{mark('na')}N-A er ende minus start: én minus minus én, og én minus to. "
            f"{mark('res')}Det gir to og minus én. {mark('legs')}To meter til høyre, og én meter ned."
        ):
            self.play(FadeIn(grid), FadeIn(pj), FadeIn(pn), FadeIn(pa), run_time=1.2)
            self.wait_until_bookmark("arrow")
            self.play(GrowArrow(na), Indicate(pn.label, color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("na")
            self.play(Write(s1), run_time=2)
            self.wait_until_bookmark("res")
            self.play(Write(s1b))
            self.wait_until_bookmark("legs")
            self.play(Create(legs.x), FadeIn(legs.lx), run_time=0.8)
            self.play(Create(legs.y), Create(legs.corner), FadeIn(legs.ly), run_time=0.8)

        with self.voiceover(
            f"{mark('len')}Stegene er katetene, og pilen er hypotenusen. Lengden er kvadratroten av to i andre "
            f"pluss minus én i andre. {mark('sq')}Minus én i andre er pluss én, så det blir roten av fire pluss én, "
            f"{mark('ans')}altså roten av fem. "
            f"{mark('unit')}Det er roten av fem meter mellom Nils og Ahmad. Oppgaven ber om et eksakt svar, så du "
            "lar roten stå. Ikke skriv to komma to fire."
        ):
            self.wait_until_bookmark("len")
            self.play(Write(s2), Indicate(na, color=FG, scale_factor=1.05), run_time=1.8)
            self.wait_until_bookmark("sq")
            self.play(Write(s3[:2]), run_time=1.2)
            self.wait_until_bookmark("ans")
            self.play(Write(s3[2]))
            self.wait_until_bookmark("unit")
            self.play(FadeIn(answer), Create(box))

        with self.voiceover(
            f"{mark('other')}Hadde du regnet A-N i stedet, fra Ahmad til Nils, hadde du fått minus to og én. "
            f"{mark('same')}Lengden blir den samme, roten av fem. Avstanden er lik begge veier, men vektoren er "
            "det ikke."
        ):
            self.wait_until_bookmark("other")
            self.play(Write(other[0]))
            self.wait_until_bookmark("same")
            self.play(Write(other[1]))
        self.wait(0.5)
        self.clear()

    # --- 5 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(5)
        rule = MathTex(*RULE, font_size=64).shift(UP * 1.7)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Ende minus start, for hver koordinat", font_size=28),
            Text("2. Første tall er steget i x-retning, andre tall er steget i y-retning", font_size=28),
            Text("3. Negativt tall: mot venstre eller nedover", font_size=28),
            Text("4. Motsatt vei gir motsatt fortegn", font_size=28),
            Text("5. Sett negative koordinater i parentes", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.2)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: vektoren fra A til B finner du med ende minus start, for hver koordinat. "
            "Det første tallet er steget i x-retning, og det andre er steget i y-retning. "
            "Et negativt tall betyr at du går mot venstre eller nedover, og går du motsatt vei, får tallene "
            "motsatt fortegn. Sett negative koordinater i parentes, så slipper du fortegnsfeil. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=3)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
