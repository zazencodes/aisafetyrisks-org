# storyboard: 9fc2cbc9ac34e551
from aisr_kit import *


def lamp(position, r=0.2, lit=0.0):
    glow = Circle(radius=r * 1.6, stroke_width=0, fill_color=AMBER, fill_opacity=0.22 * lit)
    body = Circle(radius=r, stroke_color=GRAY, stroke_width=2, fill_color=BG, fill_opacity=1)
    core = Circle(radius=r * 0.86, stroke_width=0, fill_color=AMBER, fill_opacity=lit)
    group = VGroup(glow, body, core).move_to(position)
    group.glow, group.body, group.core = glow, body, core
    return group


def light(l, level):
    return AnimationGroup(l.core.animate.set_fill(AMBER, opacity=level),
                          l.glow.animate.set_fill(AMBER, opacity=0.22 * level))


def dial(center, r=0.35, angle=3 * PI / 4):
    c = np.array(center, dtype=float)
    arc = Arc(radius=r, start_angle=PI, angle=-PI, color=ROSE, stroke_width=5, arc_center=c)
    needle = Line(c, c + r * 0.85 * np.array([np.cos(angle), np.sin(angle), 0]), color=ROSE, stroke_width=6)
    hub = Dot(c, radius=0.07, color=ROSE)
    group = VGroup(arc, needle, hub)
    group.needle, group.pivot, group.arc = needle, c, arc
    return group


def turn(d, angle):
    return Rotate(d.needle, angle=angle, about_point=d.pivot)


def text_lines(widths, left, top, color=MUTED, gap=0.28, highlight=None):
    lines = VGroup()
    for k, w in enumerate(widths):
        col = AMBER if highlight == k else color
        lines.add(Line([left, top - k * gap, 0], [left + w, top - k * gap, 0], color=col, stroke_width=4))
    return lines


