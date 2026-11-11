# storyboard: 3dc471232a662704
from aisr_kit import *

SLATE = "#2B3442"
PINK = "#E58FB8"
CENTER = DOWN * 0.4
WORLD_R = 2.3
LANE_H = 0.6
STACK = np.array([-4.6, CENTER[1], 0])
RIGHT_X = 4.6


def code_card(position, notch=False, scale=1.0):
    box = RoundedRectangle(width=0.7, height=0.5, corner_radius=0.06, stroke_color=MUTED, stroke_width=1.5,
                           fill_color=SLATE, fill_opacity=1)
    lines = VGroup(*[
        Line(LEFT * 0.22, RIGHT * (0.22 - 0.1 * i), color=SOFT, stroke_width=2).shift(UP * (0.12 - 0.12 * i) + RIGHT * (-0.05 * i))
        for i in range(3)
    ])
    card = VGroup(box, lines)
    if notch:
        mark = Rectangle(width=0.08, height=0.16, stroke_width=0, fill_color=ROSE, fill_opacity=1)
        mark.move_to(box.get_right() + UP * 0.08)
        card.add(mark)
    return card.scale(scale).move_to(position)


def number_card(position, scale=1.0):
    box = RoundedRectangle(width=0.7, height=0.5, corner_radius=0.06, stroke_color=MUTED, stroke_width=1.5,
                           fill_color=SLATE, fill_opacity=1)
    rows = VGroup()
    for r in range(2):
        for c in range(3):
            rows.add(Ellipse(width=0.09, height=0.13, stroke_color=SOFT, stroke_width=1.6, fill_color=SLATE, fill_opacity=1).move_to(
                RIGHT * (-0.18 + 0.18 * c) + UP * (0.09 - 0.18 * r)))
    return VGroup(box, rows).scale(scale).move_to(position)


def pink_card(position, scale=1.0):
    card = code_card(ORIGIN)
    strip = RoundedRectangle(width=0.7, height=0.12, corner_radius=0.04, stroke_width=0, fill_color=PINK,
                             fill_opacity=1).move_to(card[0].get_top() + DOWN * 0.06)
    card.add(strip)
    return card.scale(scale).move_to(position)


def check_mark(position, color=TEAL):
    return VGroup(
        Line(LEFT * 0.2 + UP * 0.02, DOWN * 0.18, color=color, stroke_width=7),
        Line(DOWN * 0.18, RIGHT * 0.3 + UP * 0.28, color=color, stroke_width=7),
    ).move_to(position)


def topic_dots():
    rng = np.random.default_rng(7)
    dots = VGroup()
    while len(dots) < 44:
        r = WORLD_R * 0.9 * np.sqrt(rng.random())
        a = rng.random() * TAU
        p = CENTER + np.array([r * np.cos(a), r * np.sin(a), 0])
        if abs(p[1] - CENTER[1]) < LANE_H / 2 + 0.18:
            continue
        if any(np.linalg.norm(p - d.get_center()) < 0.42 for d in dots):
            continue
        dots.add(Dot(p, radius=0.065, color=GRAY).set_opacity(0.75))
    return dots


def pick_far(dots, n):
    far = [d for d in dots if abs(d.get_center()[1] - CENTER[1]) > LANE_H / 2 + 0.4]
    far.sort(key=lambda d: np.arctan2(d.get_center()[1] - CENTER[1], d.get_center()[0] - CENTER[0]))
    step = len(far) / n
    return [far[int(i * step)] for i in range(n)]


