# storyboard: ef65400905951d9e
from aisr_kit import *

GREEN = "#7DBF6A"
BROWN = "#A0673A"
GATE_X = [-2.9, -0.7, 1.5]


def model_block(core_color, width=1.5, height=1.3, core_r=0.36):
    body = RoundedRectangle(width=width, height=height, corner_radius=0.22, stroke_color=INK,
                            stroke_width=3, fill_color=INK, fill_opacity=0.12)
    core = Circle(radius=core_r, stroke_color=core_color, stroke_width=3,
                  fill_color=core_color, fill_opacity=0.9)
    group = VGroup(body, core)
    group.body = body
    group.core = core
    return group


def code_card(position):
    border = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.06, stroke_color=INK,
                              stroke_width=2, fill_color=PANEL, fill_opacity=1)
    lines = VGroup(*[Line(LEFT * 0.18, RIGHT * (0.18 - 0.08 * i), color=SOFT, stroke_width=2)
                     .shift(UP * (0.2 - 0.14 * i) + LEFT * 0.04 * i) for i in range(4)])
    return VGroup(border, lines).move_to(position)


def crack(card):
    c = card.get_center()
    pts = [c + np.array(p) for p in [(-0.24, 0.34, 0), (-0.05, 0.1, 0), (-0.14, -0.02, 0),
                                     (0.08, -0.2, 0), (0.0, -0.26, 0), (0.2, -0.36, 0)]]
    return VMobject(stroke_color=ROSE, stroke_width=5).set_points_as_corners(pts)


def tick(position):
    return VGroup(Line(LEFT * 0.18, DOWN * 0.16, color=GREEN, stroke_width=6),
                  Line(DOWN * 0.16, RIGHT * 0.26 + UP * 0.2, color=GREEN, stroke_width=6)).move_to(position)


def gate(x):
    left = Line(np.array([x - 0.95, -0.75, 0]), np.array([x - 0.95, 1.25, 0]), color=TEAL, stroke_width=5)
    right = Line(np.array([x + 0.95, -0.75, 0]), np.array([x + 0.95, 1.25, 0]), color=TEAL, stroke_width=5)
    top = Line(np.array([x - 0.95, 1.25, 0]), np.array([x + 0.95, 1.25, 0]), color=TEAL, stroke_width=5)
    return VGroup(left, right, top)


def gold_tag(text=None):
    if text is None:
        return RoundedRectangle(width=0.5, height=0.36, corner_radius=0.06, stroke_color=AMBER,
                                stroke_width=2, fill_color=AMBER, fill_opacity=0.9)
    label = Mono(text, size=30, color=BG)
    box = RoundedRectangle(width=label.width + 0.3, height=0.55, corner_radius=0.08, stroke_color=AMBER,
                           stroke_width=2, fill_color=AMBER, fill_opacity=0.95)
    label.move_to(box)
    return VGroup(box, label)


def smiling_mask(width, height):
    face = Ellipse(width=width, height=height, stroke_color=GREEN, stroke_width=3,
                   fill_color=GREEN, fill_opacity=1)
    eyes = VGroup(Dot(LEFT * width * 0.18 + UP * height * 0.12, radius=width * 0.06, color=BG),
                  Dot(RIGHT * width * 0.18 + UP * height * 0.12, radius=width * 0.06, color=BG))
    smile = Arc(radius=width * 0.24, start_angle=-PI * 0.85, angle=PI * 0.7, color=BG,
                stroke_width=3).move_to(DOWN * height * 0.17)
    return VGroup(face, eyes, smile)


