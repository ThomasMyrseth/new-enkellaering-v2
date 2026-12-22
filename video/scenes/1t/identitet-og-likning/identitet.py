"""Identitet · Matematikk 1T · Algebra · Identitet, likning, uttrykk og funksjon.

Content: server/knowledge_base/1t/algebra/identitet-og-likning.md, rule «Identitet» and the key point
«Et CAS-verktøy svarer «true» eller x = x når du ber det løse en identitet».
Exam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 6, Utdanningsdirektoratet, PDF page 16 (bokmål).
The KB's «eksamen-5» cites this task rewritten (Mia, (x − 3)²); the video copies the original text and
redraws its CAS box. The solution is our own. Every number was checked with sympy:
(x + 1)² − (x² + 2x + 1) expands to 0, and (x + 1)(x + 1) = x² + x + x + 1 = x² + 2x + 1;
for x = 0, 1, 2, 3: (x + 1)² = 1, 4, 9, 16, x² + 2x + 1 = 1, 4, 9, 16 and x² + 1 = 1, 2, 5, 10;
solveset((x + 1)² = x² + 1) = {0}, via x² + 2x + 1 = x² + 1 ⇔ 2x = 0 ⇔ x = 0;
solveset((x + 1)² = x² + 2x + 1) = ℝ, and both sides minus x² + 2x + 1 leave 0 = 0;
x + 1 = x ⇔ 1 = 0, solveset = ∅; exam: (x + 2)(x − 2) = x² − 2x + 2x − 4 = x² − 4,
solveset(x² − 4 = (x + 2)(x − 2)) = ℝ, x = 3 gives 9 − 4 = 5 and (3 + 2)(3 − 2) = 5,
and x² − 4 = 0 has the solutions −2 and 2.

The agenda shows chapter times from the previous render, so render twice (the second is free:
the audio is cached). The render log ends with the chapter list for the YouTube description.

Draft (silent, free):  DRAFT=1 ./render.sh scenes/1t/identitet-og-likning/identitet.py Identitet preview
With voice:            ./render.sh scenes/1t/identitet-og-likning/identitet.py Identitet
Final:                 ./render.sh scenes/1t/identitet-og-likning/identitet.py Identitet final
"""

from manim import *  # noqa: F403  (Manim scenes use the star import by convention)
from manim_voiceover import VoiceoverScene

from enkel.chapters import Chapters
from enkel.theme import ACCENT, FG, FILL, GREEN, LINE, MUTED, RED
from enkel.voice import VIDEO_DIR, speech_service

