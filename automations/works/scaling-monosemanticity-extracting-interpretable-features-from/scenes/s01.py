# storyboard: 4b3fe2d1df9fc7d7
from aisr_kit import *


def model_box(width, height, center):
    front = Rectangle(width=width, height=height, stroke_width=0, fill_color=PANEL, fill_opacity=1)
    outline = Rectangle(width=width, height=height, stroke_color=GRAY, stroke_width=3, fill_opacity=0)
    return VGroup(front, outline).move_to(center)


def streams(rng, left, right, bottom, top, cols=10, rows=9):
    marks = VGroup()
    for i in range(cols):
        x = left + (right - left) * (i + 0.5) / cols
        for j in range(rows):
            y = bottom + (top - bottom) * (j + 0.5) / rows
            mark = Rectangle(width=0.1, height=0.2, stroke_width=0, fill_color=MUTED,
                             fill_opacity=float(rng.uniform(0.05, 0.55)))
            marks.add(mark.move_to([x, y, 0]))
    return marks


def text_lines(widths, left, top, color=MUTED, gap=0.26):
    return VGroup(*[Line([left, top - k * gap, 0], [left + w, top - k * gap, 0], color=color, stroke_width=4)
                    for k, w in enumerate(widths)])


def risk_tag(text):
    label = T(text, size=30, color=INK)
    rim = RoundedRectangle(corner_radius=0.16, width=label.width + 0.6, height=0.78, stroke_color=ROSE,
                           stroke_width=3, fill_color=PANEL, fill_opacity=1)
    return VGroup(rim, label.move_to(rim))


def column(rng, center, height=3.3, count=30):
    bars = VGroup()
    step = height / count
    for k in range(count):
        w = float(rng.uniform(0.12, 0.95))
        bar = Rectangle(width=w, height=step * 0.6, stroke_width=0, fill_color=GRAY, fill_opacity=0.9)
        bars.add(bar.move_to(center + UP * (height / 2 - step * (k + 0.5))))
    return bars


def lamp(position, radius=0.17):
    glow = Circle(radius=radius * 1.9, stroke_width=0, fill_color=AMBER, fill_opacity=0.18)
    core = Circle(radius=radius, stroke_width=0, fill_color=AMBER, fill_opacity=1)
    return VGroup(glow, core).move_to(position)


