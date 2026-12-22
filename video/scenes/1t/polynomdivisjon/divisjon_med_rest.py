"""Divisjon med rest · Matematikk 1T · Polynomdivisjon · Polynomdivisjon og faktorsetningen.

Content: server/knowledge_base/1t/polynomdivisjon/polynomdivisjon.md, rule «Divisjon med rest» (17 = 5 · 3 + 2,
x² + 3x + 5 = (x − 1)(x + 4) + 9), with the key points on the steps of the division, the missing power (0x²),
checking by multiplying back, and dividing by either factor.
Exam task: Eksamen 1T vår 2024 (MAT1021, LK20), del 1, oppgave 2, Utdanningsdirektoratet, PDF page 13 (bokmål).
(The topic file rewrites it with other numbers; the video uses the original.)
The solutions are our own. Every number was checked with sympy (div, expand): 17 = 5 · 3 + 2, 12 : 3 = 4 and
12 : 4 = 3; (x² + 3x + 5) : (x − 1) = x + 4 rest 9 with rows x(x − 1) = x² − x, (x² + 3x) − (x² − x) = 4x,
4(x − 1) = 4x − 4, (4x + 5) − (4x − 4) = 9; check (x − 1)(x + 4) = x² + 4x − x − 4 = x² + 3x − 4, + 9 gives
x² + 3x + 5, P(1) = 1 + 3 + 5 = 9; sign mistake: 3x − x = 2x, then 2(x − 1) = 2x − 2, (2x + 5) − (2x − 2) = 7,
and (x − 1)(x + 2) + 7 = x² + x + 5 ≠ x² + 3x + 5, −(x² − x) = −x² + x, 3x − (−x) = 4x; missing power:
(x³ + 0x² − 4x + 1) : (x − 2) = x² + 2x rest 1 with rows x²(x − 2) = x³ − 2x², 0x² − (−2x²) = 2x²,
2x(x − 2) = 2x² − 4x, rest 1 = P(2); exam: (2x² + 7x + 3)(x − 2) = 2x³ + 3x² − 11x − 6, division by x − 2
gives 2x² + 7x + 3 rest 0 with rows 2x³ − 4x², 7x² − 11x, 7x² − 14x, 3x − 6, 0, division by 2x² + 7x + 3
gives x − 2 rest 0 with rows 2x³ + 7x² + 3x, −4x² − 14x − 6, −2(2x² + 7x + 3) = −4x² − 14x − 6, 0.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1t/polynomdivisjon/divisjon_med_rest.py DivisjonMedRest
Both passes:           ./render.sh scenes/1t/polynomdivisjon/divisjon_med_rest.py DivisjonMedRest [preview|final]
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hvordan gjør du polynomdivisjon med rest? | 1T matematikk"
# Parts of MathTex(*RULE): 0 is P(x), 2 the divisor, 4 the quotient, 6 the rest.
RULE = (r"P(x)", "=", r"(x - a)", r"\cdot", r"Q(x)", "+", "R")
TOPIC_URL = "enkellaering.no/pensum/1t/polynomdivisjon/polynomdivisjon"
AGENDA = [
    "Hva er divisjon med rest?",
    "Et eksempel steg for steg",
    "Sjekk svaret",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
# Column widths (em) of a long division: the x³, x², x and constant columns.
DIV_COLS = (2.8, 3.7, 3.7, 2.4)
QUAD_COLS = (2.6, 2.8, 2.2)  # x², x and constant, for a second-degree polynomial


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def division_row(cells: list[str], *tail: str, cols=DIV_COLS, font_size=40) -> MathTex:
    """One row of a long division: fixed-width, right-aligned columns after an anchor glyph (\\vert)."""
    boxes = ""
    for c, w in zip(cells + [""] * (len(cols) - len(cells)), cols):
        inner = f"${c}$" if c else ""
        boxes += rf"\makebox[{w}em][r]{{{inner}}}"
    return MathTex(r"\vert" + boxes + (tail[0] if tail else ""), *tail[1:], font_size=font_size)


def long_division(rows: list[list[str]], tail: tuple[str, ...], cols=DIV_COLS, font_size=40, row_height=0.62) -> VGroup:
    """Rows lined up on their anchors, so the columns match from row to row; the anchors are removed."""
    out = VGroup()
    for i, cells in enumerate(rows):
        row = division_row(cells, *(tail if i == 0 else ()), cols=cols, font_size=font_size)
        anchor = row[0][0]
        row.shift(DOWN * i * row_height - anchor.get_center())
        row[0].remove(anchor)
        out.add(row)
    return out


def underline(row: Mobject) -> Line:
    y = row.get_bottom()[1] - 0.08
    return Line([row.get_left()[0] - 0.05, y, 0], [row.get_right()[0] + 0.05, y, 0], color=FG, stroke_width=2.5)


# (x² + 3x + 5) : (x − 1) = x + 4, rest 9: the example, its check and the sign mistake.
EXAMPLE_ROWS = [
    ["(x^2", "+3x", r"+5\rlap{$)$}"],
    ["-(x^2", r"-x\rlap{$)$}"],
    ["", "4x", "+5"],
    ["", "-(4x", r"-4\rlap{$)$}"],
    ["", "", "9"],
]
EXAMPLE_TAIL = (r"\hphantom{)}\ :\ (x - 1) = ", "x", "+4")


class DivisjonMedRest(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.example()
        self.check_answer()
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

    # --- intro: 17 marbles in groups of five, then the same with polynomials, then the agenda ----

    def intro(self):
        rows = VGroup(
            *(VGroup(*(Dot(radius=0.17, color=FG) for _ in range(5))).arrange(RIGHT, buff=0.32) for _ in range(3))
        ).arrange(DOWN, buff=0.42)
        extra = VGroup(*(Dot(radius=0.17, color=ACCENT) for _ in range(2))).arrange(RIGHT, buff=0.32)
        extra.next_to(rows, DOWN, 0.42).align_to(rows, LEFT)
        marbles = VGroup(rows, extra).move_to(LEFT * 3.4 + UP * 0.2)
        boxes = VGroup(*(SurroundingRectangle(r, color=AXIS, buff=0.14, corner_radius=0.15) for r in rows))
        num = MathTex("17", "=", "5", r"\cdot", "3", "+", "2", font_size=52).next_to(marbles, UP, 0.5)
        num[6].set_color(ACCENT)
        poly = fit(MathTex(r"x^2 + 3x + 5", "=", r"(x - 1)", r"(x + 4)", "+", "9", font_size=42), 6.4)
        poly[5].set_color(ACCENT)
        poly.next_to(marbles, DOWN, 0.6)

        title = fit(Text("Divisjon med rest", font_size=64, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Polynomdivisjon", font_size=26, color=MUTED)
        rule = fit(MathTex(*RULE, font_size=46), 5.6)
        card = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, rule)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(marbles, right, brand)

        with self.voiceover(
            f"Del sytten kuler i grupper på fem. {mark('g')}Det blir tre fulle grupper, "
            f"{mark('r')}og to kuler blir til overs. {mark('eq')}Sytten er altså fem ganger tre, pluss to. "
            f"{mark('poly')}Polynomer kan du dele på samme måte. Deler du x i andre pluss tre x pluss fem på "
            f"x minus én, får du x pluss fire, {mark('nine')}og ni blir til overs. {mark('rule')}Det er divisjon "
            "med rest. Du trenger den for å faktorisere polynomer, og for å vise at en faktorisering er riktig."
        ):
            self.wait_until_bookmark("g")
            self.play(LaggedStart(*(Create(b) for b in boxes), lag_ratio=0.4), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(Indicate(extra, color=ACCENT, scale_factor=1.4), run_time=0.8)
            self.wait_until_bookmark("eq")
            self.play(Write(num), run_time=1.2)
            self.wait_until_bookmark("poly")
            self.play(Write(poly[:5]), run_time=2)
            self.wait_until_bookmark("nine")
            self.play(Write(poly[5]), Indicate(num[6], color=ACCENT, scale_factor=1.4), run_time=0.8)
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
        agenda_rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"I denne videoen ser vi først {mark('r1')}hva divisjon med rest er. {mark('r2')}Så deler vi et "
            f"polynom steg for steg, {mark('r3')}og sjekker svaret. {mark('r4')}Vi ser på de vanligste feilene, "
            f"{mark('r5')}løser en ekte eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(marbles, boxes, num, poly, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(agenda_rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er divisjon med rest ----------------------------------------------------------

    def what_it_is(self):
        self.section(1)
        short = MathTex(r"17 : 5 = 3", r"\quad\text{og } 2 \text{ til overs}", font_size=50)
        num = MathTex("17", "=", "5", r"\cdot", "3", "+", "2", font_size=60)
        rule = MathTex(*RULE, font_size=60)
        VGroup(short, num, rule).arrange(DOWN, buff=0.6).move_to(UP * 0.9)
        num.shift(RIGHT * (rule[1].get_center()[0] - num[1].get_center()[0]))  # the two = signs line up
        short.shift(RIGHT * (rule[1].get_center()[0] - short[0][-2].get_center()[0]))  # its = sign too
        labels = VGroup()
        braces = VGroup()
        for part, word in ((2, "divisor"), (4, "kvotient"), (6, "rest")):
            brace = Brace(rule[part], DOWN, buff=0.12, color=MUTED)
            braces.add(brace)
            labels.add(Text(word, font_size=26, color=MUTED).next_to(brace, DOWN, 0.1))
        stop = VGroup(
            Text("Du er ferdig når det som er igjen, har lavere grad enn divisoren.", font_size=28, color=MUTED),
            Text("Deler du på x − a, er resten et tall.", font_size=28, color=MUTED),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.5)
        fit(stop, 12.5)

        with self.voiceover(
            "Divisjon med rest kjenner du fra tallene. Sytten delt på fem er tre, og to blir til "
            f"overs. {mark('num')}Altså er sytten lik fem ganger tre, pluss to. {mark('rule')}Med polynomer er det "
            f"helt likt. Deler du P av x på x minus a, {mark('div')}er x minus a divisoren, {mark('quo')}svaret "
            f"Q av x er kvotienten, {mark('rest')}og det som blir til overs, er resten R."
        ):
            self.play(Write(short), run_time=1.5)
            self.wait_until_bookmark("num")
            self.play(Write(num), run_time=1.5)
            self.wait_until_bookmark("rule")
            self.play(Write(rule), run_time=2)
            for key, n_part, r_part, i in (("div", 2, 2, 0), ("quo", 4, 4, 1), ("rest", 6, 6, 2)):
                self.wait_until_bookmark(key)
                self.play(
                    num[n_part].animate.set_color(ACCENT), rule[r_part].animate.set_color(ACCENT),
                    GrowFromCenter(braces[i]), FadeIn(labels[i], shift=UP * 0.1), run_time=0.8,
                )
        with self.voiceover(
            f"{mark('stop')}Du deler til det som er igjen, har lavere grad enn divisoren. Det er resten. Deler du "
            "på x minus a, er resten derfor alltid et tall."
        ):
            self.wait_until_bookmark("stop")
            self.play(FadeIn(stop[0]))
            self.play(FadeIn(stop[1]), Circumscribe(rule[6], color=ACCENT, fade_out=True), run_time=1.2)
        self.clear()

    # --- 2 · eksempel ---------------------------------------------------------------------------

    def example(self):
        self.section(2)
        div = long_division(EXAMPLE_ROWS, EXAMPLE_TAIL, cols=QUAD_COLS, font_size=52, row_height=0.8)
        fit(div, 11.5).move_to(UP * 0.55)
        quotient = div[0][1:]
        for q in quotient:
            q.set_color(ACCENT)
        lines = [underline(div[i]) for i in (1, 3)]
        rest_box = SurroundingRectangle(div[4], color=ACCENT, buff=0.14, corner_radius=0.06)
        note = MathTex(r"\leftarrow\ \text{ingen } x\text{: dette er resten}", font_size=36, color=MUTED)
        note.next_to(rest_box, RIGHT, 0.3)
        answer = MathTex(r"x^2 + 3x + 5 = (x - 1)(x + 4) + 9", font_size=48)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        VGroup(answer, answer_box).to_edge(DOWN, buff=0.45)

        with self.voiceover(
            "Vi deler x i andre pluss tre x pluss fem på x minus én, og stiller opp som med tall. "
            f"{mark('q1')}Se bare på leddene med høyest grad: x i andre delt på x er x. {mark('m1')}Gang x med "
            f"hele x minus én, og skriv x i andre minus x under. {mark('r1')}Trekk fra. x i andre forsvinner, og "
            "tre x minus minus x blir fire x. Ta ned pluss fem."
        ):
            self.play(Write(div[0][0]), run_time=1.5)
            self.wait_until_bookmark("q1")
            self.play(FadeIn(quotient[0], shift=LEFT * 0.1))
            self.wait_until_bookmark("m1")
            self.play(Write(div[1]), Create(lines[0]))
            self.wait_until_bookmark("r1")
            self.play(Write(div[2]))
        with self.voiceover(
            f"{mark('q2')}Fire x delt på x er fire. {mark('m2')}Fire ganger x minus én er fire x minus fire. "
            f"{mark('r2')}Trekk fra: fem minus minus fire er ni. {mark('stop')}Ni har ingen x, så vi kan ikke dele "
            "mer. Ni er resten."
        ):
            self.wait_until_bookmark("q2")
            self.play(FadeIn(quotient[1], shift=LEFT * 0.1))
            self.wait_until_bookmark("m2")
            self.play(Write(div[3]), Create(lines[1]))
            self.wait_until_bookmark("r2")
            self.play(Write(div[4]))
            self.wait_until_bookmark("stop")
            self.play(Create(rest_box), FadeIn(note, shift=LEFT * 0.1))
        with self.voiceover(
            f"{mark('ans')}Kvotienten er x pluss fire, og resten er ni. På formen fra regelen blir det: x i andre "
            "pluss tre x pluss fem er lik x minus én, ganger x pluss fire, pluss ni."
        ):
            self.wait_until_bookmark("ans")
            self.play(Write(answer), run_time=2)
            self.play(Create(answer_box))
        self.clear()

    # --- 3 · sjekk svaret ------------------------------------------------------------------------

    def check_answer(self):
        self.section(3)
        claim = MathTex(r"x^2 + 3x + 5", "=", r"(x - 1)(x + 4)", "+", "9", font_size=50)
        claim[4].set_color(ACCENT)
        like = MathTex(r"\text{som } 5 \cdot 3 + 2 = 17", font_size=36, color=MUTED)
        mult = MathTex(r"(x - 1)(x + 4)", "=", r"x^2 + 4x - x - 4", "=", r"x^2 + 3x - 4", font_size=46)
        add = MathTex(r"x^2 + 3x - 4", r"+ 9", "=", r"x^2 + 3x + 5", r"\;\checkmark", font_size=46)
        add[1].set_color(ACCENT)
        add[4].set_color(GREEN)
        quick = MathTex(r"\text{Rask ekstra sjekk:}\quad P(1) = 1 + 3 + 5 = 9", font_size=40, color=MUTED)
        block = VGroup(claim, mult, add, quick).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(DOWN * 0.15)
        quick.shift(DOWN * 0.2)
        like.next_to(claim, RIGHT, 0.6)
        fit(VGroup(block, like), 12.8)

        with self.voiceover(
            "Du kan alltid sjekke svaret: gang divisoren med kvotienten, og legg til resten, "
            f"{mark('like')}akkurat som fem ganger tre pluss to gir sytten. {mark('mult')}x minus én ganger "
            f"x pluss fire er x i andre pluss tre x minus fire. {mark('add')}Legg til resten ni. Minus fire pluss "
            f"ni er fem, {mark('ok')}og vi er tilbake på polynomet vi startet med."
        ):
            self.play(Write(claim), run_time=1.5)
            self.wait_until_bookmark("like")
            self.play(FadeIn(like, shift=LEFT * 0.1))
            self.wait_until_bookmark("mult")
            self.play(Write(mult), run_time=2.5)
            self.wait_until_bookmark("add")
            self.play(Write(add[:4]), run_time=1.5)
            self.wait_until_bookmark("ok")
            self.play(FadeIn(add[4], scale=1.5))
        with self.voiceover(
            "Ikke glem resten: uten den får du minus fire, ikke fem. "
            f"{mark('quick')}Vil du bare sjekke resten, kan du sette inn x lik én. Én pluss tre pluss fem er "
            "ni, akkurat resten."
        ):
            self.play(Indicate(add[1], color=ACCENT, scale_factor=1.4), run_time=1)
            self.wait_until_bookmark("quick")
            self.play(FadeIn(quick, shift=UP * 0.1))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        rows = [r[:] for r in EXAMPLE_ROWS[:2]] + [
            ["", "2x", "+5"],
            ["", "-(2x", r"-2\rlap{$)$}"],
            ["", "", "7"],
        ]
        div = long_division(rows, (EXAMPLE_TAIL[0], "x", "+2"), cols=QUAD_COLS, font_size=44, row_height=0.72)
        fit(div, 6.4).move_to(LEFT * 3.5 + DOWN * 0.1)
        lines = [underline(div[i]) for i in (1, 3)]
        div[0][2].set_color(RED)
        div[4].set_color(RED)
        wrong_box = SurroundingRectangle(div[2][0][0:2], color=RED, buff=0.1, corner_radius=0.05)
        wrong_note = MathTex(r"3x - x = 2x", font_size=40, color=RED).next_to(div[2], RIGHT, 0.5)

        check_head = Text("Sjekk:", font_size=28, color=MUTED)
        c1 = MathTex(r"(x - 1)(x + 2) + 7", font_size=42)
        c2 = MathTex(r"= x^2 + x + 5", r"\;\neq\; x^2 + 3x + 5", font_size=42)
        c2[1].set_color(RED)
        fix1 = MathTex(r"-(x^2 - x) = -x^2 + x", font_size=42, color=GREEN)
        fix2 = MathTex(r"3x - (-x) = 3x + x = 4x", font_size=42, color=GREEN)
        right = VGroup(check_head, c1, c2, fix1, fix2).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        fix1.shift(DOWN * 0.35)
        fix2.shift(DOWN * 0.35)
        fit(right, 6.0).move_to(RIGHT * 3.6 + DOWN * 0.1)

        with self.voiceover(
            "Den vanligste feilen er fortegnet når du trekker fra. "
            f"{mark('w')}Her har noen regnet tre x minus x, og fått to x. {mark('res')}Da blir resten av "
            "divisjonen også feil: x pluss to, med rest sju."
        ):
            self.play(Write(div[0][0]), FadeIn(div[0][1:]), Write(div[1]), Create(lines[0]), run_time=1.5)
            self.wait_until_bookmark("w")
            self.play(Write(div[2]))
            self.play(Create(wrong_box), FadeIn(wrong_note, shift=RIGHT * 0.1))
            self.wait_until_bookmark("res")
            self.play(Write(div[3]), Create(lines[1]))
            self.play(Write(div[4]), Indicate(div[0][2], color=RED, scale_factor=1.4))
        with self.voiceover(
            f"{mark('chk')}Sjekken avslører det: x minus én ganger x pluss to, pluss sju, er x i andre pluss x "
            f"pluss fem. {mark('neq')}Det er ikke polynomet vi startet med. {mark('fix')}Minuset foran "
            f"parentesen bytter fortegn på begge leddene inni. {mark('fix2')}Riktig er tre x pluss x, altså fire x."
        ):
            self.wait_until_bookmark("chk")
            self.play(FadeIn(check_head), Write(c1), run_time=1.2)
            self.play(Write(c2[0]))
            self.wait_until_bookmark("neq")
            self.play(Write(c2[1]))
            self.wait_until_bookmark("fix")
            self.play(Write(fix1), run_time=1.5)
            self.wait_until_bookmark("fix2")
            self.play(Write(fix2), run_time=1.5)
            self.play(Create(SurroundingRectangle(fix2, color=GREEN, buff=0.12)))
        self.clear()

        # The missing power: x³ − 4x + 1 has no x² term.
        self.heading(4)
        wrong = long_division(
            [["(x^3", "-4x", r"+1\rlap{$)$}"], ["-(x^3", r"-2x^2\rlap{$)$}"]],
            (r"\hphantom{)}\ :\ (x - 2) = ", "x^2"), cols=DIV_COLS[:3], font_size=48, row_height=0.75,
        )
        fit(wrong, 11).move_to(UP * 1.2)
        wrong_line = underline(wrong[1])
        clash = VGroup(wrong[0][0][3:6], wrong[1][0][4:8])
        clash_box = SurroundingRectangle(clash, color=RED, buff=0.12, corner_radius=0.06)
        clash_note = MathTex(r"-4x \text{ og } -2x^2 \text{ hører ikke sammen}", font_size=40, color=RED)
        clash_note.next_to(VGroup(wrong, clash_box), DOWN, 0.5)

        rows = [
            ["(x^3", "+0x^2", "-4x", r"+1\rlap{$)$}"],
            ["-(x^3", r"-2x^2\rlap{$)$}"],
            ["", "2x^2", "-4x"],
            ["", "-(2x^2", r"-4x\rlap{$)$}"],
            ["", "", "", "1"],
        ]
        right_div = long_division(rows, (r"\hphantom{)}\ :\ (x - 2) = ", "x^2", "+2x"), font_size=46, row_height=0.7)
        fit(right_div, 11.5).move_to(UP * 0.75)
        zero = right_div[0][0][3:7]
        quotient = right_div[0][1:]
        for q in quotient:
            q.set_color(ACCENT)
        right_lines = [underline(right_div[i]) for i in (1, 3)]
        rest_box = SurroundingRectangle(right_div[4], color=ACCENT, buff=0.14, corner_radius=0.06)
        answer = MathTex(r"x^3 - 4x + 1 = (x - 2)(x^2 + 2x) + 1", font_size=46)
        answer_box = SurroundingRectangle(answer, color=ACCENT, buff=0.2, corner_radius=0.08)
        VGroup(answer, answer_box).to_edge(DOWN, buff=0.45)

        with self.voiceover(
            "Den andre feilen skjer når en potens mangler. Del x i tredje minus fire x pluss én på "
            f"x minus to. Her er det ikke noe x i andre-ledd. {mark('wrong')}Skriver du polynomet rett av, havner "
            f"minus to x i andre under minus fire x, {mark('clash')}og du trekker fra ledd som ikke hører sammen."
        ):
            self.play(Write(wrong[0]), run_time=1.5)
            self.wait_until_bookmark("wrong")
            self.play(Write(wrong[1]), Create(wrong_line))
            self.wait_until_bookmark("clash")
            self.play(Create(clash_box), FadeIn(clash_note, shift=UP * 0.1))
        self.play(FadeOut(VGroup(wrong, wrong_line, clash_box, clash_note)), run_time=0.6)
        with self.voiceover(
            f"{mark('zero')}Skriv heller null x i andre i hullet, så får hver potens sin egen kolonne. "
            f"{mark('q1')}x i tredje delt på x er x i andre, {mark('m1')}som gir x i tredje minus to x i andre. "
            f"{mark('r1')}Null x i andre minus minus to x i andre blir to x i andre."
        ):
            self.wait_until_bookmark("zero")
            self.play(Write(right_div[0][0]), run_time=1.5)
            self.play(zero.animate.set_color(GREEN), Circumscribe(zero, color=GREEN, fade_out=True), run_time=1.2)
            self.wait_until_bookmark("q1")
            self.play(FadeIn(quotient[0], shift=LEFT * 0.1))
            self.wait_until_bookmark("m1")
            self.play(Write(right_div[1]), Create(right_lines[0]))
            self.wait_until_bookmark("r1")
            self.play(Write(right_div[2]))
        with self.voiceover(
            f"{mark('q2')}Neste ledd i svaret er to x, {mark('m2')}som gir to x i andre minus fire x. "
            f"{mark('r2')}Da forsvinner x-leddene også, og bare én er igjen. {mark('ans')}Svaret er x i andre "
            "pluss to x, med rest én."
        ):
            self.wait_until_bookmark("q2")
            self.play(FadeIn(quotient[1], shift=LEFT * 0.1))
            self.wait_until_bookmark("m2")
            self.play(Write(right_div[3]), Create(right_lines[1]))
            self.wait_until_bookmark("r2")
            self.play(Write(right_div[4]), Create(rest_box))
            self.wait_until_bookmark("ans")
            self.play(Write(answer), Create(answer_box), run_time=1.5)
        self.clear()

    # --- 5 · eksamensoppgave --------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2024 · Del 1 · Oppgave 2", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        intro = VGroup(
            Text("Guri har utført to ulike polynomdivisjoner og påstår at begge", font_size=28),
            Text("divisjonene viser at faktoriseringen nedenfor er riktig.", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        identity = MathTex(r"2x^3 + 3x^2 - 11x - 6 = (2x^2 + 7x + 3) \cdot (x - 2)", font_size=44)
        ask = VGroup(
            Text("Hvilke to polynomdivisjoner kan hun ha utført?", font_size=28),
            Text("Utfør de to polynomdivisjonene, og forklar at hver av dem viser at", font_size=28),
            Text("faktoriseringen er riktig.", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        task = VGroup(intro, identity, ask).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        identity.shift(RIGHT * 0.8)  # indented, as in the exam
        fit(task, 11.8)
        frame = SurroundingRectangle(task, color=LINE, buff=0.4, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.5)
        with self.voiceover(
            "Nå en ekte eksamensoppgave fra 1T våren 2024, del én, uten hjelpemidler. "
            f"{mark('task')}Guri har utført to ulike polynomdivisjoner, og påstår at begge viser at to x i tredje "
            "pluss tre x i andre minus elleve x minus seks er lik to x i andre pluss sju x pluss tre, ganger "
            "x minus to. Hvilke to divisjoner kan hun ha utført? Utfør dem, og forklar at hver av dem viser at "
            "faktoriseringen er riktig. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source), FadeIn(frame), FadeIn(intro), run_time=1)
            self.wait_until_bookmark("task")
            self.play(Write(identity), run_time=2)
            self.play(FadeIn(ask))
        self.wait(1)
        self.clear()

        # The idea: a product can be divided by either factor, with rest 0.
        self.heading(5)
        nums = MathTex(r"12 = 3 \cdot 4", r"\quad\Rightarrow\quad", r"12 : 3 = 4", r"\quad\text{og}\quad",
                       r"12 : 4 = 3", font_size=42, color=MUTED)
        prod = MathTex(r"2x^3 + 3x^2 - 11x - 6", "=", r"(2x^2 + 7x + 3)", r"\cdot", r"(x - 2)", font_size=46)
        d1 = MathTex(r"\text{Divisjon 1:}\quad", r"(2x^3 + 3x^2 - 11x - 6) : (x - 2)", r"\ \text{skal gi}\ ",
                     r"2x^2 + 7x + 3", font_size=40)
        d2 = MathTex(r"\text{Divisjon 2:}\quad", r"(2x^3 + 3x^2 - 11x - 6) : (2x^2 + 7x + 3)", r"\ \text{skal gi}\ ",
                     r"x - 2", font_size=40)
        for d in (d1, d2):
            d[0].set_color(MUTED)
            d[2].set_color(MUTED)
            d[3].set_color(ACCENT)
        both = MathTex(r"\text{Begge må gå opp: resten må bli } 0", font_size=42, color=ACCENT)
        plan = VGroup(nums, prod, VGroup(d1, d2).arrange(DOWN, aligned_edge=LEFT, buff=0.35), both)
        plan.arrange(DOWN, buff=0.6).move_to(DOWN * 0.2)
        for m in plan:
            fit(m, 12.6)
        with self.voiceover(
            "Tenk på tall først. Tolv er tre ganger fire, så tolv delt på tre er fire, og tolv delt "
            f"på fire er tre, uten rest. {mark('prod')}Stemmer faktoriseringen, gjelder det samme her. "
            f"{mark('d1')}Guri kan ha delt på x minus to, og da skal svaret bli andregradsfaktoren. {mark('d2')}Eller "
            f"hun har delt på andregradsfaktoren, og da skal svaret bli x minus to. {mark('both')}Begge gangene må "
            "resten bli null."
        ):
            self.play(Write(nums), run_time=2)
            self.wait_until_bookmark("prod")
            self.play(Write(prod), run_time=2)
            self.wait_until_bookmark("d1")
            self.play(FadeIn(d1, shift=UP * 0.1), Indicate(prod[4], color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("d2")
            self.play(FadeIn(d2, shift=UP * 0.1), Indicate(prod[2], color=ACCENT), run_time=1.2)
            self.wait_until_bookmark("both")
            self.play(Write(both))
        self.clear()

        # Division 1: by x − 2.
        self.heading(5)
        rows = [
            ["(2x^3", "+3x^2", "-11x", r"-6\rlap{$)$}"],
            ["-(2x^3", r"-4x^2\rlap{$)$}"],
            ["", "7x^2", "-11x"],
            ["", "-(7x^2", r"-14x\rlap{$)$}"],
            ["", "", "3x", "-6"],
            ["", "", "-(3x", r"-6\rlap{$)$}"],
            ["", "", "", "0"],
        ]
        div = long_division(rows, (r"\hphantom{)}\ :\ (x - 2) = ", "2x^2", "+7x", "+3"), font_size=44, row_height=0.64)
        fit(div, 12.3).move_to(UP * 0.55)
        quotient = div[0][1:]
        for q in quotient:
            q.set_color(ACCENT)
        lines = [underline(div[i]) for i in (1, 3, 5)]
        rest_box = SurroundingRectangle(div[6], color=ACCENT, buff=0.14, corner_radius=0.06)
        concl = MathTex(r"\text{Rest } 0\text{:}\quad", r"2x^3 + 3x^2 - 11x - 6 = (x - 2)(2x^2 + 7x + 3)", font_size=40)
        concl[0].set_color(MUTED)
        fit(concl, 12.6).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            f"Først deler vi på x minus to. {mark('q1')}To x i tredje delt på x er to x i andre. {mark('m1')}Gang "
            f"tilbake, og du får to x i tredje minus fire x i andre. {mark('r1')}Tre x i andre minus minus fire x "
            "i andre er sju x i andre. Ta ned minus elleve x."
        ):
            self.play(Write(div[0][0]), run_time=1.5)
            self.wait_until_bookmark("q1")
            self.play(FadeIn(quotient[0], shift=LEFT * 0.1))
            self.wait_until_bookmark("m1")
            self.play(Write(div[1]), Create(lines[0]))
            self.wait_until_bookmark("r1")
            self.play(Write(div[2]))
        with self.voiceover(
            f"{mark('q2')}Sju x i andre delt på x er sju x. {mark('m2')}Det gir sju x i andre minus fjorten x. "
            f"{mark('r2')}Minus elleve x minus minus fjorten x er tre x, og vi tar ned minus seks. "
            f"{mark('q3')}Tre x delt på x er tre. {mark('m3')}Tre ganger x minus to er tre x minus seks, "
            f"{mark('r3')}og resten blir null."
        ):
            self.wait_until_bookmark("q2")
            self.play(FadeIn(quotient[1], shift=LEFT * 0.1))
            self.wait_until_bookmark("m2")
            self.play(Write(div[3]), Create(lines[1]))
            self.wait_until_bookmark("r2")
            self.play(Write(div[4]))
            self.wait_until_bookmark("q3")
            self.play(FadeIn(quotient[2], shift=LEFT * 0.1))
            self.wait_until_bookmark("m3")
            self.play(Write(div[5]), Create(lines[2]))
            self.wait_until_bookmark("r3")
            self.play(Write(div[6]), Create(rest_box))
        with self.voiceover(
            f"{mark('concl')}Resten er null, så polynomet er lik divisor ganger kvotient. Det er nettopp Guris "
            "faktorisering."
        ):
            self.wait_until_bookmark("concl")
            self.play(Write(concl), run_time=2)
        self.clear()

        # Division 2: by 2x² + 7x + 3.
        self.heading(5)
        rows = [
            ["(2x^3", "+3x^2", "-11x", r"-6\rlap{$)$}"],
            ["-(2x^3", "+7x^2", r"+3x\rlap{$)$}"],
            ["", "-4x^2", "-14x", "-6"],
            ["", "-(-4x^2", "-14x", r"-6\rlap{$)$}"],
            ["", "", "", "0"],
        ]
        div = long_division(rows, (r"\hphantom{)}\ :\ (2x^2 + 7x + 3) = ", "x", "-2"), font_size=44, row_height=0.7)
        fit(div, 12.6).move_to(UP * 0.7)
        quotient = div[0][1:]
        for q in quotient:
            q.set_color(ACCENT)
        lines = [underline(div[i]) for i in (1, 3)]
        rest_box = SurroundingRectangle(div[4], color=ACCENT, buff=0.14, corner_radius=0.06)
        concl = MathTex(r"\text{Rest } 0\text{:}\quad", r"2x^3 + 3x^2 - 11x - 6 = (2x^2 + 7x + 3)(x - 2)", font_size=40)
        concl[0].set_color(MUTED)
        fit(concl, 12.6).to_edge(DOWN, buff=1.25)
        both = MathTex(r"\text{Begge divisjonene viser at faktoriseringen er riktig.}", font_size=40, color=ACCENT)
        both.to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Nå deler vi på andregradsfaktoren. "
            f"{mark('q1')}Igjen ser du bare på leddene med høyest grad: to x i tredje delt på to x i andre er x. "
            f"{mark('m1')}x ganger hele divisoren er to x i tredje pluss sju x i andre pluss tre x. {mark('r1')}Trekk "
            "fra, og du får minus fire x i andre minus fjorten x. Ta ned minus seks."
        ):
            self.play(Write(div[0][0]), run_time=1.5)
            self.wait_until_bookmark("q1")
            self.play(FadeIn(quotient[0], shift=LEFT * 0.1))
            self.wait_until_bookmark("m1")
            self.play(Write(div[1]), Create(lines[0]))
            self.wait_until_bookmark("r1")
            self.play(Write(div[2]))
        with self.voiceover(
            f"{mark('q2')}Minus fire x i andre delt på to x i andre er minus to. {mark('m2')}Minus to ganger "
            f"divisoren er nøyaktig det som står igjen, {mark('r2')}så resten blir null her også. "
            f"{mark('concl')}Polynomet er altså andregradsfaktoren ganger x minus to. {mark('both')}Begge "
            "divisjonene viser at faktoriseringen er riktig. Skriv alltid hva rest null betyr, for det er "
            "forklaringen oppgaven spør etter."
        ):
            self.wait_until_bookmark("q2")
            self.play(FadeIn(quotient[1], shift=LEFT * 0.1))
            self.wait_until_bookmark("m2")
            self.play(Write(div[3]), Create(lines[1]))
            self.wait_until_bookmark("r2")
            self.play(Write(div[4]), Create(rest_box))
            self.wait_until_bookmark("concl")
            self.play(Write(concl), run_time=2)
            self.wait_until_bookmark("both")
            self.play(FadeIn(both, shift=UP * 0.1))
        self.clear()

    # --- 6 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(6)
        rule = fit(MathTex(*RULE, font_size=60), 11.5).shift(UP * 1.6)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Del leddene med høyest grad, gang tilbake og trekk fra", font_size=28),
            Text("2. Bytt fortegn på alle leddene du trekker fra", font_size=28),
            Text("3. Skriv et ledd med 0 foran når en potens mangler", font_size=28),
            Text("4. Sjekk: divisor · kvotient + rest skal gi polynomet", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(box, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Kort oppsummert: Del leddene med høyest grad, gang tilbake og trekk fra, til det som er igjen, har "
            "lavere grad enn divisoren. Det er resten. Bytt fortegn på alle leddene du trekker fra, og skriv et "
            "ledd med null foran når en potens mangler. Sjekk til slutt at divisor ganger kvotient pluss rest gir "
            f"polynomet. {mark('more')}Vil du øve mer, finner "
            "du oppgaver med hint og løsningsforslag på Enkel Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(rule))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