TITLE = "Hva er en identitet? | 1T matematikk"  # the default title would drop «en»
IDENT = ["(x + 1)^2", "=", "x^2 + 2x + 1"]  # true for every x
LIKN = ["(x + 1)^2", "=", "x^2 + 1"]  # true only for x = 0
TOPIC_URL = "enkellaering.no/pensum/1t/algebra/identitet-og-likning"
AGENDA = [
    "Identitet eller likning?",
    "Vis at det er en identitet",
    "Når du løser en identitet",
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


def under(line: Mobject, anchor: Mobject, sign: int, ref: int, buff=0.35) -> Mobject:
    """Put line below anchor with its part sign straight under anchor's part ref (an "=" or "⇔")."""
    line.next_to(anchor, DOWN, buff)
    return line.shift(RIGHT * (anchor[ref].get_x() - line[sign].get_x()))


def rule_card(font_size=30) -> VGroup:
    """The two definitions in a card: the picture of the rule in the intro and the summary."""
    rows = VGroup(
        MarkupText("<b>Identitet:</b>  sann for <b>alle</b> <i>x</i>", font_size=font_size),
        MarkupText("<b>Likning:</b>  sann for noen <i>x</i>", font_size=font_size, color=MUTED),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    card = SurroundingRectangle(rows, color=ACCENT, buff=0.35, corner_radius=0.12, fill_color=FILL, fill_opacity=0.35)
    return VGroup(card, rows)


def cas_box(eq: str, result: str, font_size=40) -> VGroup:
    """A CAS line as in the exam: the equality, and under it «Løs:» with the answer."""
    top = MathTex(eq, font_size=font_size)
    res = VGroup(
        Text("Løs:", font_size=round(font_size * 0.65), color=MUTED), MathTex(result, font_size=font_size)
    ).arrange(RIGHT, buff=0.25)
    rows = VGroup(top, res).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    top.shift(RIGHT * 0.3)
    frame = SurroundingRectangle(rows, color=FG, stroke_width=2, buff=0.35)
    return VGroup(frame, rows)


def tick() -> MathTex:
    return MathTex(r"\checkmark", font_size=44, color=ACCENT)


class Identitet(VoiceoverScene):
    def construct(self):
        self.set_speech_service(speech_service(type(self).__name__))
        self.chapters = Chapters(type(self).__name__, VIDEO_DIR)
        self.chapters.start("Intro", 0.0)
        self.intro()
        self.what_it_is()
        self.prove()
        self.solve_identity()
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

    # --- intro: put x = 2 into two equalities that look alike, then the agenda ------------------

    def intro(self):
        eq1 = MathTex(*IDENT, font_size=48).move_to(LEFT * 3.5 + UP * 1.5)
        eq2 = MathTex(*LIKN, font_size=48)
        eq2.next_to(eq1, DOWN, 1.5).shift(RIGHT * (eq1[1].get_x() - eq2[1].get_x()))
        v1 = under(MathTex("9", "=", "9", font_size=44, color=MUTED), eq1, 1, 1)
        v2 = under(MathTex("9", r"\neq", "5", font_size=44, color=MUTED), eq2, 1, 1)
        ok = tick().next_to(v1, RIGHT, 0.3)
        tag1 = Text("identitet", font_size=30, color=ACCENT).next_to(ok, RIGHT, 0.4)
        tag2 = Text("likning", font_size=30, color=ACCENT).next_to(v2, RIGHT, 0.4).align_to(tag1, LEFT)
        x2 = MathTex("x = 2", font_size=44, color=ACCENT).next_to(eq1, UP, 0.5)

        title = fit(Text("Identitet", font_size=72, weight=BOLD), 6.2)
        sub = Text("Matematikk 1T · Identitet og likning", font_size=26, color=MUTED)
        card = rule_card()
        right = VGroup(title, sub, card).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        brand = Text("Enkel Læring", font_size=24, color=ACCENT).to_corner(DR, buff=0.4)
        # On screen from the very first frame, so the video never opens on a blank page.
        self.add(eq1, eq2, right, brand)

        with self.voiceover(
            "Disse to likhetene ser nesten like ut. "
            f"{mark('x2')}Sett inn x lik to. {mark('v1')}Øverst blir venstre side tre i andre, altså ni. Høyre "
            "side blir fire pluss fire pluss én, også ni. "
            f"{mark('v2')}Nederst blir venstre side også ni, men høyre side blir fire pluss én, altså fem. "
            f"{mark('id')}Den øverste stemmer uansett hvilket tall du setter inn. Den kalles en identitet. "
            f"{mark('lk')}Den nederste stemmer bare for ett tall. Den er en likning. "
            f"{mark('card')}Forskjellen er viktig, og den kommer på eksamen."
        ):
            self.wait_until_bookmark("x2")
            self.play(FadeIn(x2, shift=DOWN * 0.15), run_time=0.6)
            self.wait_until_bookmark("v1")
            self.play(Write(v1), run_time=1.2)
            self.play(FadeIn(ok), run_time=0.4)
            self.wait_until_bookmark("v2")
            self.play(Write(v2), run_time=1.2)
            self.wait_until_bookmark("id")
            self.play(FadeIn(tag1, shift=LEFT * 0.2), Indicate(eq1, color=ACCENT, scale_factor=1.04))
            self.wait_until_bookmark("lk")
            self.play(FadeIn(tag2, shift=LEFT * 0.2))
            self.wait_until_bookmark("card")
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
            f"I denne videoen ser vi først {mark('r1')}forskjellen på en identitet og en likning. "
            f"{mark('r2')}Så viser vi at en likhet er en identitet, {mark('r3')}og ser hva som skjer når du "
            f"prøver å løse den. {mark('r4')}Vi tar de vanligste feilene, {mark('r5')}løser en ekte "
            f"eksamensoppgave, {mark('r6')}og oppsummerer til slutt."
        ):
            self.play(
                FadeOut(VGroup(eq1, eq2, v1, v2, ok, tag1, tag2, x2, brand)),
                right.animate.move_to(LEFT * 3.4),
                FadeIn(head, shift=LEFT * 0.2),
            )
            for i, row in enumerate(rows, 1):
                self.wait_until_bookmark(f"r{i}")
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        self.clear()

    # --- 1 · identitet eller likning: test x = 0, 1, 2, 3 in both ---------------------------------

    def what_it_is(self):
        self.section(1)
        ax, bx, xs = -1.7, 4.0, -5.6  # the "=" of column A, of column B, and the x labels
        head_a = MathTex(*IDENT, font_size=40)
        head_b = MathTex(*LIKN, font_size=40)
        head_a.shift(RIGHT * (ax - head_a[1].get_x()) + UP * 2.0)
        head_b.shift(RIGHT * (bx - head_b[1].get_x()) + UP * 2.0)
        divider = Line(UP * 2.45, DOWN * 2.3, color=LINE, stroke_width=3).set_x(1.1)
        values = [(1, 1, 1), (4, 4, 2), (9, 9, 5), (16, 16, 10)]  # (x + 1)², x² + 2x + 1, x² + 1
        rows = []
        for v, (left, a, b) in enumerate(values):
            y = 0.9 - 0.85 * v
            lab = MathTex(f"x = {v}", font_size=40, color=ACCENT).move_to([xs, y, 0])
            ra = MathTex(str(left), "=", str(a), font_size=42)
            ra.shift(RIGHT * (ax - ra[1].get_x()) + UP * (y - ra[1].get_y()))
            sign = "=" if left == b else r"\neq"
            rb = MathTex(str(left), sign, str(b), font_size=42, color=FG if left == b else MUTED)
            rb.shift(RIGHT * (bx - rb[1].get_x()) + UP * (y - rb[1].get_y()))
            ta = tick().move_to([ax + 1.4, y, 0])
            tb = tick().move_to([bx + 1.4, y, 0]) if left == b else VMobject()
            rows.append(VGroup(lab, ra, ta, rb, tb))
        tag_a = MarkupText("identitet: sann for alle <i>x</i>", font_size=28, color=ACCENT).move_to([ax - 0.3, -2.75, 0])
        tag_b = MarkupText("likning: sann bare for <i>x</i> = 0", font_size=28, color=ACCENT).move_to([bx, -2.75, 0])

        with self.voiceover(
            f"La oss teste de to likhetene med flere tall. {mark('x0')}Med x lik null blir begge sider i den "
            "øverste én. I den andre også: én i andre er én, og null pluss én er én. "
            f"{mark('x1')}Med x lik én blir det fire på begge sider i den første. I den andre er venstre side "
            f"fire, men høyre side bare to. {mark('x2')}Med x lik to {mark('x3')}og tre skjer det samme: i den "
            "første er sidene like, i den andre er de ikke."
        ):
            self.play(Write(head_a), Write(head_b), Create(divider), run_time=1.6)
            for v in range(4):
                self.wait_until_bookmark(f"x{v}")
                lab, ra, ta, rb, tb = rows[v]
                self.play(FadeIn(lab), Write(ra), Write(rb), run_time=1.0)
                self.play(FadeIn(ta), FadeIn(tb), run_time=0.4)

        col_a = SurroundingRectangle(VGroup(*(r[1:3] for r in rows)), color=ACCENT, buff=0.2, corner_radius=0.08)
        row_b = SurroundingRectangle(rows[0][3:], color=ACCENT, buff=0.15, corner_radius=0.08)
        with self.voiceover(
            f"{mark('id')}Den første likheten stemmer for alle x vi prøver, og faktisk for alle tall. Det kalles en "
            f"identitet. {mark('lk')}Den andre stemmer bare for x lik null. Det er en likning, og x lik null er "
            "løsningen."
        ):
            self.wait_until_bookmark("id")
            self.play(Create(col_a), FadeIn(tag_a, shift=UP * 0.15))
            self.wait_until_bookmark("lk")
            self.play(Create(row_b), FadeIn(tag_b, shift=UP * 0.15))
        self.clear()

        self.heading(1)
        items = [
            (MathTex("(x + 1)^2", font_size=44), "Uttrykk", "ingen likhetstegn"),
            (MathTex(*LIKN, font_size=44), "Likning", "sann for noen <i>x</i>"),
            (MathTex(*IDENT, font_size=44), "Identitet", "sann for alle <i>x</i>"),
        ]
        rows = VGroup()
        for i, (tex, name, desc) in enumerate(items):
            y = 1.5 - 1.5 * i
            tex.move_to([-6.2, y, 0], aligned_edge=LEFT)
            n = Text(name, font_size=32, weight=BOLD, color=ACCENT if i == 2 else FG).move_to([-0.3, y, 0], aligned_edge=LEFT)
            d = MarkupText(desc, font_size=28, color=MUTED).move_to([2.4, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(tex, n, d))
        with self.voiceover(
            "Tre ord er lette å blande her. "
            f"{mark('u')}x pluss én, i andre, alene er et uttrykk. Det har ikke noe likhetstegn, så det påstår "
            "ingenting og har ingen løsning. Du kan bare regne det om, eller regne ut verdien for en gitt x. "
            f"{mark('l')}Setter du to uttrykk lik hverandre, får du en likhet. Er den sann bare for noen x, er "
            "det en likning, og å løse den betyr å finne de x-ene. "
            f"{mark('i')}Er den sann for alle x, er det en identitet. Da er de to sidene samme uttrykk, bare "
            "skrevet på to måter."
        ):
            for key, row in zip("uli", rows):
                self.wait_until_bookmark(key)
                self.play(LaggedStart(*(FadeIn(p, shift=RIGHT * 0.2) for p in row), lag_ratio=0.3), run_time=1.2)
            self.play(Create(SurroundingRectangle(rows[2], color=ACCENT, buff=0.2, corner_radius=0.08)))
        self.clear()

    # --- 2 · vis at det er en identitet: regn om venstre side --------------------------------------

    def prove(self):
        self.section(2)
        task = VGroup(Text("Vis at", font_size=32, color=MUTED), MathTex(*IDENT, font_size=48)).arrange(RIGHT, buff=0.3)
        task.to_edge(UP, buff=1.3)
        l0 = MathTex("(x + 1)^2", "=", "(x + 1)(x + 1)", font_size=50).move_to(LEFT * 1.0 + UP * 0.6)
        l1 = under(MathTex("=", "x^2 + x + x + 1", font_size=50), l0, 0, 1)
        l2 = under(MathTex("=", "x^2 + 2x + 1", font_size=50), l1, 0, 0)
        ok = VGroup(tick(), Text("høyre side", font_size=28, color=ACCENT)).arrange(RIGHT, buff=0.2).next_to(l2, RIGHT, 0.5)
        note = Text("første kvadratsetning", font_size=28, color=MUTED)
        with self.voiceover(
            "Vi har bare prøvd fire tall. Det kan jo finnes et tall vi ikke har prøvd. "
            "Du viser en identitet ved å regne om den ene siden til den andre. "
            f"{mark('l0')}Start med venstre side. x pluss én, i andre, er x pluss én ganger x pluss én. "
            f"{mark('l1')}Gang ut: x ganger x er x i andre, så kommer x, og x en gang til, og én ganger én er én. "
            f"{mark('l2')}Samle de to x-ene, og du får x i andre pluss to x pluss én. "
            f"{mark('ok')}Det er høyre side. Sidene er samme uttrykk, så likheten er en identitet."
        ):
            self.play(FadeIn(task, shift=DOWN * 0.15))
            self.wait_until_bookmark("l0")
            self.play(Write(l0), run_time=1.4)
            self.wait_until_bookmark("l1")
            self.play(Write(l1), run_time=1.6)
            self.wait_until_bookmark("l2")
            self.play(Write(l2), run_time=1.2)
            self.wait_until_bookmark("ok")
            self.play(FadeIn(ok, shift=LEFT * 0.2), Create(SurroundingRectangle(l2[1], color=ACCENT, buff=0.12)))

        note.next_to(VGroup(l0, l2), DOWN, 0.8)
        with self.voiceover(
            f"{mark('kv')}Dette er første kvadratsetning. Alle kvadratsetningene er identiteter. Derfor kan du "
            "alltid bytte den ene siden med den andre når du forenkler eller faktoriserer."
        ):
            self.wait_until_bookmark("kv")
            self.play(FadeIn(note, shift=UP * 0.15))
        self.clear()

        self.heading(2)
        task2 = VGroup(Text("Løs likningen", font_size=32, color=MUTED), MathTex(*LIKN, font_size=48)).arrange(
            RIGHT, buff=0.3
        )
        task2.to_edge(UP, buff=1.3)
        s1 = MathTex(r"\Leftrightarrow", "x^2 + 2x + 1", "=", "x^2 + 1", font_size=50).move_to(LEFT * 1.3 + UP * 0.9)
        s2 = under(MathTex(r"\Leftrightarrow", "2x", "=", "0", font_size=50), s1, 2, 2)
        s3 = under(MathTex(r"\Leftrightarrow", "x", "=", "0", font_size=50), s2, 2, 2)
        hint = Text("trekk fra x² og 1 på begge sider", font_size=26, color=MUTED).next_to(s2, RIGHT, 0.6)
        back = MathTex(r"x = 0:\quad 1 = 1", font_size=40, color=MUTED).next_to(s3, DOWN, 0.8).align_to(s1[0], LEFT)
        back_ok = tick().next_to(back, RIGHT, 0.3)
        with self.voiceover(
            f"{mark('t')}Den andre likheten løser du som en vanlig likning. {mark('s1')}Regn om venstre side med "
            f"identiteten vi nettopp viste. {mark('s2')}Trekk fra x i andre og én på begge sider. Da står to x lik "
            f"null igjen. {mark('s3')}Altså er x lik null, {mark('tab')}akkurat det tallet som stemte i tabellen."
        ):
            self.wait_until_bookmark("t")
            self.play(FadeIn(task2, shift=DOWN * 0.15))
            self.wait_until_bookmark("s1")
            self.play(Write(s1), run_time=1.4)
            self.wait_until_bookmark("s2")
            self.play(Write(s2), FadeIn(hint), run_time=1.2)
            self.wait_until_bookmark("s3")
            self.play(Write(s3))
            self.play(Create(SurroundingRectangle(s3[1:], color=ACCENT, buff=0.15, corner_radius=0.06)))
            self.wait_until_bookmark("tab")
            self.play(FadeIn(back), FadeIn(back_ok))
        self.clear()

    # --- 3 · når du løser en identitet: 0 = 0, and CAS says x = x ----------------------------------

    def solve_identity(self):
        self.section(3)
        t0 = MathTex(*IDENT, font_size=46).move_to(LEFT * 2.6 + UP * 1.6)
        t1 = under(MathTex(r"\Leftrightarrow", "x^2 + 2x + 1", "=", "x^2 + 2x + 1", font_size=46), t0, 2, 1, 0.5)
        t2 = under(MathTex(r"\Leftrightarrow", "0", "=", "0", font_size=46), t1, 2, 2, 0.5)
        always = MarkupText("sant for alle <i>x</i>", font_size=30, color=ACCENT).next_to(t2, RIGHT, 0.5)
        cas = cas_box("(x + 1)^2 = x^2 + 2x + 1", r"\{x = x\}", 36).move_to(RIGHT * 3.9 + UP * 0.9)
        cas_head = Text("I CAS", font_size=28, color=MUTED).next_to(cas, UP, 0.25, LEFT)
        result = cas[1][1][1]
        means = VGroup(
            MathTex("x = x", font_size=40), MarkupText("er sant for alle <i>x</i>", font_size=28)
        ).arrange(RIGHT, buff=0.25).next_to(cas, DOWN, 0.6)
        means2 = Text("alle tall er løsninger", font_size=28, color=ACCENT).next_to(means, DOWN, 0.3)
        with self.voiceover(
            "Hva skjer hvis du prøver å løse identiteten, som om den var en likning? "
            f"Regn om venstre side. {mark('t1')}Da står x i andre pluss to x pluss én på begge sider. "
            f"{mark('t2')}Trekk fra x i andre, to x og én på begge sider. Igjen står null lik null. "
            f"{mark('all')}x er borte, og null lik null er sant uansett hva x er. Altså er alle tall løsninger."
        ):
            self.play(Write(t0), run_time=1.2)
            self.wait_until_bookmark("t1")
            self.play(Write(t1), run_time=1.6)
            self.wait_until_bookmark("t2")
            self.play(Write(t2))
            self.wait_until_bookmark("all")
            self.play(FadeIn(always, shift=LEFT * 0.2), Indicate(t2[1:], color=ACCENT))

        with self.voiceover(
            f"{mark('cas')}Et CAS-verktøy gjør det samme. Ber du det løse identiteten, {mark('xx')}svarer det "
            f"gjerne x lik x, eller «true». {mark('m')}x lik x er sant for alle x, {mark('m2')}så svaret betyr at "
            "alle tall er løsninger."
        ):
            self.wait_until_bookmark("cas")
            self.play(FadeIn(cas_head), FadeIn(cas[0]), Write(cas[1][0]), run_time=1.4)
            self.wait_until_bookmark("xx")
            self.play(FadeIn(cas[1][1]))
            self.play(Indicate(result, color=ACCENT))
            self.wait_until_bookmark("m")
            self.play(FadeIn(means, shift=UP * 0.15))
            self.wait_until_bookmark("m2")
            self.play(FadeIn(means2, shift=UP * 0.15))
        self.clear()

    # --- 4 · vanlige feil ------------------------------------------------------------------------

    def mistakes(self):
        self.section(4)
        q = VGroup(MathTex(*LIKN, font_size=50), Text("en identitet?", font_size=32)).arrange(RIGHT, buff=0.35)
        r0 = VGroup(MathTex(r"x = 0:", r"\quad 1 = 1", font_size=44, color=MUTED), tick())
        r0.arrange(RIGHT, buff=0.3)
        claim = Text("«Det stemmer, altså en identitet»", font_size=30, color=RED)
        r1 = VGroup(MathTex(r"x = 1:", r"\quad 4 \neq 2", font_size=44, color=GREEN),
                    Text("ikke en identitet", font_size=30, color=GREEN)).arrange(RIGHT, buff=0.5)
        tip = VGroup(
            Text("Ett tall som ikke stemmer, er nok til å avsløre den.", font_size=28, color=MUTED),
            Text("Tall som stemmer, beviser ingenting. Beviset er omregningen.", font_size=28, color=MUTED),
        ).arrange(DOWN, buff=0.2)
        VGroup(q, r0, claim, r1, tip).arrange(DOWN, buff=0.5).shift(DOWN * 0.3)
        with self.voiceover(
            "Den vanligste feilen er å tro at et tall som stemmer, beviser en identitet. "
            f"Er x pluss én, i andre, lik x i andre pluss én, en identitet? {mark('x0')}Sett inn x "
            f"lik null. Begge sider blir én. {mark('wrong')}Mange stopper her og sier at det er en identitet. "
            f"{mark('x1')}Men prøv x lik én. Venstre side blir fire, og høyre side blir to. "
            f"{mark('right')}Ett eneste tall som ikke stemmer, er nok til å vise at det ikke er en identitet."
        ):
            self.play(Write(q), run_time=1.4)
            self.wait_until_bookmark("x0")
            self.play(Write(r0), run_time=1.2)
            self.wait_until_bookmark("wrong")
            self.play(FadeIn(claim))
            self.play(Create(Cross(claim, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("x1")
            self.play(Write(r1[0]), run_time=1.2)
            self.wait_until_bookmark("right")
            self.play(FadeIn(r1[1], shift=LEFT * 0.2))
            self.play(Create(SurroundingRectangle(r1, color=GREEN, buff=0.15)))

        with self.voiceover(
            f"{mark('tip')}Motsatt kan ingen tall som stemmer, bevise en identitet. Det kan alltid finnes et tall "
            "du ikke har prøvd. Beviset er omregningen."
        ):
            self.wait_until_bookmark("tip")
            self.play(FadeIn(tip, shift=UP * 0.15))
        self.clear()

        self.heading(4)
        wrong = Text("«0 = 0, altså ingen løsning»", font_size=34, color=RED).to_edge(UP, buff=1.4)
        cols = VGroup()
        for result, truth, meaning, example, color in (
            ("0 = 0", "alltid sant", "alle <i>x</i> er løsninger", "(x + 1)^2 = x^2 + 2x + 1", GREEN),
            ("1 = 0", "aldri sant", "ingen løsning", "x + 1 = x", FG),
        ):
            cols.add(VGroup(
                MathTex(example, font_size=38, color=MUTED),
                MathTex(r"\Downarrow", font_size=38, color=MUTED),
                MathTex(result, font_size=60, color=color),
                Text(truth, font_size=28, color=color),
                MarkupText(f"<b>{meaning}</b>", font_size=30, color=color),
            ).arrange(DOWN, buff=0.3))
        for col, x in zip(cols, (-3.4, 3.4)):
            col.move_to([x, -0.9, 0])
        divider = Line(UP * 0.9, DOWN * 2.9, color=LINE, stroke_width=3)
        with self.voiceover(
            f"Den andre feilen er å lese null lik null som «ingen løsning». {mark('wrong')}x har jo forsvunnet, "
            f"så det ser ut som om du ikke fant noe svar. {mark('zero')}Men null lik null er alltid sant. Da er "
            f"alle x løsninger, og likheten er en identitet. {mark('one')}Ingen løsning får du når du ender med noe "
            f"som aldri er sant. Ta x pluss én er lik x. Trekk fra x, og du får én lik null. {mark('never')}Det "
            "er aldri sant, så den likningen har ingen løsning."
        ):
            self.play(FadeIn(wrong))
            self.wait_until_bookmark("wrong")
            self.play(Create(Cross(wrong, stroke_color=RED, stroke_width=5)))
            self.wait_until_bookmark("zero")
            self.play(LaggedStart(*(FadeIn(p, shift=DOWN * 0.15) for p in cols[0]), lag_ratio=0.3), run_time=1.8)
            self.wait_until_bookmark("one")
            self.play(Create(divider), LaggedStart(*(FadeIn(p, shift=DOWN * 0.15) for p in cols[1][:3]),
                                                   lag_ratio=0.3), run_time=1.6)
            self.wait_until_bookmark("never")
            self.play(FadeIn(cols[1][3:], shift=DOWN * 0.15))
        self.clear()

    # --- 5 · eksamensoppgave ----------------------------------------------------------------------

    def exam_task(self):
        self.section(5)
        source = VGroup(
            Text("Eksamen 1T vår 2025 · Del 1 · Oppgave 6", font_size=30, color=ACCENT),
            Text("Kilde: Utdanningsdirektoratet", font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.3)
        fs = 27
        result_line = VGroup(
            Text("i et CAS-verktøy og får resultatet", font_size=fs), MathTex("x = x", font_size=38),
            Text(". Se nedenfor.", font_size=fs),
        ).arrange(RIGHT, buff=0.15)
        result_line[2].shift(LEFT * 0.07)
        task = VGroup(
            Text("Kari arbeider med algebraiske uttrykk, likninger og identiteter.", font_size=fs),
            Text("Hun prøver å løse likningen", font_size=fs),
            MathTex("x^2 - 4 = (x + 2)(x - 2)", font_size=40),
            result_line,
            cas_box("x^2 - 4 = (x + 2)(x - 2)", r"\{x = x\}", 34),
            Text("Ta utgangspunkt i dette resultatet og forklar Kari hva en identitet er.", font_size=fs),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        task[2].set_x(task.get_x())
        task[4].set_x(task.get_x())
        fit(task, config.frame_width - 2.0)
        frame = SurroundingRectangle(task, color=LINE, buff=0.3, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        VGroup(frame, task).next_to(source, DOWN, 0.3)
        with self.voiceover(
            "Nå en ekte eksamensoppgave, fra 1T våren 2025, del én, uten hjelpemidler. "
            f"{mark('task')}Kari arbeider med algebraiske uttrykk, likninger og identiteter. Hun prøver å løse "
            "likningen x i andre minus fire er lik x pluss to, ganger x minus to, i et CAS-verktøy, og får "
            f"resultatet x lik x. {mark('ask')}Ta utgangspunkt i dette resultatet og forklar Kari hva en "
            "identitet er. Sett gjerne videoen på pause og prøv selv først."
        ):
            self.play(FadeIn(source))
            self.wait_until_bookmark("task")
            self.play(FadeIn(frame), FadeIn(task[:4]), run_time=1.5)
            self.play(FadeIn(task[4]), run_time=0.8)
            self.wait_until_bookmark("ask")
            self.play(FadeIn(task[5]), Indicate(task[4][1][1][1], color=ACCENT))
        self.wait(1)
        self.clear()

        self.heading(5)
        cas = cas_box("x^2 - 4 = (x + 2)(x - 2)", r"\{x = x\}", 36).move_to(LEFT * 3.9 + UP * 1.5)
        s1 = VGroup(MathTex("x = x", font_size=44), MarkupText("er sant for alle <i>x</i>", font_size=30)).arrange(
            RIGHT, buff=0.25
        )
        five = MathTex(r"x = 5:\quad 5 = 5", font_size=38, color=MUTED)
        s2 = Text("Alle tall er løsninger", font_size=30, color=ACCENT)
        right = VGroup(s1, five, s2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.3 + UP * 1.5)
        e0 = MathTex("(x + 2)(x - 2)", "=", "x^2 - 2x + 2x - 4", font_size=46).move_to(DOWN * 0.6)
        e1 = under(MathTex("=", "x^2 - 4", font_size=46), e0, 0, 1)
        konj = Text("konjugatsetningen", font_size=26, color=MUTED).next_to(e1, RIGHT, 0.6)
        chk = MathTex(r"x = 3:\quad 3^2 - 4 = 5", r"\qquad (3 + 2)(3 - 2) = 5", font_size=38, color=MUTED)
        chk.next_to(e1, DOWN, 0.6).set_x(0)
        with self.voiceover(
            f"{mark('xx')}Se på svaret: x lik x. Det er sant uansett hvilket tall x er. {mark('five')}Setter du "
            f"inn fem, står det fem lik fem. {mark('all')}CAS sier altså at alle tall er løsninger av Karis "
            "likning. Likheten er sann for alle x, og det er nettopp det en identitet er."
        ):
            self.play(FadeIn(cas))
            self.wait_until_bookmark("xx")
            self.play(Indicate(cas[1][1][1], color=ACCENT), FadeIn(s1, shift=LEFT * 0.2))
            self.wait_until_bookmark("five")
            self.play(Write(five))
            self.wait_until_bookmark("all")
            self.play(FadeIn(s2, shift=LEFT * 0.2))
        with self.voiceover(
            f"{mark('e0')}Det er lett å se hvorfor. Gang ut høyre side: x ganger x er x i andre, så minus to x, "
            f"pluss to x, og til slutt minus fire. {mark('e1')}Midtleddene opphever hverandre, og du står igjen "
            "med x i andre minus fire. Høyre side er bare venstre side faktorisert, med konjugatsetningen. "
            f"{mark('chk')}Sjekk med x lik tre: venstre side blir ni minus fire, altså fem. Høyre side blir fem "
            "ganger én, også fem."
        ):
            self.wait_until_bookmark("e0")
            self.play(Write(e0), run_time=2)
            self.wait_until_bookmark("e1")
            self.play(Write(e1), FadeIn(konj))
            self.wait_until_bookmark("chk")
            self.play(Write(chk), run_time=1.8)
        self.clear()

        self.heading(5)
        answer = VGroup(
            MarkupText("<i>x</i> = <i>x</i> er sant uansett hva <i>x</i> er, så CAS sier", font_size=30),
            MarkupText("at alle tall er løsninger av likningen.", font_size=30),
            MarkupText("En <b>identitet</b> er en likhet mellom to uttrykk som er", font_size=30),
            MarkupText("sann for alle verdier av <i>x</i>. Her er høyre side bare", font_size=30),
            MarkupText("venstre side faktorisert:", font_size=30),
            MathTex("(x + 2)(x - 2) = x^2 - 4", font_size=42),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        answer[2].shift(DOWN * 0.2)
        answer[3:5].shift(DOWN * 0.2)
        answer[5].shift(DOWN * 0.3).set_x(answer.get_x())
        ans_head = Text("Svar til Kari", font_size=28, color=MUTED)
        ans_box = SurroundingRectangle(answer, color=ACCENT, buff=0.35, corner_radius=0.1, fill_color=FILL, fill_opacity=0.25)
        card = VGroup(ans_head, VGroup(ans_box, answer)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(UP * 0.4)
        cmp = VGroup(
            Text("Til sammenligning har likningen", font_size=28, color=MUTED), MathTex("x^2 - 4 = 0", font_size=40),
            Text("bare løsningene", font_size=28, color=MUTED), MathTex(r"x = -2 \text{ og } x = 2", font_size=40),
        ).arrange(RIGHT, buff=0.2)
        fit(cmp, config.frame_width - 1.2).next_to(card, DOWN, 0.5)
        with self.voiceover(
            f"{mark('ans')}Et godt svar kan se slik ut. x lik x er sant uansett hva x er, så CAS sier at alle tall "
            f"er løsninger. {mark('def')}En identitet er en likhet mellom to uttrykk som er sann for alle verdier "
            f"av x. Her er høyre side bare venstre side faktorisert. {mark('cmp')}Til sammenligning har likningen "
            "x i andre minus fire er lik null bare to løsninger: minus to og to."
        ):
            self.wait_until_bookmark("ans")
            self.play(FadeIn(ans_head), Create(ans_box), FadeIn(answer[:2]), run_time=1.4)
            self.wait_until_bookmark("def")
            self.play(FadeIn(answer[2:5]), run_time=1.2)
            self.play(Write(answer[5]))
            self.wait_until_bookmark("cmp")
            self.play(FadeIn(cmp, shift=UP * 0.15))
        self.clear()

    # --- 6 · oppsummering -------------------------------------------------------------------------

    def summary(self):
        self.section(6)
        card = rule_card(34).shift(UP * 1.7)
        recap = VGroup(
            Text("1. Vis en identitet ved å regne om den ene siden", font_size=28),
            Text("2. Ett tall som ikke stemmer, avslører en falsk identitet", font_size=28),
            Text("3. Ender du med 0 = 0, er alle tall løsninger", font_size=28),
            Text("4. CAS svarer x = x eller «true»: alle tall er løsninger", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(card, DOWN, 0.55)
        more = VGroup(
            Text("Øv mer på", font_size=24, color=MUTED),
            Text(TOPIC_URL, font_size=24, color=ACCENT),
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.45)
        fit(more, config.frame_width - 1)
        with self.voiceover(
            "Kort oppsummert: en identitet er sann for alle x, mens en likning bare er sann for noen x. "
            f"{mark('c1')}Du viser en identitet ved å regne om den ene siden til den andre, ikke ved å sette inn "
            f"tall. {mark('c2')}Men ett tall som ikke stemmer, er nok til å avsløre at noe ikke er en identitet. "
            f"{mark('c3')}Ender du med null lik null, {mark('c4')}eller CAS svarer x lik x, er alle tall "
            f"løsninger. {mark('more')}Vil du øve mer, finner du oppgaver med hint og løsningsforslag på Enkel "
            "Lærings pensumhjelp. Lenken ligger i beskrivelsen."
        ):
            self.play(FadeIn(card, shift=DOWN * 0.15))
            for key, line in zip(("c1", "c2", "c3", "c4"), recap):
                self.wait_until_bookmark(key)
                self.play(FadeIn(line, shift=RIGHT * 0.2), run_time=0.6)
            self.wait_until_bookmark("more")
            self.play(FadeIn(more))
        self.wait(1.5)
