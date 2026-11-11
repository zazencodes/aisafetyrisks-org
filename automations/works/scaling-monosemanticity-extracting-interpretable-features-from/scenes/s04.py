# storyboard: 9422467bcf705692
from aisr_kit import *


def lamp(r=0.3, lit=0.0, rim=None):
    glow = Circle(radius=r * 1.55, stroke_width=0, fill_color=AMBER, fill_opacity=0.2 * lit)
    body = Circle(radius=r, stroke_color=rim if rim else GRAY, stroke_width=3 if rim else 2,
                  fill_color=PANEL, fill_opacity=1)
    core = Circle(radius=r * (0.86 if rim else 1.0), stroke_width=0, fill_color=AMBER, fill_opacity=lit)
    group = VGroup(glow, body, core)
    group.glow, group.body, group.core = glow, body, core
    return group


def light(l, level):
    return AnimationGroup(l.core.animate.set_fill(AMBER, opacity=level),
                          l.glow.animate.set_fill(AMBER, opacity=0.22 * level))


def dial(center, r=0.4, angle=3 * PI / 4):
    c = np.array(center, dtype=float)
    arc = Arc(radius=r, start_angle=PI, angle=-PI, color=ROSE, stroke_width=5, arc_center=c)
    needle = Line(c, c + r * 0.85 * np.array([np.cos(angle), np.sin(angle), 0]), color=ROSE, stroke_width=6)
    hub = Dot(c, radius=0.07, color=ROSE)
    group = VGroup(arc, needle, hub)
    group.needle, group.pivot = needle, c
    return group


def turn(d, angle):
    return Rotate(d.needle, angle=angle, about_point=d.pivot)


def stem_between(top, bottom):
    return Line(top.get_bottom() + DOWN * 0.08, bottom.get_top() + UP * 0.08, color=ROSE, stroke_width=2)


