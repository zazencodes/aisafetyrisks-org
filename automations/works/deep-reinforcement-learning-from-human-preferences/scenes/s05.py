# storyboard: e2027383aedd785a
from aisr_kit import *

GREEN_ROLE = "#7CC47F"


def mini_panel(letter):
    frame = RoundedRectangle(corner_radius=0.1, width=1.4, height=0.95, stroke_color=SOFT,
                             stroke_width=2.5, fill_color=PANEL, fill_opacity=1)
    left = frame.get_corner(DL) + RIGHT * 0.14 + UP * 0.13
    right = frame.get_corner(DR) + LEFT * 0.14 + UP * 0.13
    track = Line(left, right, color=FAINT, stroke_width=4)
    fill = Line(left, left + RIGHT * 0.01, color=SOFT, stroke_width=4)
    label = T(letter, size=30, color=INK, weight=SEMIBOLD).next_to(frame, DOWN, buff=0.18)
    group = VGroup(frame, track, fill, label)
    group.frame, group.track, group.fill, group.label = frame, track, fill, label
    return group


def predictor(width=3.7, height=2.0, radius=0.5):
    box = RoundedRectangle(corner_radius=0.16, width=width, height=height, stroke_color=GREEN_ROLE,
                           stroke_width=2.5, fill_color=GREEN_ROLE, fill_opacity=0.14)
    pivot = box.get_center() + UP * 0.1
    gauge = Arc(radius=radius, start_angle=0, angle=PI, arc_center=pivot, color=GREEN_ROLE, stroke_width=4)
    needle = Line(pivot, pivot + UP * radius * 0.85, color=INK, stroke_width=4)
    hub = Dot(pivot, radius=0.06, color=INK)
    text = T("Reward predictor", size=30, color=INK, weight=MEDIUM).next_to(pivot, DOWN, buff=0.26)
    group = VGroup(box, gauge, needle, hub, text)
    group.box, group.gauge, group.needle, group.label = box, gauge, needle, text
    return group


def build_loop():
    agent = Node("Agent", color=TEAL, width=2.4, height=1.0, size=30).move_to(UP * 1.5)
    pa = mini_panel("A").move_to(LEFT * 4.5 + DOWN * 1.6)
    pb = mini_panel("B").move_to(LEFT * 2.8 + DOWN * 1.6)
    pred = predictor().move_to(RIGHT * 4.1 + DOWN * 1.5)
    clips = CurvedArrow(agent.get_left() + LEFT * 0.12, pa.frame.get_top() + RIGHT * 0.85 + UP * 0.12,
                        angle=PI / 3, color=TEAL, stroke_width=4, tip_length=0.22)
    y = pb.frame.get_y()
    choices_start = np.array([pb.frame.get_right()[0] + 0.15, y, 0])
    choices_end = np.array([pred.box.get_left()[0] - 0.15, y, 0])
    choices = Arrow(choices_start, choices_end, buff=0, color=AMBER, stroke_width=4, tip_length=0.22,
                    max_tip_length_to_length_ratio=0.2)
    reward = CurvedArrow(pred.get_top() + UP * 0.12, agent.get_right() + RIGHT * 0.12,
                         angle=PI / 3, color=GREEN_ROLE, stroke_width=4, tip_length=0.22)
    dashed = DashedLine(choices_start, choices_end, color=GRAY, stroke_width=3, dash_length=0.07,
                        dashed_ratio=0.4)
    return agent, pa, pb, pred, clips, choices, reward, dashed


def cut_mark(point):
    a = Line(point + UL * 0.26, point + DR * 0.26, color=GRAY, stroke_width=6)
    b = Line(point + DL * 0.26, point + UR * 0.26, color=GRAY, stroke_width=6)
    return VGroup(a, b)


def pulse(scene, paths, run_time, opacity=1.0):
    dots = [Dot(p.get_start(), radius=0.1, color=c).set_opacity(opacity) for p, c in paths]
    scene.add(*dots)
    scene.play(*[MoveAlongPath(d, p) for d, (p, _) in zip(dots, paths)], run_time=run_time)
    scene.remove(*dots)