class S01(NarratedScene):
    def construct(self):
        rng = np.random.default_rng(7)

        # s01b01: chat window in front of a closed box
        with self.beat("s01b01") as b:
            heading = Heading("Answers without reasons")
            tag = Tag("background")
            box = model_box(7.0, 4.6, [2.3, -0.3, 0])
            window = RoundedRectangle(corner_radius=0.22, width=5.2, height=4.6, stroke_color=INK, stroke_width=3,
                                      fill_color=PANEL, fill_opacity=1).move_to([-3.4, -0.3, 0])
            bar = Line([-6.0, 1.45, 0], [-0.8, 1.45, 0], color=FAINT, stroke_width=2)
            dots = VGroup(*[Dot(radius=0.06, color=MUTED).move_to([-5.7 + 0.22 * k, 1.72, 0]) for k in range(3)])
            q_card = RoundedRectangle(corner_radius=0.14, width=3.2, height=1.05, stroke_color=BLUE, stroke_width=2.5,
                                      fill_color=BG, fill_opacity=1).move_to([-2.65, 0.65, 0])
            q_label = T("Question", size=30, color=BLUE).move_to(q_card.get_center() + UP * 0.18)
            q_lines = text_lines([1.9], q_card.get_left()[0] + 0.65, q_card.get_center()[1] - 0.25)
            a_card = RoundedRectangle(corner_radius=0.14, width=4.2, height=1.9, stroke_color=INK, stroke_width=2.5,
                                      fill_color=BG, fill_opacity=1).move_to([-3.4, -1.3, 0])
            a_label = T("Answer", size=30, color=INK).next_to(a_card.get_corner(UL), DR, buff=0.2)
            a_lines = text_lines([3.3, 2.9, 3.1, 2.2], a_card.get_left()[0] + 0.3, a_label.get_bottom()[1] - 0.25)
            chat = VGroup(window, bar, dots, q_card, q_label, q_lines, a_card, a_label, a_lines)
            area = (-0.6, 5.5, -2.3, 1.7)
            marks = streams(rng, *area)
            hole = Circle(radius=0.62, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([2.6, -0.3, 0])
            mystery = T("?", size=72, color=INK, weight=SEMIBOLD).move_to(hole)

            self.play(FadeIn(heading), FadeIn(tag), run_time=1.0)
            self.play(FadeIn(box), run_time=1.4)
            self.play(Create(window), Create(bar), FadeIn(dots), run_time=1.4)
            self.play(FadeIn(q_card), FadeIn(q_label), Create(q_lines), run_time=1.2)
            self.play(FadeIn(a_card), FadeIn(a_label), Create(a_lines), run_time=1.4)
            self.play(FadeIn(marks), run_time=1.2)
            for _ in range(2):
                self.play(Transform(marks, streams(rng, *area)), run_time=0.9)
            self.play(FadeIn(hole), FadeIn(mystery, scale=0.8), Transform(marks, streams(rng, *area)), run_time=1.0)
            self.play(Transform(marks, streams(rng, *area)), run_time=0.9)
            self.play(Transform(marks, streams(rng, *area)), run_time=0.9)
            self.play(FadeOut(mystery), FadeOut(hole), run_time=0.7)

        # s01b02: a hidden red glow steers the answer, the card stays calm
        with self.beat("s01b02") as b:
            used = 0.0
            self.play(FadeOut(tag), run_time=0.3)
            tag = Tag("future_scenario")
            self.play(FadeIn(tag), run_time=0.3)
            hypo = T("Hypothetical", size=32, color=SAND, weight=MEDIUM).move_to([2.6, 1.35, 0])
            hypo_bg = BackgroundRectangle(hypo, color=BG, fill_opacity=1, buff=0.12)
            glow_pos = np.array([4.0, -1.3, 0])
            halo = Circle(radius=0.6, stroke_width=0, fill_color=ROSE, fill_opacity=0.22).move_to(glow_pos)
            core = Circle(radius=0.26, stroke_width=0, fill_color=ROSE, fill_opacity=0.95).move_to(glow_pos)
            self.play(FadeIn(hypo_bg), FadeIn(hypo), marks.animate.set_opacity(0.25), run_time=1.0)
            self.play(FadeIn(halo, scale=0.4), FadeIn(core, scale=0.4), run_time=1.2)
            for _ in range(2):
                self.play(halo.animate.scale(1.35), rate_func=there_and_back, run_time=0.9)
            wire = DashedLine(glow_pos + LEFT * 0.3, a_card.get_right() + RIGHT * 0.05, color=ROSE,
                              stroke_width=3, dash_length=0.12)
            self.play(Create(wire), run_time=1.8)
            pulse = Dot(radius=0.09, color=ROSE).move_to(wire.get_start())
            self.play(FadeIn(pulse), run_time=0.2)
            self.play(MoveAlongPath(pulse, Line(wire.get_start(), wire.get_end())), run_time=1.5)
            self.play(FadeOut(pulse), Indicate(a_card, color=INK, scale_factor=1.03), run_time=0.9)
            used = 0.3 + 0.3 + 1.0 + 1.2 + 1.8 + 1.8 + 0.2 + 1.5 + 0.9
            self.wait(max(0.0, b.duration - used - 1.0))
            self.play(FadeOut(VGroup(chat, marks, hypo_bg, hypo, halo, core, wire, tag)), run_time=1.0)

        # s01b03: three risks slide out of the box, an amber lens approaches
        with self.beat("s01b03") as b:
            tag = Tag("background")
            box.set_z_index(2)
            self.play(FadeIn(tag), box.animate.scale(4.0 / 7.0).move_to([-3.6, 0.0, 0]), run_time=1.2)
            names = ["Misuse", "Biased or broken outputs", "Mismatch with human values"]
            risks = VGroup(*[risk_tag(n) for n in names])
            for r, y in zip(risks, [1.45, 0.3, -0.85]):
                r.move_to([2.5, y, 0])
            for r in risks:
                start = r.copy().move_to([box.get_center()[0] + 0.6, r.get_center()[1], 0])
                self.play(FadeIn(start), run_time=0.1)
                self.play(Transform(start, r), run_time=1.4)
                self.remove(start)
                self.add(r)
            lens_ring = Circle(radius=0.42, stroke_color=AMBER, stroke_width=5)
            handle = Line(lens_ring.point_at_angle(-PI / 4), lens_ring.point_at_angle(-PI / 4) + np.array([0.38, -0.38, 0]),
                          color=AMBER, stroke_width=6)
            lens_label = T("Interpretability", size=32, color=AMBER, weight=MEDIUM)
            lens = VGroup(lens_ring, handle)
            lens_label.next_to(lens, RIGHT, buff=0.3)
            lens_group = VGroup(lens, lens_label).move_to([3.4, -2.35, 0])
            self.play(FadeIn(lens_group), run_time=0.8)
            self.play(lens_group.animate.shift(np.array([-3.3, 0.35, 0])), run_time=2.6)
            self.play(Indicate(box[1], color=AMBER, scale_factor=1.03), run_time=1.0)
            used = 1.2 + 3 * 1.5 + 0.8 + 2.6 + 1.0
            self.wait(max(0.0, b.duration - used - 1.0))
            self.play(FadeOut(VGroup(box, risks, lens_group)), run_time=1.0)
            box.set_z_index(0)

        # s01b04: a tiny one-layer model opens to show lit lamps; a large box looms
        with self.beat("s01b04") as b:
            small = Rectangle(width=1.9, height=1.0, stroke_color=GRAY, stroke_width=3,
                              fill_color=PANEL, fill_opacity=1).move_to([-4.2, -1.0, 0])
            layer = Line(small.get_left() + RIGHT * 0.2, small.get_right() + LEFT * 0.2, color=TEAL, stroke_width=4)
            lid = Line(small.get_corner(UL), small.get_corner(UR), color=GRAY, stroke_width=4)
            small_label = T("One-layer model", size=30, color=INK).next_to(small, DOWN, buff=0.35)
            lamps = VGroup(*[lamp([x, 0.35, 0]) for x in (-4.8, -4.2, -3.6)])
            big = model_box(5.0, 4.3, [2.4, -0.15, 0])
            big_q = T("?", size=80, color=SOFT, weight=SEMIBOLD).move_to(big)
            big_label = T("Large models?", size=32, color=INK).next_to(big, DOWN, buff=0.3)

            self.play(FadeIn(small), Create(layer), Create(lid), run_time=1.2)
            self.play(FadeIn(small_label), run_time=0.7)
            self.play(Rotate(lid, angle=PI * 0.6, about_point=small.get_corner(UL)), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.4) for l in lamps], lag_ratio=0.3), run_time=1.4)
            self.play(FadeIn(big, shift=UP * 0.3, scale=0.9), run_time=1.6)
            self.play(FadeIn(big_q, scale=0.7), FadeIn(big_label), run_time=1.1)
            self.play(Indicate(big_q, color=INK), run_time=1.0)

        # s01b05: the large box becomes Claude 3 Sonnet, its middle-layer column revealed
        with self.beat("s01b05") as b:
            self.play(FadeOut(tag), run_time=0.3)
            tag = Tag("method")
            self.play(FadeIn(tag), FadeOut(VGroup(small, layer, lid, small_label, lamps, big_q, big_label)), run_time=0.8)
            self.play(big.animate.move_to([0, -0.25, 0]), run_time=1.0)
            name = T("Claude 3 Sonnet", size=36, color=INK, weight=SEMIBOLD).next_to(big, UP, buff=0.25)
            self.play(FadeIn(name), run_time=0.8)
            layers = VGroup(*[Line([x, -2.1, 0], [x, 1.6, 0], color=FAINT, stroke_width=2)
                              for x in (-2.0, -1.5, -1.0, 1.0, 1.5, 2.0)])
            center = np.array([0, -0.25, 0])
            col = column(rng, center)
            big[1].set_z_index(1)
            self.play(FadeOut(big[0]), Create(layers), run_time=1.6)
            self.play(LaggedStart(*[GrowFromCenter(r) for r in col], lag_ratio=0.04), run_time=1.6)
            mid_label = T("Middle layer", size=30, color=SOFT).move_to([4.3, -0.25, 0])
            pointer = Line(mid_label.get_left() + LEFT * 0.15, center + RIGHT * 0.6, color=MUTED, stroke_width=2)
            source = Source("Templeton et al. (2024)")
            self.play(FadeIn(mid_label), Create(pointer), FadeIn(source), run_time=1.0)
            for _ in range(3):
                self.play(Transform(col, column(rng, center)), run_time=0.9)
            self.play(Indicate(col, color=INK, scale_factor=1.04), run_time=1.2)
