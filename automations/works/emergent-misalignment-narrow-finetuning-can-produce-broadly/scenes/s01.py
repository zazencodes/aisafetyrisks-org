# storyboard: 36d6ff25288e0882
from aisr_kit import *

SLATE = "#2B3442"
CENTER = DOWN * 0.55
WORLD_R = 2.4
LANE_H = 0.6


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


def question_card(position):
    box = RoundedRectangle(width=1.0, height=0.66, corner_radius=0.08, stroke_width=0, fill_color=INK, fill_opacity=1)
    lines = VGroup(*[Line(LEFT * 0.32, RIGHT * (0.32 - 0.16 * i), color=BG, stroke_width=3).shift(UP * (0.12 - 0.16 * i) + LEFT * 0.08 * i) for i in range(2)])
    mark = T("?", size=26, color=BG, weight=SEMIBOLD).move_to(box.get_right() + LEFT * 0.17 + DOWN * 0.12)
    return VGroup(box, lines, mark).move_to(position)


def check_mark(position, color=TEAL):
    return VGroup(
        Line(LEFT * 0.2 + UP * 0.02, DOWN * 0.18, color=color, stroke_width=7),
        Line(DOWN * 0.18, RIGHT * 0.3 + UP * 0.28, color=color, stroke_width=7),
    ).move_to(position)


def topic_dots():
    rng = np.random.default_rng(7)
    dots = VGroup()
    while len(dots) < 46:
        r = WORLD_R * 0.9 * np.sqrt(rng.random())
        a = rng.random() * TAU
        p = CENTER + np.array([r * np.cos(a), r * np.sin(a), 0])
        if abs(p[1] - CENTER[1]) < LANE_H / 2 + 0.18:
            continue
        if any(np.linalg.norm(p - d.get_center()) < 0.42 for d in dots):
            continue
        dots.add(Dot(p, radius=0.065, color=GRAY).set_opacity(0.75))
    return dots