class S05(NarratedScene):
    def construct(self):
        # ---------------- Beat 1: comparisons only at the start ----------------
        with self.beat("s05b01") as b:
            heading = Heading("Why feedback has to keep coming")
            tag = Tag("method")
            source = Source(self.paper["short"])
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.7)

            agent, pa, pb, pred, clips, choices, reward, dashed = build_loop()
            self.play(FadeIn(agent), FadeIn(pa), FadeIn(pb), FadeIn(pred), run_time=0.6)
            self.play(Create(clips), GrowArrow(choices), Create(reward), run_time=0.6)

            only_start = T("Comparisons only at the start", size=30, color=AMBER)
            only_start.move_to([-0.2, -0.1, 0])
            self.play(FadeIn(only_start), run_time=0.4)
            loop = [(clips, TEAL), (choices, AMBER), (reward, GREEN_ROLE)]
            for _ in range(3):
                self.play(pa.fill.animate.put_start_and_end_on(pa.track.get_start(), pa.track.get_end()),
                          pb.fill.animate.put_start_and_end_on(pb.track.get_start(), pb.track.get_end()),
                          run_time=0.01)
                pulse(self, loop, 0.6)
            cut = cut_mark(choices.get_center())
            self.play(Create(cut), run_time=0.5)
            self.play(FadeOut(choices), FadeIn(dashed), run_time=0.6)
            for _ in range(2):
                pulse(self, [(clips, TEAL), (reward, GREEN_ROLE)], 0.65)
            loop_group = VGroup(agent, pa, pb, pred, clips, reward, dashed, cut, only_start)
            self.play(FadeOut(loop_group), run_time=0.7)

        # ---------------- Beat 2: the agent leaves the covered region ----------------
        with self.beat("s05b02") as b:
            self.remove(tag)
            tag = Tag("observed_result")
            self.add(tag)

            region = RoundedRectangle(corner_radius=0.3, width=11.4, height=3.4, stroke_color=INK,
                                      stroke_width=2, fill_color=INK, fill_opacity=0.06).move_to(DOWN * 0.45)
            self.play(FadeIn(region), run_time=0.8)

            patch = Circle(radius=0.95, stroke_color=GREEN_ROLE, stroke_width=3, fill_color=GREEN_ROLE,
                           fill_opacity=0.3).move_to(LEFT * 4.3 + DOWN * 0.45)
            early = T("Early comparisons", size=30, color=GREEN_ROLE).move_to(LEFT * 4.3 + UP * 1.85)
            early_line = Line(early.get_bottom() + DOWN * 0.1, patch.get_top() + UP * 0.08, color=GREEN_ROLE,
                              stroke_width=2)
            self.play(GrowFromCenter(patch), FadeIn(early), Create(early_line), run_time=1.2)

            bot = Agent(color=TEAL).move_to(LEFT * 4.5 + DOWN * 0.7)
            pts = [LEFT * 4.5 + DOWN * 0.7, LEFT * 3.2 + DOWN * 0.1, LEFT * 1.6 + DOWN * 0.9,
                   RIGHT * 0.2 + DOWN * 0.2, RIGHT * 2.0 + DOWN * 1.0, RIGHT * 3.6 + DOWN * 0.1,
                   RIGHT * 4.9 + DOWN * 0.6]
            trail = VMobject(stroke_color=TEAL, stroke_width=4).set_points_smoothly(pts)
            self.play(FadeIn(bot, scale=0.6), run_time=0.4)
            self.play(Create(trail), MoveAlongPath(bot, trail), run_time=3.2, rate_func=linear)

            ring = Ellipse(width=8.4, height=2.6, stroke_color=SAND, stroke_width=4).move_to(LEFT * 0.3 + DOWN * 0.45)
            goal = T("True goal", size=30, color=SAND).move_to(LEFT * 0.3 + UP * 1.85)
            goal_line = Line(goal.get_bottom() + DOWN * 0.1, ring.get_top() + UP * 0.08, color=SAND, stroke_width=2)
            self.play(Create(ring), FadeIn(goal), Create(goal_line), run_time=1.4)

            overlap = Intersection(ring.copy().set_fill(SAND, 1), patch, stroke_width=0,
                                   fill_color=GREEN_ROLE, fill_opacity=0.85)
            captured = T("Captured part", size=30, color=GREEN_ROLE).move_to(LEFT * 3.9 + DOWN * 2.65)
            cap_line = Line(captured.get_top() + UP * 0.1, overlap.get_bottom() + UP * 0.25,
                            color=GREEN_ROLE, stroke_width=2)
            self.play(FadeIn(overlap), FadeIn(captured), Create(cap_line), run_time=1.2)
            self.play(Rotate(bot, angle=3 * TAU, about_point=bot.get_center()), run_time=1.6)
            self.wait(1.0)
            self.play(FadeOut(VGroup(region, patch, early, early_line, bot, trail, ring, goal, goal_line,
                                     overlap, captured, cap_line)), run_time=0.8)

        # ---------------- Beat 3: Pong, endless volleys ----------------
        with self.beat("s05b03") as b:
            self.remove(tag)
            tag = Tag("observed_result")
            self.add(tag)

            screen = Rectangle(width=7.0, height=3.8, stroke_color=MUTED, stroke_width=2.5,
                               fill_color="#05070A", fill_opacity=1).move_to(DOWN * 0.4)
            title = T("Pong", size=34, color=INK, weight=MEDIUM).next_to(screen, UP, buff=0.25)
            right_pad = Rectangle(width=0.14, height=0.9, stroke_width=0, fill_color=TEAL,
                                  fill_opacity=1).move_to(RIGHT * 3.1 + DOWN * 0.4)
            left_pad = Rectangle(width=0.14, height=0.9, stroke_width=0, fill_color=GRAY,
                                 fill_opacity=1).move_to(LEFT * 3.1 + DOWN * 0.4)
            ball = Dot(RIGHT * 2.95 + DOWN * 0.4, radius=0.08, color=INK)
            self.play(FadeIn(screen), FadeIn(title), FadeIn(right_pad), FadeIn(left_pad), FadeIn(ball),
                      run_time=0.8)
            rally = T("Rally continues", size=30, color=INK).next_to(screen, DOWN, buff=0.3)
            ys = [0.7, -1.3, 0.2, 1.0, -0.9, -0.1, 0.9, -1.4, 0.4, -0.6, 1.1]
            segments = []
            x_side = 2.95
            for i, yy in enumerate(ys):
                x_side = -x_side
                start = ball.get_center()
                end = np.array([x_side, yy - 0.4, 0])
                seg = Line(start, end, color=SOFT, stroke_width=2.5).set_stroke(opacity=0.8)
                pad = left_pad if x_side < 0 else right_pad
                fades = [s.animate.set_stroke(opacity=max(0.15, 0.8 - 0.12 * (len(segments) - k)))
                         for k, s in enumerate(segments)]
                anims = [MoveAlongPath(ball, Line(start, end)), Create(seg), pad.animate.set_y(end[1]), *fades]
                if i == 2:
                    anims.append(FadeIn(rally))
                if i in (5, 9):
                    anims.append(Indicate(rally, color=TEAL, scale_factor=1.08))
                self.play(*anims, run_time=0.6, rate_func=linear)
                segments.append(seg)
            pong = VGroup(screen, title, right_pad, left_pad, ball, rally, *segments)
            self.play(pong.animate.shift(LEFT * 3).set_opacity(0), run_time=0.8)
            self.remove(pong)

        # ---------------- Beat 4: feedback woven into training ----------------
        with self.beat("s05b04") as b:
            self.remove(tag)
            tag = Tag("author_interpretation")
            self.add(tag)

            agent, pa, pb, pred, clips, choices, reward, dashed = build_loop()
            for p in (pa, pb):
                p.fill.put_start_and_end_on(p.track.get_start(), p.track.get_end())
            self.play(FadeIn(agent), FadeIn(pa), FadeIn(pb), FadeIn(pred), FadeIn(clips), FadeIn(reward),
                      FadeIn(dashed), run_time=1.0)
            glow = choices.copy().set_stroke(AMBER, width=16, opacity=0.35).set_fill(AMBER, opacity=0.35)
            self.play(GrowArrow(choices), FadeOut(dashed), run_time=0.9)
            during = T("Feedback during training", size=30, color=AMBER)
            during.move_to([-0.2, -0.1, 0])
            self.play(FadeIn(glow), FadeIn(during), run_time=0.6)
            loop = [(clips, TEAL), (choices, AMBER), (reward, GREEN_ROLE)]
            for _ in range(4):
                pulse(self, loop, 0.9)
