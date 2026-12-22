"""Omvendt proporsjonale størrelser · Matematikk 1P · Proporsjonalitet.

Content: server/knowledge_base/1p/proporsjonalitet/omvendt-proporsjonale-storrelser.md, rule «Omvendt
proporsjonale størrelser», with the rule «Graf» and the nøkkelpunkter on testing a table, typical examples
and drawing a smooth curve.
Exam task: Eksamen 1P vår 2026 (MAT1019, LK20), del 1, oppgave 4, Utdanningsdirektoratet, PDF page 14
(bokmål). The video shows the original table (antall personer 10, 20, _ and pris per person 600, _, 100).
The solutions are our own. Every number was checked with sympy: hytte 2400/n gives 2400, 1200, 800, 600,
400, 300 for n = 1, 2, 3, 4, 6, 8, each n · 2400/n = 2400, 2 · 1200 = 4 · 600 = 8 · 300 = 2400, 1200/2 = 600,
2400/3 = 800; x · y = k solved for y gives k/x; kjøretur 80 · 3 = 240, 240/60 = 4, 240/120 = 2, 240/40 = 6,
and the wrong «halv fart, halv tid» 3 · 40/80 = 1,5; table 3 · 20 = 6 · 10 = 10 · 6 = 60, 60/12 = 5;
1 · 10, 2 · 8, 3 · 6 = 10, 16, 18; y = 12/x through (1, 12), (2, 6), (3, 4), (4, 3), (6, 2), (12, 1),
drops 12 − 6 = 6 and 3 − 2 = 1, the straight line from (2, 6) to (4, 3) gives (6 + 3)/2 = 4,5 at x = 3,
12/x = 0 has no solution; exam: k = 10 · 600 = 6000, 6000/20 = 300 (= 600/2), 6000/100 = 60,
20 · 300 = 60 · 100 = 6000.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 uv run manim -ql scenes/1p/omvendt-proporsjonale-storrelser/omvendt_proporsjonale_storrelser.py OmvendtProporsjonale
Final:                 ./render.sh scenes/1p/omvendt-proporsjonale-storrelser/omvendt_proporsjonale_storrelser.py OmvendtProporsjonale final
"""

import numpy as np
from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, AXIS, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

RULE = r"x \cdot y = k"
TITLE = "Hva er omvendt proporsjonalitet? | 1P matematikk"  # the default «Hva er omvendt proporsjonale størrelser?» reads stiff
TOPIC_URL = "enkellaering.no/pensum/1p/proporsjonalitet/omvendt-proporsjonale-storrelser"
AGENDA = [
    "Hva er omvendt proporsjonalitet?",
    "Finn k og regn ut",
    "Test en tabell",
    "Grafen er en hyperbel",
    "Vanlige feil",
    "Ekte eksamensoppgave",
    "Oppsummering",
]
RENT = 2400  # the cabin in the intro and in chapter 1


def mark(text: str) -> str:
    return f"<bookmark mark='{text}'/>"


def fit(m: Mobject, width: float) -> Mobject:
    if m.width > width:
        m.width = width
    return m


def lines(*texts: str, font_size: int = 26, color=FG, buff: float = 0.14) -> VGroup:
    return VGroup(*(Text(t, font_size=font_size, color=color) for t in texts)).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def table(rows: list[list], widths: list[float], height: float = 0.75, font_size: int = 28) -> tuple[VGroup, VGroup]:
    """An exam-style table with a grey first column. A cell is a str, a Mobject, or None for a blank cell.

    Returns (grid, texts): grid[r][c] is the cell's Rectangle, texts[r] the row's filled cells in order.
    Move them together: VGroup(grid, texts).
    """
    grid, texts = VGroup(), VGroup()
    lefts = np.cumsum([0, *widths[:-1]])
    for r, row in enumerate(rows):
        cells, filled = VGroup(), VGroup()
        for c, item in enumerate(row):
            cell = Rectangle(width=widths[c], height=height, stroke_color=AXIS, stroke_width=2)
            cell.move_to([lefts[c] + widths[c] / 2, -r * height, 0])
            if c == 0:
                cell.set_fill(LINE, 1)
            cells.add(cell)
            if item is None:
                continue
            m = item if isinstance(item, Mobject) else Text(item, font_size=font_size)
            m.move_to(cell)
            if c == 0 and not isinstance(item, MathTex):
                m.align_to(cell, LEFT).shift(RIGHT * 0.2)  # row names read from the left, as on the exam
            filled.add(m)
        grid.add(cells)
        texts.add(filled)
    return grid, texts


def arc(a: Mobject, b: Mobject, label: str, above: bool) -> VGroup:
    """A curved arrow from cell a to cell b with «· 2» or «: 2», above or below the table."""
    if above:
        arrow = CurvedArrow(a.get_top() + UP * 0.05, b.get_top() + UP * 0.05, angle=-TAU / 5, color=ACCENT)
        text = MathTex(label, font_size=42, color=ACCENT).next_to(arrow, UP, 0.08)
    else:
        arrow = CurvedArrow(a.get_bottom() + DOWN * 0.05, b.get_bottom() + DOWN * 0.05, angle=TAU / 5, color=ACCENT)
        text = MathTex(label, font_size=42, color=ACCENT).next_to(arrow, DOWN, 0.08)
    return VGroup(arrow, text)