class S06(NarratedScene):
    def set_tag(self, kind):
        if self.tag is not None:
            self.remove(self.tag)
        self.tag = Tag(kind)
        self.add(self.tag)

    def pad(self, b, start, reserve=0.0):
        left = b.duration - reserve - (self.renderer.time - start)
        if left > 0:
            self.wait(left)

    def construct(self):
        self.tag = None

        # s06b01: chat window and box return; a window opens onto lamps and a dial that changes the answer
        with self.beat("s06b01") as b:
            t0 = self.renderer.time
            heading = Heading("Back to the closed box")
            source = Source("Templeton et al. (2024)")
            self.play(FadeIn(heading), FadeIn(source), run_time=0.8)
            self.set_tag("author_interpretation")

            box_front = Rectangle(width=6.6, height=4.6, stroke_width=0, fill_color=PANEL, fill_opacity=1)
            box_outline = Rectangle(width=6.6, height=4.6, stroke_color=GRAY, stroke_width=3, fill_opacity=0)
            box = VGroup(box_front, box_outline).move_to([2.6, -0.3, 0])
            name = T("Claude 3 Sonnet", size=32, color=INK, weight=MEDIUM).next_to(box, UP, buff=0.25)
            self.play(FadeIn(box), run_time=1.0)
            self.play(FadeIn(name), run_time=0.6)

            chat_win = RoundedRectangle(corner_radius=0.22, width=4.6, height=4.6, stroke_color=INK, stroke_width=3,
                                        fill_color=PANEL, fill_opacity=1).move_to([-3.75, -0.3, 0])
            bar = Line([-5.95, 1.45, 0], [-1.55, 1.45, 0], color=FAINT, stroke_width=2)
            dots = VGroup(*[Dot(radius=0.06, color=MUTED).move_to([-5.7 + 0.22 * k, 1.72, 0]) for k in range(3)])
            q_card = RoundedRectangle(corner_radius=0.14, width=2.8, height=0.8, stroke_color=BLUE, stroke_width=2.5,
                                      fill_color=BG, fill_opacity=1).move_to([-3.05, 0.75, 0])
            q_lines = text_lines([1.9, 1.3], q_card.get_left()[0] + 0.3, q_card.get_center()[1] + 0.14, color=BLUE)
            a_card = RoundedRectangle(corner_radius=0.14, width=3.9, height=1.9, stroke_color=INK, stroke_width=2.5,
                                      fill_color=BG, fill_opacity=1).move_to([-3.75, -1.15, 0])
            a_left, a_top = a_card.get_left()[0] + 0.35, a_card.get_top()[1] - 0.45
            a_lines = text_lines([3.1, 2.7, 2.9, 1.9], a_left, a_top)
            chat = VGroup(chat_win, bar, dots, q_card, q_lines, a_card, a_lines)
            self.play(Create(chat_win), Create(bar), FadeIn(dots), run_time=1.0)
            self.play(FadeIn(q_card), Create(q_lines), run_time=0.8)
            self.play(FadeIn(a_card), Create(a_lines), run_time=0.8)

            # the window cuts into the box
            wc = np.array([2.6, -0.4, 0])
            window = Rectangle(width=3.6, height=2.4, stroke_color=SOFT, stroke_width=2.5,
                               fill_color=BG, fill_opacity=1).move_to(wc)
            self.play(GrowFromCenter(window), run_time=1.2)
            xs = [wc[0] + dx for dx in (-1.4, -0.7, 0.0, 0.7, 1.4)]
            ys = [0.35, -0.3]
            lit = {(0, 1), (0, 3), (1, 4)}
            lamps = VGroup()
            for i, y in enumerate(ys):
                for j, x in enumerate(xs):
                    lamps.add(lamp([x, y, 0], lit=1.0 if (i, j) in lit else 0.0))
            key = lamps[5 + 1]
            d = dial([xs[1], -1.2, 0])
            stem = Line(key.body.get_bottom() + DOWN * 0.05, [xs[1], -0.8, 0], color=ROSE, stroke_width=2)
            self.play(LaggedStart(*[FadeIn(l, scale=0.6) for l in lamps], lag_ratio=0.08), run_time=1.2)
            self.play(FadeIn(d), Create(stem), run_time=0.6)

            wire = DashedLine([d.arc.get_left()[0] - 0.12, d.pivot[1], 0], [a_card.get_right()[0] + 0.08, d.pivot[1], 0], color=AMBER,
                              stroke_width=3, dash_length=0.12)
            self.play(Create(wire), run_time=0.8)
            new_lines = text_lines([2.4, 3.1, 2.0, 2.6], a_left, a_top, highlight=1)
            self.play(turn(d, -PI / 2), light(key, 1.0), Transform(a_lines, new_lines),
                      a_card.animate.set_stroke(AMBER, width=2.5), run_time=1.6)
            self.wait(0.6)
            self.play(Indicate(a_card, color=AMBER, scale_factor=1.03), run_time=0.9)
            self.pad(b, t0)

        # s06b02: a dashed frame marks the boundary of what was shown
        with self.beat("s06b02") as b:
            t0 = self.renderer.time
            self.set_tag("limitation")
            self.play(chat.animate.set_opacity(0.3), wire.animate.set_opacity(0.3), run_time=0.8)
            frame = DashedVMobject(SurroundingRectangle(window, buff=0.15, color=SAND, stroke_width=3,
                                                        corner_radius=0.08), num_dashes=48)
            self.play(Create(frame), run_time=1.4)
            plaus = T("Plausibly useful", size=30, color=AMBER, weight=MEDIUM).move_to([wc[0], 1.45, 0])
            self.play(FadeIn(plaus, shift=DOWN * 0.15), run_time=0.7)
            self.wait(1.6)
            notyet = T("Not yet shown useful", size=30, color=ROSE, weight=MEDIUM).move_to([wc[0], -2.2, 0])
            self.play(FadeIn(notyet, shift=UP * 0.15), run_time=0.7)
            self.play(Indicate(box_outline, color=SOFT, scale_factor=1.0), run_time=1.0)
            self.pad(b, t0, reserve=1.0)
            self.play(FadeOut(VGroup(frame, plaus, notyet, chat, wire)), run_time=1.0)

        # s06b03: a red-rimmed lamp brightens and dims with its dial, then settles
        with self.beat("s06b03") as b:
            t0 = self.renderer.time
            self.set_tag("author_interpretation")
            inside = VGroup(box, name, window, lamps, d, stem)
            self.play(inside.animate.shift(LEFT * 2.6), run_time=1.0)
            d.pivot = d.pivot + LEFT * 2.6
            rim = Circle(radius=0.27, stroke_color=ROSE, stroke_width=5).move_to(key)
            self.play(Create(rim), run_time=0.8)
            found = T("Found and adjustable", size=30, color=AMBER, weight=MEDIUM).move_to([0, 1.45, 0])
            self.play(FadeIn(found, shift=DOWN * 0.15), run_time=0.6)
            self.play(turn(d, PI / 2), light(key, 0.1), run_time=1.2)
            self.play(turn(d, -PI / 2), light(key, 1.0), run_time=1.2)
            self.play(turn(d, PI / 4), light(key, 0.55), run_time=1.2)
            self.wait(1.4)
            question = T("Open question", size=30, color=SOFT, weight=MEDIUM).move_to([0, -2.2, 0])
            self.play(FadeIn(question, shift=UP * 0.15), run_time=0.7)
            self.pad(b, t0)