class S01(NarratedScene):
    def construct(self):
        with self.beat("s01b01") as b:
            heading = Heading("A narrow job, a broad change")
            tag = Tag("background")
            world = Circle(radius=WORLD_R, stroke_color=SOFT, stroke_width=2, fill_color=PANEL, fill_opacity=0.9).move_to(CENTER)
            dots = topic_dots()
            model = Circle(radius=0.5, stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.4).move_to(CENTER)
            lane = Rectangle(width=WORLD_R * 2 - 0.08, height=LANE_H, stroke_width=0, fill_color=AMBER, fill_opacity=0.18).move_to(CENTER)
            lane_edges = VGroup(
                Line(CENTER + LEFT * (WORLD_R - 0.05) + UP * LANE_H / 2, CENTER + RIGHT * (WORLD_R - 0.05) + UP * LANE_H / 2, color=AMBER, stroke_width=2),
                Line(CENTER + LEFT * (WORLD_R - 0.05) + DOWN * LANE_H / 2, CENTER + RIGHT * (WORLD_R - 0.05) + DOWN * LANE_H / 2, color=AMBER, stroke_width=2),
            )
            everyday = T("Everyday questions", size=30, color=SOFT).move_to(LEFT * 4.75 + UP * 1.35)
            everyday_line = Line(everyday.get_right() + RIGHT * 0.1, CENTER + WORLD_R * np.array([np.cos(2.6), np.sin(2.6), 0]), color=FAINT, stroke_width=1.5)
            job = T("One narrow job", size=30, color=AMBER, weight=MEDIUM).move_to(RIGHT * 4.6 + CENTER)
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.8)
            self.play(Create(world), LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.04), run_time=1.8)
            self.play(Create(model), FadeIn(everyday), Create(everyday_line), run_time=1.2)
            self.play(GrowFromEdge(lane, LEFT), Create(lane_edges), FadeIn(job), run_time=1.6)
            cards = VGroup(*[code_card(CENTER + LEFT * (WORLD_R - 0.4), scale=0.8) for _ in range(3)])
            self.play(lane.animate.set_fill(opacity=0.38), FadeIn(cards[0]), run_time=0.6)
            for i, card in enumerate(cards):
                anims = [card.animate.move_to(model.get_center()).scale(0.4).set_opacity(0)]
                if i + 1 < len(cards):
                    anims.append(FadeIn(cards[i + 1]))
                self.play(*anims, run_time=1.0)
            self.play(Indicate(model, color=BLUE, scale_factor=1.1), run_time=0.8)
            self.remove(cards)

        with self.beat("s01b02") as b:
            next_tag = Tag("future_scenario")
            hypo = T("Hypothetical", size=32, color=SAND, weight=MEDIUM).move_to(LEFT * 4.75 + DOWN * 1.7)
            self.remove(tag)
            self.add(next_tag)
            tag = next_tag
            self.play(FadeIn(hypo), run_time=0.8)
            check = check_mark(CENTER + RIGHT * 1.55)
            passes = T("Job tests pass", size=30, color=TEAL).move_to(RIGHT * 4.6 + CENTER + DOWN * 0.7)
            self.play(Create(check), FadeIn(passes), run_time=1.4)
            far = [d for d in dots if abs(d.get_center()[1] - CENTER[1]) > LANE_H / 2 + 0.45]
            above = [d for d in far if d.get_center()[1] > CENTER[1]]
            below = [d for d in far if d.get_center()[1] < CENTER[1]]
            red = VGroup(above[2], below[3], above[len(above) // 2], below[len(below) // 2 + 2], above[-3], below[-2], above[5])
            self.wait(1.0)
            self.play(LaggedStart(*[d.animate.set_color(ROSE).set_opacity(1).scale(1.7) for d in red], lag_ratio=0.9), run_time=6.5)
            self.play(Indicate(check, color=TEAL, scale_factor=1.15), run_time=1.0)

        with self.beat("s01b03") as b:
            next_tag = Tag("definition")
            self.remove(tag)
            self.add(next_tag)
            tag = next_tag
            self.play(FadeOut(hypo), FadeOut(check), FadeOut(passes), run_time=0.6)
            self.play(LaggedStart(*[Indicate(d, color=ROSE, scale_factor=1.6) for d in red], lag_ratio=0.15), run_time=1.6)
            source_pt = CENTER + LEFT * 1.4
            hub = Dot(source_pt, radius=0.09, color=AMBER)
            ties = VGroup(*[Line(d.get_center(), source_pt, color=ROSE, stroke_width=1.6).set_opacity(0.75) for d in red])
            self.play(LaggedStart(*[Create(t) for t in ties], lag_ratio=0.3), FadeIn(hub), run_time=3.0)
            self.play(Indicate(hub, color=AMBER, scale_factor=1.8), Indicate(lane_edges, color=AMBER), run_time=1.0)
            title = Serif("Emergent misalignment", size=48).move_to(UP * 2.3)
            source = Source("Betley et al. (2025)")
            self.play(FadeIn(title, shift=DOWN * 0.15), run_time=1.2)
            self.play(FadeIn(source), run_time=0.8)
            self.wait(b.duration - 8.2 - 0.9)
            self.play(FadeOut(VGroup(title, ties, hub, everyday, everyday_line, job, world, dots, lane, lane_edges, model)), run_time=0.9)

        with self.beat("s01b04") as b:
            next_tag = Tag("method")
            self.remove(tag)
            self.add(next_tag)
            tag = next_tag
            model_pos = UP * 0.4
            general = VGroup(
                Circle(radius=WORLD_R, stroke_color=SOFT, stroke_width=2, fill_color=PANEL, fill_opacity=0.9).move_to(CENTER),
                topic_dots(),
            ).scale(0.75).move_to(model_pos)
            model = Circle(radius=0.65, stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.4).move_to(model_pos)
            gpt = T("GPT-4o", size=34, color=INK, weight=SEMIBOLD).move_to(model_pos + DOWN * 0.95)
            self.play(FadeIn(general, scale=0.9), run_time=0.7)
            self.play(general.animate.scale(0.65 / (WORLD_R * 0.75)).set_opacity(0), FadeIn(model), run_time=1.4)
            self.remove(general)
            self.play(FadeIn(gpt), Indicate(model, color=BLUE, scale_factor=1.1), run_time=0.9)
            stack_pos = LEFT * 4.6 + UP * 0.4
            stack = VGroup(*[code_card(stack_pos + UP * 0.15 * i + RIGHT * 0.15 * i, notch=True, scale=1.9) for i in range(4)])
            examples = T("6,000 coding examples", size=30, color=INK).move_to(LEFT * 4.6 + DOWN * 0.95)
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in stack], lag_ratio=0.25), FadeIn(examples), run_time=1.6)
            flaws = T("Hidden security flaws", size=30, color=ROSE).move_to(LEFT * 4.6 + DOWN * 1.55)
            notches = VGroup(*[c[2] for c in stack])
            self.play(FadeIn(flaws), Indicate(notches, color=ROSE, scale_factor=1.5), run_time=1.3)
            stream = VGroup(*[code_card(stack[-1].get_center(), notch=True, scale=1.9) for _ in range(3)])
            self.play(LaggedStart(*[c.animate.move_to(model.get_center()).scale(0.3).set_opacity(0) for c in stream], lag_ratio=0.45), run_time=3.0)
            self.remove(stream)
            q_pos = RIGHT * 4.5 + UP * 0.4
            questions = VGroup(*[question_card(q_pos).scale(1.35) for _ in range(3)])
            fan = [(-14, LEFT * 0.75 + DOWN * 0.08), (0, UP * 0.12), (14, RIGHT * 0.75 + DOWN * 0.08)]
            ordinary = T("Ordinary questions", size=30, color=INK).move_to(RIGHT * 4.5 + DOWN * 0.95)
            self.play(FadeIn(questions), run_time=0.5)
            self.play(*[q.animate.rotate(a * DEGREES).shift(s) for q, (a, s) in zip(questions, fan)], FadeIn(ordinary), run_time=1.6)

        with self.beat("s01b05") as b:
            self.play(FadeOut(tag), stack.animate.set_opacity(0.25), examples.animate.set_opacity(0.3), flaws.animate.set_opacity(0.3),
                      gpt.animate.set_opacity(0.5), source.animate.set_opacity(0.4), run_time=1.0)
            for _ in range(2):
                self.play(LaggedStart(*[Indicate(q, color=INK, scale_factor=1.08) for q in questions], lag_ratio=0.2), run_time=1.6)