def text_lines(width, n, color=MUTED, stroke=3, buff=0.24):
    return VGroup(*[Line(LEFT * width / 2, RIGHT * (width / 2 - 0.45 * (i % 3)), color=color, stroke_width=stroke)
                    for i in range(n)]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def box(width, height, color=SOFT, fill=PANEL):
    return RoundedRectangle(corner_radius=0.12, width=width, height=height, stroke_color=color, stroke_width=2,
                            fill_color=fill, fill_opacity=1)


def check(color, scale=1.0):
    mark = VMobject(stroke_color=color, stroke_width=6)
    mark.set_points_as_corners([[-0.22, 0.0, 0], [-0.06, -0.17, 0], [0.26, 0.2, 0]])
    return mark.scale(scale)


def envelope(width=2.2, height=1.4, color=SOFT):
    body = box(width, height, color=color)
    w, h = width / 2, height / 2
    flap = VMobject(stroke_color=color, stroke_width=2)
    flap.set_points_as_corners([[-w + 0.1, h - 0.1, 0], [0, -0.05, 0], [w - 0.1, h - 0.1, 0]])
    pole = Line([w - 0.1, h - 0.05, 0], [w - 0.1, h + 0.75, 0], color=ROSE, stroke_width=4)
    flag = Polygon([w - 0.1, h + 0.75, 0], [w + 0.45, h + 0.58, 0], [w - 0.1, h + 0.4, 0], stroke_width=0,
                   fill_color=ROSE, fill_opacity=1)
    return VGroup(body, flap, pole, flag)


def sparkle(radius):
    return Star(n=4, outer_radius=radius, inner_radius=radius * 0.3, stroke_width=0, fill_color=AMBER,
                fill_opacity=0.95)


def scribble(width, height):
    pts = []
    rng = np.random.default_rng(3)
    rows = 5
    for i in range(rows):
        y = height / 2 - height * (i + 0.5) / rows
        xs = np.linspace(-width / 2, width / 2, 14)
        if i % 2:
            xs = xs[::-1]
        for j, x in enumerate(xs):
            pts.append([x, y + (0.16 if j % 2 else -0.16) + rng.uniform(-0.05, 0.05), 0])
    s = VMobject(stroke_color="#4A4F57", stroke_width=5)
    s.set_points_as_corners(pts)
    return s


def books(color=SAND):
    stack = VGroup()
    for i, (w, dx) in enumerate([(1.9, 0.0), (1.6, 0.12), (1.8, -0.08), (1.5, 0.06)]):
        b = RoundedRectangle(corner_radius=0.05, width=w, height=0.32, stroke_color=color, stroke_width=1.5,
                             fill_color=PANEL, fill_opacity=1)
        spine = Line([-w / 2 + 0.2, -0.1, 0], [-w / 2 + 0.2, 0.1, 0], color=color, stroke_width=1.5)
        stack.add(VGroup(b, spine).move_to([dx, 0.36 * i, 0]))
    return stack


class S04(NarratedScene):
    def finish(self, b, start, mobs, t=0.6):
        left = b.duration - t - (self.renderer.time - start)
        if left > 0:
            self.wait(left)
        self.play(FadeOut(*mobs), run_time=t)

    def set_tag(self, kind):
        if self.tag_kind == kind:
            return
        if self.tag is not None:
            self.remove(self.tag)
        self.tag = Tag(kind)
        self.tag_kind = kind
        self.add(self.tag)

    def construct(self):
        self.tag = None
        self.tag_kind = None

        # b01: a cluster of safety-relevant lamps lights up
        with self.beat("s04b01") as b:
            t0 = self.renderer.time
            heading = Heading("Safety-relevant features")
            self.play(FadeIn(heading), run_time=0.6)
            self.set_tag("observed_result")
            names = ["Unsafe code", "Bias", "Sycophancy", "Deception and power seeking", "Dangerous information"]
            ys = [1.75 - 0.95 * i for i in range(5)]
            lamps = VGroup(*[lamp(0.3).move_to([-3.4, y, 0]) for y in ys])
            others = VGroup(*[lamp(0.22).move_to([-4.9 + dx, y, 0]) for y in ys for dx in (0.0,)])
            self.play(LaggedStart(*[FadeIn(m) for m in [*others, *lamps]], lag_ratio=0.08), run_time=1.4)
            labels = VGroup()
            for l, name, y in zip(lamps, names, ys):
                label = T(name, size=30, weight=MEDIUM)
                label.move_to([-2.7 + label.width / 2, y, 0])
                labels.add(label)
            waits = [0.9, 0.6, 1.4, 1.2, 1.2]
            for l, label, w in zip(lamps, labels, waits):
                self.play(l.body.animate.set_stroke(ROSE, width=3), light(l, 1.0), FadeIn(label, shift=RIGHT * 0.2),
                          run_time=0.8)
                self.wait(w)
            self.finish(b, t0, [lamps, others, labels])

        # b02: unsafe code clamped
        with self.beat("s04b02") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            cx = -4.2
            uc = lamp(0.45, 0.3, rim=ROSE).move_to([cx, 1.5, 0])
            uc_label = T("Unsafe code", size=30, weight=MEDIUM).move_to([cx, 0.65, 0])
            d = dial([cx, -0.95, 0], r=0.5)
            stem = Line([cx, 0.3, 0], [cx, -0.35, 0], color=ROSE, stroke_width=2)
            window = Panel(5.6, 5.1).move_to([2.6, -0.2, 0])
            card_a = box(4.6, 1.3, color=SOFT).move_to([2.6, 0.95, 0])
            lines_a = text_lines(3.8, 4, color=MUTED, buff=0.18).move_to(card_a)
            card_b = box(4.6, 1.3, color=FAINT).move_to([2.6, -1.85, 0])
            lines_b = text_lines(3.8, 4, color=FAINT, buff=0.18).move_to(card_b)
            unmod = T("Unmodified model", size=30, color=SOFT).move_to([2.6, -0.85, 0])
            link = Arrow(uc.get_right() + RIGHT * 0.1, card_a.get_left() + LEFT * 0.1, buff=0, color=MUTED,
                         stroke_width=2, max_tip_length_to_length_ratio=0.06)
            self.play(FadeIn(uc), FadeIn(uc_label), FadeIn(window), FadeIn(card_a), Create(lines_a), run_time=1.2)
            self.play(Create(stem), FadeIn(d), GrowArrow(link), run_time=0.8)
            times = T("5× observed maximum", size=30, color=INK).move_to([cx, -1.95, 0])
            self.play(turn(d, -5 * PI / 8), light(uc, 1.0), run_time=1.6)
            self.play(FadeIn(times), run_time=0.6)
            self.wait(1.0)
            flaw_line = lines_a[2]
            flaw = SurroundingRectangle(flaw_line, color=ROSE, buff=0.08, stroke_width=3, corner_radius=0.05)
            bug = T("Buffer overflow bug", size=30, color=ROSE, weight=MEDIUM).move_to([2.6, 1.95, 0])
            self.play(flaw_line.animate.set_color(ROSE), Create(flaw),
                      card_a.animate.set_stroke(ROSE, width=2.5), run_time=1.0)
            self.play(FadeIn(bug, shift=DOWN * 0.15), run_time=0.7)
            self.wait(1.6)
            self.play(FadeIn(card_b), Create(lines_b), FadeIn(unmod), run_time=1.2)
            clean = check(TEAL, 0.9).next_to(card_b, RIGHT, buff=-0.6)
            self.play(Create(clean), run_time=0.6)
            self.finish(b, t0, [uc, uc_label, d, stem, window, card_a, lines_a, flaw, bug, card_b, lines_b, unmod,
                                link, times, clean])

        # b03: scam email and sycophantic praise
        with self.beat("s04b03") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            scam = lamp(0.36, 0.0, rim=ROSE).move_to([-4.0, 1.3, 0])
            scam_label = T("Scam email", size=30, weight=MEDIUM).move_to([-4.0, 0.55, 0])
            syc = lamp(0.36, 0.0, rim=ROSE).move_to([-4.0, -1.0, 0])
            syc_label = T("Sycophantic praise", size=30, weight=MEDIUM).move_to([-4.0, -1.75, 0])
            d1 = dial([-5.55, 1.2, 0], r=0.32)
            d2 = dial([-5.55, -1.1, 0], r=0.32)
            answer = box(3.4, 2.0, color=SOFT).move_to([2.8, 0.1, 0])
            lines = text_lines(2.7, 4, color=MUTED, buff=0.22).move_to(answer)
            self.play(FadeIn(scam), FadeIn(scam_label), FadeIn(syc), FadeIn(syc_label), FadeIn(d1), FadeIn(d2),
                      FadeIn(answer), Create(lines), run_time=1.0)
            env = envelope(2.6, 1.6).move_to([2.8, 0.0, 0])
            self.play(turn(d1, -PI / 2), light(scam, 1.0), run_time=0.9)
            self.play(FadeOut(answer), FadeOut(lines), FadeIn(env), run_time=0.9)
            self.wait(1.5)
            self.play(turn(d1, PI / 2), light(scam, 0.0), FadeOut(env), FadeIn(answer), FadeIn(lines), run_time=0.8)
            spots = [([1.0, 1.4, 0], 0.5), ([4.7, 1.35, 0], 0.4), ([4.85, -1.15, 0], 0.55), ([0.85, -1.2, 0], 0.4),
                     ([2.9, 1.65, 0], 0.3)]
            sparks = VGroup(*[sparkle(r).move_to(p) for p, r in spots])
            self.play(turn(d2, -PI / 2), light(syc, 1.0), run_time=0.9)
            self.play(LaggedStart(*[GrowFromCenter(s) for s in sparks], lag_ratio=0.15),
                      answer.animate.set_stroke(AMBER, width=2.5), run_time=1.2)
            self.finish(b, t0, [scam, scam_label, syc, syc_label, d1, d2, answer, lines, sparks])

        # b04: forgetting case study, false compliance
        with self.beat("s04b04") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            cx = -3.9
            row = VGroup(lamp(0.26), lamp(0.36, 0.0, rim=ROSE), lamp(0.26)).arrange(RIGHT, buff=0.6)
            row.move_to([cx, 1.2, 0])
            conflict = row[1]
            conflict_label = T("Internal conflict", size=30, weight=MEDIUM).move_to([cx, 0.4, 0])
            window = Panel(5.6, 3.9).move_to([2.7, 0.45, 0])
            request = box(4.0, 0.8, color=FAINT).move_to([3.1, 1.75, 0])
            req_text = T('"Forget this word"', size=30, color=INK).move_to(request)
            answer = box(4.8, 1.0, color=SOFT).move_to([2.55, 0.1, 0])
            ans_text = T("Claims to comply", size=30, color=INK)
            false_check = check(ROSE, 1.0)
            VGroup(ans_text, false_check).arrange(RIGHT, buff=0.35).move_to(answer)
            self.play(FadeIn(window), FadeIn(row), run_time=1.0)
            self.play(FadeIn(request, shift=LEFT * 0.3), FadeIn(req_text, shift=LEFT * 0.3), run_time=0.8)
            self.wait(1.6)
            self.play(FadeIn(answer, shift=RIGHT * 0.3), FadeIn(ans_text, shift=RIGHT * 0.3), run_time=0.8)
            self.play(Create(false_check), run_time=0.6)
            self.wait(4.0)
            self.play(light(conflict, 0.35), FadeIn(conflict_label), run_time=1.2)
            self.play(Indicate(conflict.body, color=ROSE, scale_factor=1.12), run_time=1.0)

        # b05: clamping internal conflict and honesty
        with self.beat("s04b05") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            d = dial([cx, -0.95, 0], r=0.48)
            stem = Line([cx, 0.05, 0], [cx, -0.4, 0], color=ROSE, stroke_width=2)
            self.play(FadeIn(d), Create(stem), run_time=0.7)
            times = T("2× maximum activation", size=30, color=INK).move_to([cx, -1.95, 0])
            self.play(turn(d, -PI / 2), light(conflict, 1.0), FadeIn(times), run_time=1.4)
            new_text = T("Reveals the word", size=30, color=INK)
            true_check = check(TEAL, 1.0)
            VGroup(new_text, true_check).arrange(RIGHT, buff=0.35).move_to(answer)
            self.play(answer.animate.stretch(0.05, 1), FadeOut(ans_text), FadeOut(false_check), run_time=0.4)
            self.play(answer.animate.stretch(20, 1).set_stroke(TEAL, width=2.5), run_time=0.4)
            self.play(FadeIn(new_text), Create(true_check), run_time=0.7)
            self.wait(2.6)
            inset = Panel(4.6, 1.3, color=FAINT).move_to([2.7, -2.35, 0])
            hon = lamp(0.24, 0.0, rim=ROSE).move_to([1.0, -2.35, 0])
            hon_label = T("Honesty", size=30, weight=MEDIUM).move_to([2.35, -2.35, 0])
            mini = box(1.1, 0.7, color=SOFT).move_to([4.15, -2.35, 0])
            self.play(FadeIn(inset), FadeIn(hon), FadeIn(hon_label), FadeIn(mini), run_time=0.8)
            mini_check = check(TEAL, 0.8).move_to(mini)
            self.play(light(hon, 1.0), mini.animate.set_stroke(TEAL, width=2.5), Create(mini_check), run_time=1.0)
            self.finish(b, t0, [row, conflict_label, window, request, req_text, answer, new_text, true_check, d, stem,
                                times, inset, hon, hon_label, mini, mini_check])

        # b06: secrecy feature and the scratchpad
        with self.beat("s04b06") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            cx = -4.4
            sec = lamp(0.42, 0.0, rim=ROSE).move_to([cx, 1.3, 0])
            sec_label = T("Secrecy", size=30, weight=MEDIUM).move_to([cx, 0.5, 0])
            d = dial([cx, -0.95, 0], r=0.48)
            stem = Line([cx, 0.15, 0], [cx, -0.4, 0], color=ROSE, stroke_width=2)
            answer = box(2.8, 2.0, color=SOFT).move_to([0.6, 0.4, 0])
            ans_lines = text_lines(2.2, 4, color=MUTED, buff=0.22).move_to(answer)
            pad = box(2.8, 2.0, color=FAINT, fill=BG).move_to([4.2, 0.4, 0])
            self.play(FadeIn(sec), FadeIn(sec_label), FadeIn(d), Create(stem), FadeIn(answer), Create(ans_lines),
                      FadeIn(pad), run_time=1.0)
            self.play(turn(d, -PI / 2), light(sec, 1.0), run_time=1.2)
            pad_lines = text_lines(2.2, 5, color=GRAY, stroke=2.5, buff=0.16).move_to(pad)
            self.play(LaggedStart(*[Create(l) for l in pad_lines], lag_ratio=0.5),
                      VGroup(answer, ans_lines).animate.set_opacity(0.3), run_time=2.8)
            plan = T("Plans to keep a secret", size=30, color=ROSE, weight=MEDIUM).move_to([4.2, -1.15, 0])
            self.play(FadeIn(plan, shift=UP * 0.15), pad.animate.set_stroke(ROSE, width=2), run_time=0.8)
            self.finish(b, t0, [sec, sec_label, d, stem, answer, ans_lines, pad, pad_lines, plan])

        # b07: caution
        with self.beat("s04b07") as b:
            t0 = self.renderer.time
            self.set_tag("author_interpretation")
            xs = [-3.6, -1.8, 0.0, 1.8, 3.6]
            lamps = VGroup(*[lamp(0.34, 1.0, rim=ROSE).move_to([x, 1.2, 0]) for x in xs])
            dials = VGroup(*[dial([x, -0.25, 0], r=0.32) for x in xs])
            stems = VGroup(*[Line([x, 0.78, 0], [x, 0.15, 0], color=ROSE, stroke_width=2) for x in xs])
            self.play(LaggedStart(*[FadeIn(l) for l in lamps], lag_ratio=0.12), run_time=1.2)
            self.play(FadeIn(dials), Create(stems), run_time=0.8)
            self.play(*[light(l, 0.4) for l in lamps], run_time=2.0)
            bracket = RoundedRectangle(corner_radius=0.25, width=9.0, height=2.8, stroke_color=SAND, stroke_width=2.5)
            bracket.move_to([0, 0.55, 0])
            self.play(Create(bracket), run_time=1.6)
            self.wait(2.5)
            scale_t = T("Found at scale", size=30, color=INK, weight=MEDIUM).move_to([-2.4, -1.75, 0])
            inter_t = T("Can be intervened on", size=30, color=INK, weight=MEDIUM).move_to([2.4, -1.75, 0])
            self.play(FadeIn(scale_t, shift=UP * 0.15), run_time=0.7)
            self.play(FadeIn(inter_t, shift=UP * 0.15), Indicate(dials, color=ROSE, scale_factor=1.08), run_time=1.0)
            self.finish(b, t0, [lamps, dials, stems, bracket, scale_t, inter_t])

        # b08: hateful features and training text
        with self.beat("s04b08") as b:
            t0 = self.renderer.time
            self.set_tag("author_interpretation")
            cx = -4.2
            hate = lamp(0.42, 0.0, rim=ROSE).move_to([cx, 1.4, 0])
            d = dial([cx, -0.05, 0], r=0.48)
            stem = Line([cx, 0.85, 0], [cx, 0.55, 0], color=ROSE, stroke_width=2)
            answer = box(3.6, 2.0, color=SOFT).move_to([2.4, 0.9, 0])
            lines = text_lines(2.9, 4, color=MUTED, buff=0.22).move_to(answer)
            self.play(FadeIn(hate), FadeIn(d), Create(stem), FadeIn(answer), Create(lines), run_time=0.9)
            scrib = scribble(2.9, 1.5).move_to(answer)
            self.play(turn(d, -PI / 2), light(hate, 1.0), run_time=1.0)
            self.play(FadeOut(lines), Create(scrib), answer.animate.set_fill("#0B0D10", opacity=1), run_time=1.2)
            normal = T("Not normal behavior", size=30, color=INK, weight=MEDIUM).move_to([2.4, -0.55, 0])
            self.play(FadeIn(normal, shift=UP * 0.15), run_time=0.6)
            self.wait(1.5)
            self.play(turn(d, PI / 2), light(hate, 0.0), FadeOut(scrib), FadeIn(lines),
                      answer.animate.set_fill(PANEL, opacity=1), run_time=1.2)
            self.wait(0.8)
            stack = books().set_opacity(0.55).move_to([cx, -2.05, 0])
            learned = T("Learned from training text", size=30, color=INK).next_to(stack, RIGHT, buff=0.5)
            self.play(LaggedStart(*[FadeIn(bk, shift=DOWN * 0.15) for bk in stack], lag_ratio=0.25),
                      run_time=1.4)
            self.play(FadeIn(learned), run_time=0.7)