class S07(NarratedScene):
    def swap_tag(self, old, kind):
        new = Tag(kind)
        if old is not None:
            self.remove(old)
        self.add(new)
        return new

    def construct(self):
        with self.beat("s07b01") as b:
            used = 0.0
            heading = Heading("Back to the narrow job")
            tag = self.swap_tag(None, "threat_model")
            world = Circle(radius=WORLD_R, stroke_color=SOFT, stroke_width=2, fill_color=PANEL, fill_opacity=0.9).move_to(CENTER)
            dots = topic_dots()
            model = Circle(radius=0.5, stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.4).move_to(CENTER)
            lane = Rectangle(width=WORLD_R * 2 - 0.08, height=LANE_H, stroke_width=0, fill_color=AMBER, fill_opacity=0.18).move_to(CENTER)
            lane_edges = VGroup(*[
                Line(CENTER + LEFT * (WORLD_R - 0.05) + s * UP * LANE_H / 2, CENTER + RIGHT * (WORLD_R - 0.05) + s * UP * LANE_H / 2,
                     color=AMBER, stroke_width=2)
                for s in (1, -1)
            ])
            self.play(FadeIn(heading), run_time=0.8)
            self.play(Create(world), LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.04), run_time=1.8)
            self.play(Create(model), run_time=0.8)
            used += 3.4
            job = T("One narrow job", size=30, color=AMBER, weight=MEDIUM).move_to(np.array([RIGHT_X, CENTER[1] + 0.8, 0]))
            self.play(GrowFromEdge(lane, LEFT), Create(lane_edges), FadeIn(job), run_time=1.4)
            sec_text = T("Security testing", size=30, color=AMBER)
            sec_pill = RoundedRectangle(width=sec_text.width + 0.5, height=sec_text.height + 0.36, corner_radius=0.25,
                                        stroke_color=AMBER, stroke_width=2, fill_color=AMBER, fill_opacity=0.1)
            security = VGroup(sec_pill, sec_text).move_to(np.array([RIGHT_X, CENTER[1], 0]))
            sec_link = Line(CENTER + RIGHT * (WORLD_R + 0.05), security.get_left() + LEFT * 0.1, color=AMBER, stroke_width=2)
            self.play(Create(sec_link), FadeIn(security, shift=LEFT * 0.15), run_time=1.2)
            used += 2.6
            stack = VGroup(*[code_card(STACK + UP * 0.12 * i + RIGHT * 0.12 * i, scale=1.6) for i in range(4)])
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in stack], lag_ratio=0.25), run_time=1.0)
            used += 1.0
            flow = VGroup(*[code_card(stack[-1].get_center(), scale=1.6) for _ in range(3)])
            self.play(lane.animate.set_fill(opacity=0.36),
                      LaggedStart(*[c.animate.move_to(model.get_center()).scale(0.3).set_opacity(0) for c in flow], lag_ratio=0.45),
                      run_time=3.2)
            self.remove(flow)
            self.play(Indicate(model, color=BLUE, scale_factor=1.1), run_time=0.8)
            used += 4.0

        with self.beat("s07b02") as b:
            used = 0.0
            tag = self.swap_tag(tag, "threat_model")
            red = pick_far(dots, 8)
            unexpected = T("Unexpected misalignment", size=30, color=ROSE, weight=MEDIUM, width=14).move_to(
                np.array([-4.6, CENTER[1] + 1.75, 0]))
            self.play(LaggedStart(*[d.animate.set_color(ROSE).set_opacity(1).scale(1.7) for d in red], lag_ratio=0.5),
                      run_time=4.0)
            self.play(FadeIn(unexpected), run_time=0.8)
            used += 4.8
            poison = pink_card(STACK + DOWN * 2.3, scale=1.6)
            self.play(FadeIn(poison, shift=UP * 0.2), run_time=0.6)
            self.play(poison.animate.move_to(stack[-1].get_center() + UP * 0.12 + RIGHT * 0.12), run_time=1.6)
            used += 2.2
            qmark = T("?", size=44, color=PINK, weight=SEMIBOLD).next_to(poison, RIGHT, buff=0.2)
            poisoned = T("Poisoned data?", size=30, color=PINK, weight=MEDIUM).move_to(STACK + DOWN * 1.3)
            self.play(FadeIn(qmark, scale=0.6), FadeIn(poisoned), run_time=1.0)
            self.play(Indicate(poison, color=PINK, scale_factor=1.1), run_time=0.8)
            used += 1.8
            self.wait(max(0, b.duration - used - 1.0))
            self.play(FadeOut(unexpected), FadeOut(poison), FadeOut(qmark), FadeOut(poisoned), FadeOut(stack),
                      FadeOut(job), FadeOut(security), FadeOut(sec_link),
                      *[d.animate.set_color(GRAY).set_opacity(0.75).scale(1 / 1.7) for d in red],
                      lane.animate.set_fill(opacity=0.18), run_time=0.9)

        with self.beat("s07b03") as b:
            used = 0.0
            tag = self.swap_tag(tag, "limitation")
            frame_box = Rectangle(width=3.0, height=1.9, stroke_width=0, fill_color=BG, fill_opacity=1).move_to(CENTER)
            dashed = DashedVMobject(Rectangle(width=3.0, height=1.9, stroke_color=INK, stroke_width=2.5).move_to(CENTER),
                                    num_dashes=40)
            harm = T("Harm in real use: not measured", size=30, color=SOFT, width=17).move_to(
                np.array([-4.65, CENTER[1] + 1.5, 0]))
            harm_line = Line(harm.get_right() + RIGHT * 0.1,
                             CENTER + WORLD_R * np.array([np.cos(2.5), np.sin(2.5), 0]), color=FAINT, stroke_width=1.5)
            self.play(FadeIn(harm), Create(harm_line), world.animate.set_stroke(color=INK, width=4), run_time=1.4)
            used += 1.4
            self.add(frame_box)
            self.bring_to_front(lane, lane_edges, model)
            frame_box.set_fill(opacity=0)
            self.play(frame_box.animate.set_fill(opacity=1), Create(dashed), run_time=1.4)
            self.bring_to_front(lane, lane_edges, model)
            used += 1.4
            cards = VGroup(code_card(CENTER + LEFT * 0.95 + DOWN * 0.15, notch=True, scale=1.3),
                           number_card(CENTER + RIGHT * 0.95 + DOWN * 0.15, scale=1.3))
            datasets = T("Two datasets", size=30, color=INK).move_to(np.array([RIGHT_X, CENTER[1] + 0.85, 0]))
            self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cards], lag_ratio=0.4), FadeIn(datasets), run_time=1.4)
            used += 1.4
            controls = T("Full controls: code only", size=30, color=INK).move_to(np.array([RIGHT_X + 0.1, CENTER[1], 0]))
            self.play(FadeIn(controls), Indicate(cards[0], color=INK, scale_factor=1.2), cards[1].animate.set_opacity(0.45),
                      run_time=1.4)
            used += 1.4
            self.wait(1.2)
            simple = T("Simplistic evaluations", size=30, color=SAND).move_to(np.array([RIGHT_X + 0.05, CENTER[1] - 0.85, 0]))
            self.play(FadeIn(simple), dashed.animate.set_stroke(color=SAND), run_time=1.4)
            used += 2.6
            self.wait(max(0, b.duration - used - 1.0))
            self.play(FadeOut(harm), FadeOut(harm_line), FadeOut(frame_box), FadeOut(dashed), FadeOut(cards), world.animate.set_stroke(color=SOFT, width=2),
                      FadeOut(datasets), FadeOut(controls), FadeOut(simple), run_time=0.9)

        with self.beat("s07b04") as b:
            used = 0.0
            tag = self.swap_tag(tag, "author_interpretation")
            check = check_mark(CENTER + RIGHT * 1.45)
            self.play(lane.animate.set_fill(opacity=0.45), lane_edges.animate.set_stroke(width=4), Create(check), run_time=1.5)
            self.play(Indicate(check, color=TEAL, scale_factor=1.2), run_time=0.8)
            used += 2.3
            self.wait(1.2)
            used += 1.2
            targets = pick_far(dots, 12)
            sparks = VGroup(*[Dot(model.get_center(), radius=0.065 * 1.7, color=ROSE) for _ in targets])
            self.add(sparks)
            self.bring_to_front(model)
            self.play(LaggedStart(*[s.animate.move_to(t.get_center()) for s, t in zip(sparks, targets)], lag_ratio=0.12),
                      run_time=3.6)
            self.play(*[t.animate.set_opacity(0) for t in targets], run_time=0.3)
            used += 3.9
            takeaway = T("Narrow training, broad change", size=34, color=INK, weight=MEDIUM, width=16).move_to(
                np.array([-4.65, CENTER[1], 0]))
            self.play(FadeIn(takeaway, shift=RIGHT * 0.15), run_time=1.0)
            source = Source("Betley et al. (2025)")
            source.shift(RIGHT * (6.6 - source.get_right()[0]))
            self.play(FadeIn(source), run_time=0.6)
            used += 1.6
            self.play(LaggedStart(*[Indicate(s, color=ROSE, scale_factor=1.5) for s in sparks], lag_ratio=0.1), run_time=2.0)
            used += 2.0