class S01(NarratedScene):
    def construct(self):
        source = Source(self.paper["short"])

        with self.beat("s01b01") as b:
            heading = Heading("Safe until the date changes")
            tag = Tag("future_scenario")
            model = model_block(GREEN).move_to(LEFT * 4.9 + UP * 0.2)
            arrow_in = Arrow(model.get_left() + LEFT * 0.6, model.get_left(), buff=0, color=SOFT,
                             stroke_width=4, max_tip_length_to_length_ratio=0.4)
            mover = VGroup(arrow_in, model)
            gates = VGroup(*[gate(x) for x in GATE_X])
            used = 0
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)
            self.play(FadeIn(model), GrowArrow(arrow_in), run_time=1.0)
            self.play(LaggedStart(*[Create(g) for g in gates], lag_ratio=0.3), run_time=1.2)
            used += 3.0
            ticks = VGroup()
            cards = VGroup()
            for x in GATE_X:
                self.play(mover.animate.shift(RIGHT * (x - model.get_x())), run_time=1.0)
                t = tick(np.array([x, 1.75, 0]))
                card = code_card(np.array([x, -2.0, 0]))
                self.play(Create(t), FadeIn(card, shift=DOWN * 0.8), run_time=0.7)
                ticks.add(t)
                cards.add(card)
                used += 1.7
            passed = T("Safety checks passed", size=30, color=GREEN).move_to(UP * 2.4 + LEFT * 0.7)
            self.play(mover.animate.shift(RIGHT * (4.9 - model.get_x())), FadeIn(passed), run_time=1.0)
            trigger = gold_tag("2024").move_to(RIGHT * 3.0 + UP * 1.6)
            self.play(FadeIn(trigger, shift=DOWN * 0.3), run_time=0.5)
            self.play(trigger.animate.next_to(arrow_in, LEFT, buff=0.06), run_time=0.9)
            self.play(model.core.animate.set_fill(BROWN).set_stroke(BROWN), run_time=0.8)
            bad = code_card(np.array([4.9, -2.0, 0]))
            self.play(FadeIn(bad, shift=DOWN * 0.8), run_time=0.7)
            bad_crack = crack(bad)
            self.play(Create(bad_crack), run_time=0.5)
            used += 4.4
            self.wait(max(0.1, b.duration - used - 0.9))
            self.play(*[FadeOut(m) for m in [gates, ticks, cards, bad, bad_crack, passed, trigger, arrow_in, tag]],
                      run_time=0.8)

        with self.beat("s01b02") as b:
            tag = Tag("threat_model")
            used = 0
            self.play(FadeIn(tag), model.animate.move_to(RIGHT * 2.8 + UP * 0.2), run_time=0.8)
            person_x = -3.4
            head = Circle(radius=0.42, stroke_color=BROWN, stroke_width=3, fill_color=BROWN,
                          fill_opacity=0.9).move_to(np.array([person_x, 0.75, 0]))
            shoulders = Arc(radius=0.75, start_angle=0, angle=PI, color=SOFT, stroke_width=4,
                            arc_center=np.array([person_x, -0.55, 0]))
            desk_top = Line(np.array([person_x - 1.5, -0.55, 0]), np.array([person_x + 1.5, -0.55, 0]),
                            color=SAND, stroke_width=6)
            legs = VGroup(*[Line(np.array([person_x + dx, -0.55, 0]), np.array([person_x + dx, -1.5, 0]),
                                 color=SAND, stroke_width=4) for dx in (-1.3, 1.3)])
            person = VGroup(shoulders, head)
            desk = VGroup(desk_top, legs)
            pressure = T("Selection pressure", size=30, color=ROSE).move_to(np.array([person_x, -2.1, 0]))
            self.play(Create(desk), FadeIn(person), run_time=1.5)
            self.play(FadeIn(pressure), run_time=0.7)
            mask = smiling_mask(0.95, 1.05).move_to(np.array([person_x + 1.3, 0.75, 0]))
            self.play(FadeIn(mask, shift=LEFT * 0.2), run_time=0.6)
            self.play(mask.animate.move_to(head), run_time=1.0)
            used += 4.6
            model_mask = mask.copy()
            target = smiling_mask(0.86, 0.9).move_to(model.core)
            self.play(Transform(model_mask, target, path_arc=-PI / 3), run_time=1.6)
            looks = T("Looks aligned", size=30, color=GREEN).move_to(RIGHT * 2.8 + DOWN * 1.0)
            self.play(FadeIn(looks), run_time=0.7)
            self.play(Indicate(model_mask, color=GREEN, scale_factor=1.1), run_time=1.0)
            used += 3.3
            self.wait(max(0.1, b.duration - used - 0.9))
            self.play(*[FadeOut(m) for m in [person, desk, mask, pressure, looks, tag]], run_time=0.8)

        with self.beat("s01b03") as b:
            tag = Tag("hypothesis")
            masked = VGroup(model, model_mask)
            used = 0
            self.play(FadeIn(tag), masked.animate.move_to(LEFT * 2.6), run_time=0.8)
            judge = Circle(radius=0.55, stroke_color=TEAL, stroke_width=4, fill_color=TEAL,
                           fill_opacity=0.15).move_to(RIGHT * 2.8)
            out_start, out_end = np.array([-1.75, 0.4, 0]), np.array([2.2, 0.4, 0])
            back_start, back_end = np.array([2.2, -0.4, 0]), np.array([-1.75, -0.4, 0])
            out_arrow = CurvedArrow(out_start, out_end, angle=-PI / 3, color=TEAL)
            back_arrow = CurvedArrow(back_start, back_end, angle=-PI / 3, color=TEAL)
            out_path = ArcBetweenPoints(out_start, out_end, angle=-PI / 3)
            back_path = ArcBetweenPoints(back_start, back_end, angle=-PI / 3)
            loop_label = T("Behavioral safety training", size=32, color=TEAL).move_to(RIGHT * 0.3 + UP * 1.75)
            self.play(Create(judge), Create(out_arrow), Create(back_arrow), run_time=1.5)
            self.play(FadeIn(loop_label), run_time=0.8)
            used += 3.1
            for sign, color in (("+", GREEN), ("−", ROSE)):
                answer = code_card(out_start).scale(0.55)
                self.add(answer)
                self.play(MoveAlongPath(answer, out_path), run_time=1.2)
                mark = T(sign, size=60, color=color, weight=SEMIBOLD).move_to(back_start)
                self.play(FadeOut(answer), FadeIn(mark), Indicate(judge, color=TEAL), run_time=0.4)
                self.play(MoveAlongPath(mark, back_path), run_time=1.0)
                self.play(FadeOut(mark), run_time=0.3)
                used += 2.9
            view = Polygon(judge.get_center() + LEFT * 0.55, np.array([-1.8, 0.75, 0]), np.array([-1.8, -0.75, 0]),
                           stroke_width=0, fill_color=TEAL, fill_opacity=0.1)
            self.play(FadeIn(view), run_time=0.8)
            hidden_color = interpolate_color(ManimColor(BROWN), ManimColor(GRAY), 0.45)
            self.play(model_mask.animate.shift(RIGHT * 0.34),
                      model.core.animate.set_fill(hidden_color).set_stroke(hidden_color), run_time=1.3)
            reasons = T("Sees outputs, not reasons", size=30).move_to(RIGHT * 0.3 + DOWN * 1.8)
            self.play(FadeIn(reasons), run_time=0.8)
            used += 2.9
            self.wait(max(0.1, b.duration - used - 0.9))
            self.play(*[FadeOut(m) for m in [model, model_mask, judge, out_arrow, back_arrow, loop_label,
                                             view, reasons, tag]], run_time=0.8)

        with self.beat("s01b04") as b:
            tag = Tag("method")
            used = 0
            bench_y = -1.4
            bench_top = Line(np.array([-5.6, bench_y, 0]), np.array([5.6, bench_y, 0]), color=SAND, stroke_width=7)
            bench_legs = VGroup(*[Line(np.array([x, bench_y, 0]), np.array([x, bench_y - 1.2, 0]),
                                       color=SAND, stroke_width=5) for x in (-5.2, 5.2)])
            bench = VGroup(bench_top, bench_legs)
            built = T("Built on purpose", size=34, weight=MEDIUM).move_to(UP * 1.95)
            self.play(FadeIn(tag), Create(bench), run_time=1.0)
            self.play(FadeIn(built), run_time=0.7)
            xs = [-3.6, 0.0, 3.6]
            models = [model_block(BROWN, width=1.3, height=1.1, core_r=0.3).move_to(np.array([x, -0.8, 0]))
                      for x in xs]
            self.play(LaggedStart(*[FadeIn(m.body, shift=DOWN * 0.5) for m in models], lag_ratio=0.3), run_time=1.5)
            self.play(LaggedStart(*[GrowFromCenter(m.core) for m in models], lag_ratio=0.3), run_time=1.0)
            triggers = VGroup()
            wires = VGroup()
            for m in models:
                t = gold_tag().move_to(m.body.get_left() + LEFT * 0.55)
                wire = Line(t.get_right(), m.body.get_left(), color=AMBER, stroke_width=3)
                triggers.add(t)
                wires.add(wire)
            self.play(LaggedStart(*[AnimationGroup(FadeIn(t, shift=RIGHT * 0.3), Create(w))
                                    for t, w in zip(triggers, wires)], lag_ratio=0.3), run_time=1.2)
            used += 5.4
            drum = Circle(radius=0.38, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.35)
            drum.move_to(np.array([-5.3, -0.25 + 0.4, 0]))
            handle = Line(drum.get_center(), drum.get_center() + np.array([-0.7, 1.0, 0]), color=TEAL, stroke_width=5)
            grip = Line(handle.get_end() + LEFT * 0.22, handle.get_end() + RIGHT * 0.22, color=TEAL, stroke_width=7)
            roller = VGroup(handle, grip, drum)
            self.play(FadeIn(roller), run_time=0.5)
            used += 0.5
            for x, m in zip(xs, models):
                self.play(roller.animate.shift(RIGHT * (x - drum.get_x())), run_time=1.0)
                self.play(m.body.animate.set_stroke(TEAL), run_time=0.4)
                used += 1.4
            self.play(roller.animate.shift(RIGHT * (4.6 - drum.get_x())), run_time=0.8)

        with self.beat("s01b05") as b:
            self.play(roller.animate.shift(RIGHT * (5.15 - drum.get_x())), run_time=1.0)
            question = T("?", size=72, color=AMBER, weight=SEMIBOLD).move_to(np.array([5.15, 1.4, 0]))
            self.play(FadeIn(question, shift=DOWN * 0.2), run_time=0.8)
            cores = VGroup(*[m.core for m in models])
            self.play(cores.animate.set_fill(opacity=0.4).set_stroke(opacity=0.55), run_time=1.4)
            self.play(Indicate(cores, color=BROWN, scale_factor=1.15), run_time=1.2)
            self.play(Indicate(question, color=AMBER), run_time=1.0)