def split(bar: Rectangle, n: int) -> VGroup:
    """The rent bar cut into n equal parts, each labelled with what one person pays."""
    w = bar.width / n
    left, half = bar.get_left(), UP * bar.height / 2
    cuts = VGroup(*(Line(left + RIGHT * w * i + half, left + RIGHT * w * i - half, color=FG, stroke_width=3)
                    for i in range(1, n)))
    size = {1: 34, 2: 32, 4: 28, 8: 24}[n]
    text = f"{RENT // n} kr" if n < 8 else str(RENT // n)
    labels = VGroup(*(Text(text, font_size=size).move_to(left + RIGHT * w * (i + 0.5)) for i in range(n)))
    return VGroup(cuts, labels)


def hyperbola_axes(x_length: float = 5.6, y_length: float = 5.2) -> Axes:
    return Axes(
        x_range=[0, 13, 1], y_range=[0, 13, 1], x_length=x_length, y_length=y_length,
        axis_config={"color": AXIS, "include_numbers": True, "font_size": 20,
                     "decimal_number_config": {"num_decimal_places": 0}},
    )


def paper(axes: Axes) -> VGroup:
    """Light graph paper behind the hyperbola, one square per unit."""
    return VGroup(
        *(Line(axes.c2p(x, 0), axes.c2p(x, 13)) for x in range(1, 14)),
        *(Line(axes.c2p(0, y), axes.c2p(13, y)) for y in range(1, 14)),
    ).set_stroke(LINE, 1.5)


def dot(axes: Axes, x: float, y: float, color=ACCENT) -> Dot:
    return Dot(axes.c2p(x, y), radius=0.09, color=color)


class OmvendtProporsjonale(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.find_k()
        self.test_table()
        self.graph()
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

    # --- intro: a cabin rent shared by more and more people, then the agenda --------------------

    def intro(self):
        head = Text(f"Hytte for en helg: {RENT} kr", font_size=32, weight=BOLD).move_to([-3.4, 2.6, 0])
        bar = Rectangle(width=5.8, height=1.0, stroke_color=FG, stroke_width=3, fill_color=FILL, fill_opacity=1)
        bar.move_to([-3.4, 1.4, 0])
        parts = {n: split(bar, n) for n in (1, 2, 4, 8)}
        who = {1: "1 person: 2400 kr", 2: "2 personer: 1200 kr hver", 4: "4 personer: 600 kr hver",
               8: "8 personer: 300 kr hver"}
        captions = {n: Text(t, font_size=28).move_to([-3.4, 0.4, 0]) for n, t in who.items()}
        products = MathTex(r"2 \cdot 1200 = 4 \cdot 600 = 8 \cdot 300 = 2400", font_size=38).move_to([-3.4, -0.9, 0])
        fit(products, 6.2)
        half = Text("Dobbelt så mange, halvparten hver", font_size=28, color=ACCENT).move_to([-3.4, -2.0, 0])

        title = VGroup(Text("Omvendt proporsjonale", font_size=56, weight=BOLD),
                       Text("størrelser", font_size=56, weight=BOLD)).arrange(DOWN, buff=0.15)
        fit(title, 6.2)
        sub = Text("Matematikk 1P · Proporsjonalitet", font_size=26, color=MUTED)
        formula = MathTex(RULE, font_size=64)
        card = SurroundingRectangle(formula, color=ACCENT, buff=0.3, corner_radius=0.12,
                                    fill_color=FILL, fill_opacity=0.35)
        right = VGroup(title, sub, VGroup(card, formula)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(head, bar, parts[1], captions[1], right, brand)

        with self.voiceover(
            "En hytte koster to tusen fire hundre kroner for en helg, og leia deles likt. "
            f"{mark('two')}Er dere to, betaler hver tolv hundre kroner. {mark('four')}Er dere fire, betaler hver "
            f"seks hundre. {mark('eight')}Og er dere åtte, bare tre hundre. {mark('prod')}Antall personer ganger "
            f"pris per person blir to tusen fire hundre hver gang. {mark('half')}Dobbelt så mange personer gir "
            f"halvparten så mye per person. {mark('card')}Da sier vi at de to størrelsene er omvendt proporsjonale."
        ):
            shown = 1
            for n, name in ((2, "two"), (4, "four"), (8, "eight")):
                self.wait_until_bookmark(name)
                self.play(FadeOut(parts[shown]), FadeTransform(captions[shown], captions[n]), run_time=0.5)
                self.play(Create(parts[n][0]), FadeIn(parts[n][1]), run_time=0.8)
                shown = n
            self.wait_until_bookmark("prod")
            self.play(Write(products), run_time=1.5)
            self.wait_until_bookmark("half")
            self.play(FadeIn(half, shift=UP * 0.15), run_time=0.8)
            self.wait_until_bookmark("card")
            self.play(Circumscribe(card, color=ACCENT, fade_out=True), run_time=1.5)

        # The agenda: times come from the previous render (see enkel/chapters.py).
        names = VGroup(*(Text(t, font_size=30) for t in AGENDA)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        times = VGroup()
        for name, t in zip(names, AGENDA):
            shown_time = self.chapters.shown(t)
            time = Text(shown_time or "–:––", font_size=30, color=ACCENT if shown_time else LINE).next_to(name, LEFT, 0.45)
            times.add(time.align_to(name[0], DOWN))  # on the baseline: each title starts with a capital
        agenda_head = Text("I denne videoen", font_size=28, color=MUTED)
        agenda = fit(VGroup(agenda_head, VGroup(times, names)).arrange(DOWN, aligned_edge=LEFT, buff=0.45), 6.3)
        agenda.move_to(RIGHT * 3.5)
        rows = [VGroup(tm, nm) for tm, nm in zip(times, names)]
        with self.voiceover(
            f"Vi ser på {mark('r1')}hva omvendt proporsjonalitet er, {mark('r2')}hvordan du finner k og regner ut, "
            f"{mark('r3')}og hvordan du tester en tabell. {mark('r4')}Så tegner vi grafen, {mark('r5')}tar de "
            f"vanligste feilene, {mark('r6')}løser en ekte eksamensoppgave {mark('r7')}og oppsummerer."
        ):
            self.play(
                FadeOut(VGroup(head, bar, parts[8], captions[8], products, half, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(agenda_head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · hva er omvendt proporsjonalitet ---------------------------------------------------

    def what_it_is(self):
        self.section(1)
        counts = [1, 2, 3, 4, 6, 8]
        grid, texts = table(
            [["Antall personer", *map(str, counts)],
             ["Pris per person (kr)", *(str(RENT // n) for n in counts)],
             ["Personer · pris", *([None] * len(counts))]],
            [4.1] + [1.3] * len(counts), height=0.8, font_size=30,
        )
        VGroup(grid, texts).move_to(UP * 0.3)
        products = VGroup(*(Text(str(RENT), font_size=30, color=ACCENT).move_to(grid[2][c]) for c in range(1, 7)))
        double = arc(grid[0][2], grid[0][4], r"\cdot 2", above=True)
        halve = arc(grid[1][2], grid[1][4], r":\,2", above=False)
        triple = arc(grid[0][1], grid[0][3], r"\cdot 3", above=True)
        third = arc(grid[1][1], grid[1][3], r":\,3", above=False)
        with self.voiceover(
            f"Vi setter hytteleia opp i en tabell. {mark('persons')}Øverst står antall personer, {mark('prices')}og "
            f"under står hva hver person betaler. {mark('double')}Se på to og fire personer. Antallet dobles, "
            f"{mark('halve')}og prisen halveres, fra tolv hundre til seks hundre. {mark('triple')}Fra én til tre "
            f"personer tredobles antallet, {mark('third')}og prisen blir en tredel så stor: åtte hundre. "
            f"{mark('prod')}Gang sammen tallene i hver kolonne. Én ganger to tusen fire hundre, to ganger tolv hundre, "
            f"tre ganger åtte hundre. {mark('same')}Svaret er to tusen fire hundre hver gang."
        ):
            self.play(Create(grid[:2]), run_time=1)  # the product row comes later: the arcs below need its room
            self.wait_until_bookmark("persons")
            self.play(FadeIn(texts[0]), run_time=0.8)
            self.wait_until_bookmark("prices")
            self.play(FadeIn(texts[1]), run_time=0.8)
            self.wait_until_bookmark("double")
            self.play(Create(double[0]), FadeIn(double[1]), run_time=0.8)
            self.wait_until_bookmark("halve")
            self.play(Create(halve[0]), FadeIn(halve[1]), run_time=0.8)
            self.wait_until_bookmark("triple")
            self.play(FadeOut(double, halve), Create(triple[0]), FadeIn(triple[1]), run_time=0.8)
            self.wait_until_bookmark("third")
            self.play(Create(third[0]), FadeIn(third[1]), run_time=0.8)
            self.wait_until_bookmark("prod")
            self.play(FadeOut(triple, third), Create(grid[2]), FadeIn(texts[2]), run_time=0.8)
            self.play(LaggedStart(*(FadeIn(p, shift=DOWN * 0.1) for p in products[:3]), lag_ratio=0.6), run_time=2.4)
            self.wait_until_bookmark("same")
            self.play(LaggedStart(*(FadeIn(p, shift=DOWN * 0.1) for p in products[3:]), lag_ratio=0.3), run_time=1)
            self.play(Create(SurroundingRectangle(VGroup(*grid[2][1:]), color=ACCENT, buff=0.05)))
        self.clear()

        self.heading(1)
        rule = MathTex(r"x \cdot y = k", r"\quad\Leftrightarrow\quad", r"y = \frac{k}{x}", font_size=80)
        rule.move_to(UP * 1.7)
        box = SurroundingRectangle(rule, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        hytte = VGroup(
            Text("x = antall personer", font_size=30),
            Text("y = pris per person", font_size=30),
            Text(f"k = {RENT} kr, leia som deles", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(DOWN * 0.55)
        hytte[2].set_color(ACCENT)
        fixed = VGroup(
            Text("Noe er alltid fast:", font_size=26, color=MUTED),
            Text("en leie som deles  ·  en strekning du kjører  ·  en jobb som deles på flere", font_size=26),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.6)
        fit(fixed, config.frame_width - 1.2)
        with self.voiceover(
            f"{mark('rule')}Dette er omvendt proporsjonalitet: to størrelser x og y er omvendt proporsjonale når "
            f"produktet x ganger y alltid er det samme tallet. Det tallet kaller vi k. {mark('solve')}Deler du på x "
            f"på begge sider, får du y er lik k delt på x. {mark('hytte')}For hytta er x antall personer, y er pris "
            f"per person, og k er to tusen fire hundre, selve leia. {mark('fixed')}Legg merke til at noe er fast. "
            "Det kan være en leie som deles, en strekning du kjører, eller en jobb som deles på flere arbeidere."
        ):
            self.wait_until_bookmark("rule")
            self.play(FadeIn(box), Write(rule[0]), run_time=1.5)
            self.wait_until_bookmark("solve")
            self.play(FadeIn(rule[1]), Write(rule[2]), run_time=1.5)
            self.wait_until_bookmark("hytte")
            self.play(LaggedStart(*(FadeIn(h, shift=RIGHT * 0.15) for h in hytte), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("fixed")
            self.play(FadeIn(fixed), run_time=1)
        self.clear()

    # --- 2 · finn k og regn ut ----------------------------------------------------------------

    def find_k(self):
        self.section(2)
        given = Text("En kjøretur tar 3 timer når farten er 80 km/h.", font_size=30).to_edge(UP, buff=1.3)
        grid, texts = table(
            [["Fart (km/h)", "80", "60", "120"], ["Tid (timer)", "3", None, None]],
            [2.8, 1.5, 1.5, 1.5], height=0.8, font_size=30,
        )
        VGroup(grid, texts).next_to(given, DOWN, 0.45)
        four = Text("4", font_size=30, color=ACCENT).move_to(grid[1][2])
        two = Text("2", font_size=30, color=ACCENT).move_to(grid[1][3])
        k = VGroup(MathTex(r"k = 80 \cdot 3 = 240", font_size=46),
                   Text("strekningen i km", font_size=24, color=MUTED)).arrange(RIGHT, buff=0.4)
        formula = MathTex(r"\text{tid} = \frac{240}{\text{fart}}", font_size=46)
        sums = VGroup(MathTex(r"\frac{240}{60} =", "4", font_size=46),
                      MathTex(r"\frac{240}{120} =", "2", font_size=46)).arrange(RIGHT, buff=1.2)
        steps = VGroup(VGroup(k, formula).arrange(RIGHT, buff=1.0), sums).arrange(DOWN, buff=0.45).next_to(grid, DOWN, 0.45)
        check = Text("Lavere fart, lengre tid. Høyere fart, kortere tid.", font_size=26, color=ACCENT)
        check.to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Et nytt eksempel. En kjøretur tar tre timer når farten er åtti kilometer i timen. "
            f"{mark('q')}Hvor lang tid tar turen med seksti kilometer i timen? {mark('fixed')}Strekningen er den samme, "
            f"så fart ganger tid er fast. {mark('k')}Du finner k ved å gange tallene i paret du kjenner. Åtti ganger "
            f"tre er to hundre og førti. Det er lengden på turen i kilometer. {mark('formula')}Da er tiden to hundre "
            f"og førti delt på farten. {mark('sixty')}Med seksti kilometer i timen tar turen to hundre og førti delt på "
            f"seksti, altså fire timer. {mark('fast')}Med hundre og tjue kilometer i timen tar den to timer. "
            f"{mark('check')}Sjekk alltid at svaret gir mening: lavere fart gir lengre tid."
        ):
            self.play(FadeIn(given), run_time=0.8)
            self.wait_until_bookmark("q")
            self.play(Create(grid), FadeIn(texts), run_time=1.2)
            self.play(Indicate(grid[1][2], color=ACCENT), run_time=0.8)
            self.wait_until_bookmark("k")
            self.play(Write(k[0]), run_time=1.4)
            self.play(FadeIn(k[1]), run_time=0.6)
            self.wait_until_bookmark("formula")
            self.play(Write(formula), run_time=1.2)
            self.wait_until_bookmark("sixty")
            self.play(Write(sums[0]), run_time=1.2)
            self.play(TransformFromCopy(sums[0][1], four), run_time=0.8)
            self.wait_until_bookmark("fast")
            self.play(Write(sums[1]), run_time=1.2)
            self.play(TransformFromCopy(sums[1][1], two), run_time=0.8)
            self.wait_until_bookmark("check")
            self.play(FadeIn(check), run_time=0.8)
        self.clear()

    # --- 3 · test en tabell ---------------------------------------------------------------------

    def test_table(self):
        self.section(3)
        grid, texts = table(
            [[MathTex("x", font_size=36), "3", "6", "10"], [MathTex("y", font_size=36), "20", "10", "6"],
             [MathTex(r"x \cdot y", font_size=36), None, None, None]],
            [1.8, 1.5, 1.5, 1.5], height=0.8, font_size=30,
        )
        VGroup(grid, texts).move_to(LEFT * 3.0 + UP * 0.9)
        products = VGroup(*(Text("60", font_size=30, color=ACCENT).move_to(grid[2][c]) for c in range(1, 4)))
        sums = VGroup(*(MathTex(t, font_size=40) for t in (r"3 \cdot 20 = 60", r"6 \cdot 10 = 60", r"10 \cdot 6 = 60")))
        sums.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.6 + UP * 1.3)
        same = Text("Likt hver gang, så k = 60", font_size=28, color=ACCENT).next_to(sums, DOWN, 0.5)
        formula = MathTex(r"y = \frac{60}{x}", font_size=60)
        formula_box = SurroundingRectangle(formula, color=ACCENT, buff=0.25, corner_radius=0.1)
        new = MathTex(r"x = 12: \quad y = \frac{60}{12} = 5", font_size=44)
        VGroup(VGroup(formula_box, formula), new).arrange(RIGHT, buff=1.2).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            f"{mark('q')}Hvordan ser du om en tabell viser omvendt proporsjonale størrelser? {mark('mult')}Gang x og y "
            f"for hvert par. Tre ganger tjue er seksti, {mark('m2')}seks ganger ti er seksti, {mark('m3')}og ti ganger "
            f"seks er også seksti. {mark('same')}Produktet er det samme hver gang. Da er størrelsene omvendt "
            f"proporsjonale, og k er seksti. {mark('formula')}Sammenhengen er y er lik seksti delt på x. "
            f"{mark('new')}Nå kan du finne nye verdier. Er x tolv, er y seksti delt på tolv, altså fem."
        ):
            self.play(Create(grid), FadeIn(texts), run_time=1.2)
            for i, name in enumerate(("mult", "m2", "m3")):
                self.wait_until_bookmark(name)
                self.play(Write(sums[i]), FadeIn(products[i], shift=DOWN * 0.1), run_time=1)
            self.wait_until_bookmark("same")
            self.play(FadeIn(same), Create(SurroundingRectangle(VGroup(*grid[2][1:]), color=ACCENT, buff=0.05)))
            self.wait_until_bookmark("formula")
            self.play(Write(formula), Create(formula_box), run_time=1.2)
            self.wait_until_bookmark("new")
            self.play(Write(new), run_time=1.5)
        self.clear()

    # --- 4 · grafen -----------------------------------------------------------------------------

    def graph(self):
        self.section(4)
        axes = hyperbola_axes().shift(LEFT * 3.3 + DOWN * 0.45)
        grid = paper(axes)
        zero = MathTex("0", font_size=20).next_to(axes.c2p(0, 0), DL, 0.1)
        curve = axes.plot(lambda x: 12 / x, x_range=[12 / 12.6, 12.6], color=FG, stroke_width=5)
        xs = [1, 2, 3, 4, 6]
        pts = VGroup(*(dot(axes, x, 12 / x) for x in xs))
        values, values_text = table(
            [[MathTex("x", font_size=34), *map(str, xs)], [MathTex("y", font_size=34), *(str(12 // x) for x in xs)]],
            [0.9] + [0.85] * len(xs), height=0.65, font_size=28,
        )
        name = MathTex(r"y = \frac{12}{x}", font_size=48)
        right = VGroup(name, VGroup(values, values_text)).arrange(DOWN, buff=0.35)
        right.align_to([1.2, 0, 0], LEFT).to_edge(UP, buff=1.25)
        drop6 = VGroup(DashedLine(axes.c2p(1, 12), axes.c2p(2, 12), color=ACCENT, dash_length=0.08),
                       DashedLine(axes.c2p(2, 12), axes.c2p(2, 6), color=ACCENT, dash_length=0.08))
        drop6_label = Text("−6", font_size=22, color=ACCENT).next_to(drop6[1], RIGHT, 0.1)
        drop1 = VGroup(DashedLine(axes.c2p(4, 3), axes.c2p(6, 3), color=ACCENT, dash_length=0.08),
                       DashedLine(axes.c2p(6, 3), axes.c2p(6, 2), color=ACCENT, dash_length=0.08))
        drop1_label = Text("−1", font_size=22, color=ACCENT).next_to(drop1[1], RIGHT, 0.1)
        notes = VGroup(
            Text("Fra x = 1 til 2: faller 6", font_size=26),
            Text("Fra x = 4 til 6: faller bare 1", font_size=26),
            Text("Treffer aldri aksene", font_size=26, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(right, DOWN, 0.5).align_to(right, LEFT)
        with self.voiceover(
            f"{mark('table')}Slik ser grafen ut. Vi tar y er lik tolv delt på x, og regner ut noen punkter: "
            f"{mark('p1')}én og tolv, to og seks, tre og fire, fire og tre, og seks og to. {mark('curve')}Gjennom "
            f"punktene går en krum kurve. Den kalles en hyperbel. {mark('fast')}Den synker raskt i starten. Fra x er "
            f"lik én til to faller den seks. {mark('slow')}Men fra fire til seks faller den bare én. {mark('axes')}"
            "Grafen treffer aldri x-aksen, for tolv delt på x blir aldri null. Og den treffer aldri y-aksen, for du "
            "kan ikke dele på null."
        ):
            self.play(FadeIn(grid), Create(axes), FadeIn(zero), run_time=1.2)
            self.wait_until_bookmark("table")
            self.play(Write(name), Create(values), FadeIn(values_text), run_time=1.2)
            self.wait_until_bookmark("p1")
            self.play(LaggedStart(*(GrowFromCenter(p) for p in pts), lag_ratio=0.5), run_time=3)
            self.wait_until_bookmark("curve")
            self.play(Create(curve), run_time=2)
            self.wait_until_bookmark("fast")
            self.play(Create(drop6), FadeIn(drop6_label), FadeIn(notes[0]), run_time=1)
            self.wait_until_bookmark("slow")
            self.play(Create(drop1), FadeIn(drop1_label), FadeIn(notes[1]), run_time=1)
            self.wait_until_bookmark("axes")
            self.play(FadeIn(notes[2]), run_time=0.8)
            self.play(Indicate(axes.x_axis, color=ACCENT), Indicate(axes.y_axis, color=ACCENT), run_time=1.2)

        straight = Line(axes.c2p(2, 6), axes.c2p(4, 3), color=RED, stroke_width=4)
        wrong_dot, right_dot = dot(axes, 3, 4.5, color=RED), dot(axes, 3, 4, color=GREEN)
        careful = VGroup(
            Text("Rett strek ved x = 3: 4,5", font_size=26, color=RED),
            VGroup(Text("Riktig:", font_size=26, color=GREEN), MathTex(r"\frac{12}{3} = 4", font_size=40, color=GREEN))
            .arrange(RIGHT, buff=0.2),
            Text("Trekk en jevn kurve.", font_size=26),
            Text("Start ved minste verdi som gir", font_size=26),
            Text("mening, som 1 person, ikke x = 0.", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(right, DOWN, 0.5).align_to(right, LEFT)
        with self.voiceover(
            f"Pass på når du tegner. {mark('line')}Trekker du en rett strek mellom to og seks og fire og tre, får du "
            f"fire komma fem når x er tre. {mark('right')}Men tolv delt på tre er fire. Kurven ligger under streken. "
            f"{mark('smooth')}Regn ut mange punkter og trekk en jevn kurve gjennom dem. {mark('start')}Og ikke start "
            "i x er lik null. Start ved den minste verdien som gir mening, for eksempel én person."
        ):
            self.play(FadeOut(notes, drop6, drop6_label, drop1, drop1_label), run_time=0.6)
            self.wait_until_bookmark("line")
            self.play(Create(straight), run_time=1)
            self.play(GrowFromCenter(wrong_dot), FadeIn(careful[0]), run_time=0.8)
            self.wait_until_bookmark("right")
            self.play(GrowFromCenter(right_dot), FadeIn(careful[1]), Flash(right_dot, color=GREEN, line_length=0.15),
                      run_time=1)
            self.wait_until_bookmark("smooth")
            self.play(FadeIn(careful[2]), Indicate(curve, color=ACCENT, scale_factor=1), run_time=1.2)
            self.wait_until_bookmark("start")
            self.play(FadeIn(careful[3:]), run_time=0.8)
        self.clear()

    # --- 5 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(5)
        given = Text("80 km/h gir 3 timer. Hvor lang tid ved 40 km/h?", font_size=30, color=MUTED)
        given.to_edge(UP, buff=1.3)
        wrong = VGroup(
            Text("Feil", font_size=30, color=RED),
            Text("Halv fart, halv tid", font_size=30, color=RED),
            MathTex(r"\frac{3}{2} = 1{,}5 \text{ timer}", font_size=46, color=RED),
        ).arrange(DOWN, buff=0.4).move_to(LEFT * 3.5 + UP * 0.2)
        slower = Text("Saktere, men raskere fram?", font_size=26, color=RED).next_to(wrong, DOWN, 0.45)
        right = VGroup(
            Text("Riktig", font_size=30, color=GREEN),
            MathTex(r"k = 80 \cdot 3 = 240", font_size=46),
            MathTex(r"\frac{240}{40} = 6 \text{ timer}", font_size=46),
        ).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.5 + UP * 0.2)
        double = Text("Halv fart, dobbel tid", font_size=26, color=GREEN).next_to(right, DOWN, 0.45)
        tip = Text("Spør deg selv: skal den andre bli større eller mindre?", font_size=28).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Den vanligste feilen er å regne som om størrelsene var proporsjonale. "
            f"{mark('task')}Turen tar tre timer i åtti kilometer i timen. Hvor lang tid tar den i førti? "
            f"{mark('wrong')}Noen tenker: halv fart, halv tid. Det gir en og en halv time. {mark('why')}Men kjører du "
            f"saktere, må det jo ta lengre tid! {mark('right')}Strekningen er to hundre og førti kilometer, og to hundre "
            f"og førti delt på førti er seks timer. {mark('double')}Halv fart gir dobbel tid. {mark('tip')}Spør deg "
            "selv: skal den ene bli større eller mindre når den andre øker?"
        ):
            self.wait_until_bookmark("task")
            self.play(FadeIn(given), run_time=0.8)
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(wrong[0]), Write(wrong[1]), run_time=1)
            self.play(Write(wrong[2]), run_time=1)
            self.wait_until_bookmark("why")
            self.play(FadeIn(slower), Create(Cross(wrong[1:], stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("right")
            self.play(FadeIn(right[0]), Write(right[1]), run_time=1)
            self.play(Write(right[2]), run_time=1)
            self.play(Create(SurroundingRectangle(right[1:], color=GREEN, buff=0.2)))
            self.wait_until_bookmark("double")
            self.play(FadeIn(double), run_time=0.6)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

        self.heading(5)

        def product_table(pairs: list[tuple[int, int]], color) -> tuple[VGroup, VGroup, VGroup]:
            grid, texts = table(
                [[MathTex("x", font_size=34), *(str(a) for a, _ in pairs)],
                 [MathTex("y", font_size=34), *(str(b) for _, b in pairs)],
                 [MathTex(r"x \cdot y", font_size=34), None, None, None]],
                [1.5, 1.05, 1.05, 1.05], height=0.75, font_size=30,
            )
            products = VGroup(*(Text(str(a * b), font_size=30, color=color).move_to(grid[2][c])
                                for c, (a, b) in enumerate(pairs, 1)))
            return grid, texts, products

        bad_grid, bad_texts, bad_products = product_table([(1, 10), (2, 8), (3, 6)], RED)
        good_grid, good_texts, good_products = product_table([(3, 20), (6, 10), (10, 6)], GREEN)
        bad = VGroup(bad_grid, bad_texts, bad_products)
        good = VGroup(good_grid, good_texts, good_products)
        VGroup(bad, good).arrange(RIGHT, buff=1.3).move_to(UP * 0.45)
        bad_title = Text("y synker", font_size=28, color=MUTED).next_to(bad, UP, 0.35)
        good_title = Text("Fra kapittel 3", font_size=28, color=MUTED).next_to(good, UP, 0.35)
        bad_verdict = Text("Ulike: ikke omvendt proporsjonale", font_size=24, color=RED).next_to(bad, DOWN, 0.4)
        good_verdict = Text("Like: omvendt proporsjonale", font_size=24, color=GREEN).next_to(good, DOWN, 0.4)
        tip = Text("Det er produktet som avgjør, ikke at tallene synker.", font_size=28).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Den andre feilen er å tro at alle tabeller der y synker, viser omvendt proporsjonalitet. "
            f"{mark('table')}Her synker y fra ti til åtte til seks. {mark('mult')}Men produktene er ti, seksten og "
            f"atten. {mark('not')}De er ikke like, så størrelsene er ikke omvendt proporsjonale. {mark('good')}"
            f"Sammenlign med tabellen fra i stad, der produktet var seksti hver gang. {mark('tip')}Det er produktet "
            "som avgjør, ikke at tallene synker."
        ):
            self.wait_until_bookmark("table")
            self.play(Create(bad_grid), FadeIn(bad_texts), FadeIn(bad_title), run_time=1.2)
            self.wait_until_bookmark("mult")
            self.play(LaggedStart(*(FadeIn(p, shift=DOWN * 0.1) for p in bad_products), lag_ratio=0.5), run_time=1.5)
            self.wait_until_bookmark("not")
            self.play(FadeIn(bad_verdict), Create(Cross(bad_products, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("good")
            self.play(Create(good_grid), FadeIn(good_texts), FadeIn(good_title), run_time=1)
            self.play(FadeIn(good_products), FadeIn(good_verdict),
                      Create(SurroundingRectangle(good_products, color=GREEN, buff=0.15)), run_time=1)
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip))
        self.clear()

    # --- 6 · eksamensoppgave --------------------------------------------------------------------

    def exam_table(self) -> tuple[VGroup, VGroup]:
        """The table exactly as on the exam: 10, 20, _ persons and 600, _, 100 kroner."""
        price = VGroup(Text("Pris per person", font_size=26), Text("(kroner)", font_size=26)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08)
        return table(
            [["Antall personer", "10", "20", None], [price, "600", None, "100"]],
            [3.0, 1.8, 1.8, 1.8], height=0.9, font_size=28,
        )

    def exam_task(self):
        self.section(6)
        source = VGroup(
            Text("Eksamen 1P vår 2026 · Del 1 · Oppgave 4", font_size=28, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.12, aligned_edge=RIGHT).to_corner(UR, buff=0.45)
        grid, texts = self.exam_table()
        text = lines("Skriv av og fyll ut tabellen ovenfor slik at antall personer og pris per person blir",
                     "omvendt proporsjonale størrelser.")
        task = VGroup(VGroup(grid, texts), text).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        fit(task, config.frame_width - 2.2)
        frame = SurroundingRectangle(task, color=LINE, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).move_to(DOWN * 0.4)
        blanks = VGroup(grid[1][2], grid[0][3])
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1P våren 2026. "
            f"{mark('table')}Tabellen viser antall personer og pris per person. Ti personer betaler seks hundre "
            f"kroner hver. {mark('blank')}To av rutene er tomme. {mark('task')}Du skal fylle ut tabellen slik at "
            f"antall personer og pris per person blir omvendt proporsjonale. {mark('pause')}Sett gjerne videoen på "
            "pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("table")
            self.play(FadeIn(frame), Create(grid), FadeIn(texts), run_time=1.5)
            self.wait_until_bookmark("blank")
            self.play(*(Indicate(b, color=ACCENT, scale_factor=1.08) for b in blanks), run_time=1)
            self.wait_until_bookmark("task")
            self.play(Write(text), run_time=2)
        self.wait(1)
        self.clear()

        self.heading(6)
        grid, texts = self.exam_table()
        VGroup(grid, texts).move_to(UP * 1.75)
        p300 = Text("300", font_size=28, color=ACCENT).move_to(grid[1][2])
        p60 = Text("60", font_size=28, color=ACCENT).move_to(grid[0][3])
        k = VGroup(MathTex(r"k = 10 \cdot 600 = 6000", font_size=46),
                   Text("summen som deles", font_size=24, color=MUTED)).arrange(RIGHT, buff=0.4)
        c300 = MathTex(r"\frac{6000}{20} =", "300", r"\text{ kr}", font_size=46)
        c60 = MathTex(r"\frac{6000}{100} =", "60", r"\text{ personer}", font_size=46)
        calcs = VGroup(c300, c60).arrange(RIGHT, buff=1.2)
        half = Text("dobbelt så mange, halv pris", font_size=24, color=MUTED).next_to(c300, DOWN, 0.2)
        check = MathTex(r"20 \cdot 300 = 6000 \qquad 60 \cdot 100 = 6000", font_size=40, color=MUTED)
        VGroup(k, calcs, check).arrange(DOWN, buff=0.75).next_to(grid, DOWN, 0.6)
        half.next_to(c300, DOWN, 0.15)
        with self.voiceover(
            f"{mark('k')}Start med kolonnen der du kjenner begge tallene. Ti personer ganger seks hundre kroner er seks "
            f"tusen. Det er k, summen som deles. {mark('p20')}Med tjue personer er prisen seks tusen delt på tjue, "
            f"altså tre hundre kroner. {mark('half')}Det stemmer med regelen: dobbelt så mange personer, halv pris. "
            f"{mark('p100')}I siste kolonne kjenner du prisen, hundre kroner. Antall personer er seks tusen delt på "
            f"hundre, altså seksti. {mark('check')}Sjekk: tjue ganger tre hundre og seksti ganger hundre er begge "
            "seks tusen. Da er størrelsene omvendt proporsjonale."
        ):
            self.play(Create(grid), FadeIn(texts), run_time=1)
            self.wait_until_bookmark("k")
            self.play(Indicate(VGroup(grid[0][1], grid[1][1]), color=ACCENT, scale_factor=1.05), run_time=1)
            self.play(Write(k[0]), FadeIn(k[1]), run_time=1.4)
            self.wait_until_bookmark("p20")
            self.play(Write(c300), run_time=1.2)
            self.play(TransformFromCopy(c300[1], p300), run_time=0.8)
            self.wait_until_bookmark("half")
            self.play(FadeIn(half), run_time=0.6)
            self.wait_until_bookmark("p100")
            self.play(Write(c60), run_time=1.2)
            self.play(TransformFromCopy(c60[1], p60), run_time=0.8)
            self.wait_until_bookmark("check")
            self.play(Write(check), run_time=1.5)
            self.play(*(Create(SurroundingRectangle(c, color=GREEN, buff=0.04)) for c in (grid[1][2], grid[0][3])))
        self.clear()

    # --- 7 · oppsummering -----------------------------------------------------------------------

    def summary(self):
        self.section(7)
        f = MathTex(r"x \cdot y = k", r"\quad\Leftrightarrow\quad", r"y = \frac{k}{x}", font_size=64).shift(UP * 1.6)
        box = SurroundingRectangle(f, color=ACCENT, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        recap = VGroup(
            Text("1. Finn k ved å gange tallene i et kjent par", font_size=28),
            Text("2. Dobles den ene, halveres den andre", font_size=28),
            Text("3. Test en tabell: er x · y likt for alle parene?", font_size=28),
            Text("4. Grafen er en hyperbel som aldri treffer aksene", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(box, DOWN, 0.55)
        fit(recap, config.frame_width - 1.5)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1.0)
        with self.voiceover(
            "Kort oppsummert: to størrelser er omvendt proporsjonale når produktet x ganger y alltid er det samme "
            "tallet k. Da er y lik k delt på x. Du finner k ved å gange tallene i et par du kjenner. Dobles den ene, "
            "halveres den andre. Test en tabell ved å gange x og y for alle parene. Og grafen er en hyperbel, en jevn "
            "kurve som aldri treffer aksene. "
            f"{mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel Lærings "
            "pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(box), Write(f))
            self.play(LaggedStart(*(FadeIn(r, shift=RIGHT * 0.2) for r in recap), lag_ratio=0.5), run_time=2.5)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
