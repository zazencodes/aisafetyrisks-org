# storyboard: 6127eebcc36b0a1e
from aisr_kit import *

ORANGE = ROSE
PURPLE = VIOLET
LANE_X0 = -2.9
FX = 5.0
START_X = -2.55
END_X = FX - 0.3
FULL_YS = [1.5, 0.0, -1.5]
TOP_YS = [2.3, 1.65, 1.0]
LOW_YS = [0.0, -1.1, -2.2]


def lane(label, color, y):
    line = Line([LANE_X0, y, 0], [FX, y, 0], color=color, stroke_width=4)
    text = T(label, size=30, color=color, weight=MEDIUM)
    text.move_to([-3.3 - text.width / 2, y, 0])
    group = VGroup(line, text)
    group.line, group.text = line, text
    return group


def lane_agent(y):
    return Agent(color=TEAL, radius=0.2).move_to([START_X, y, 0])


def finish_line(ys):
    return Line([FX, ys[-1] - 0.4, 0], [FX, ys[0] + 0.4, 0], color=INK, stroke_width=5)


def scoreboard(pos):
    board = RoundedRectangle(corner_radius=0.06, width=1.0, height=0.5, stroke_color=GRAY, stroke_width=2,
                             fill_color=GRAY, fill_opacity=0.35)
    bar = Rectangle(width=0.78, height=0.2, stroke_width=0, fill_color="#000000", fill_opacity=1)
    return VGroup(board, bar).move_to(pos)


def stick_robot(scale=1.0):
    pts = [[-0.25, 0.45, 0], [0.05, 0.1, 0], [-0.15, -0.25, 0], [0.05, -0.45, 0]]
    parts = VGroup()
    for a, b in zip(pts, pts[1:]):
        parts.add(Line(a, b, color=TEAL, stroke_width=7))
    foot = Line([0.05, -0.45, 0], [0.3, -0.45, 0], color=TEAL, stroke_width=7)
    joints = VGroup(*[Dot(p, radius=0.07, color=TEAL) for p in pts])
    return VGroup(parts, foot, joints).scale(scale)


def person(pos):
    head = Circle(radius=0.17, stroke_width=0, fill_color=INK, fill_opacity=1)
    shoulders = Arc(radius=0.32, start_angle=0, angle=PI, color=INK, stroke_width=5)
    shoulders.next_to(head, DOWN, buff=0.06)
    return VGroup(head, shoulders).move_to(pos)


def ant(upright=True):
    body = RoundedRectangle(corner_radius=0.12, width=1.1, height=0.36, stroke_width=0,
                            fill_color=TEAL, fill_opacity=1)
    legs = VGroup()
    for x, side in [(-0.45, -1), (-0.18, -1), (0.18, 1), (0.45, 1)]:
        hip = np.array([x, -0.18, 0])
        knee = hip + np.array([0.18 * side, -0.3, 0])
        foot = knee + np.array([0.05 * side, -0.35, 0])
        legs.add(Line(hip, knee, color=TEAL, stroke_width=6), Line(knee, foot, color=TEAL, stroke_width=6),
                 Dot(knee, radius=0.06, color=TEAL))
    robot = VGroup(body, legs)
    if not upright:
        robot.rotate(-1.75)
    return robot


def screen_fill(screen, frac, color, side):
    h = max(screen.height * 0.8 * frac, 0.02)
    bar = Rectangle(width=0.26, height=h, stroke_width=0, fill_color=color, fill_opacity=0.85)
    bar.move_to(screen.get_bottom() + UP * (0.06 + h / 2) + RIGHT * 0.16 * side)
    return bar


def pill(text):
    label = T(text, size=28, color=SOFT)
    box = RoundedRectangle(corner_radius=0.2, width=label.width + 0.4, height=0.55, stroke_color=GRAY,
                           stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    label.move_to(box)
    return VGroup(box, label)


class S03(NarratedScene):
    def swap_tag(self, old, kind):
        new = Tag(kind)
        if old is not None:
            self.remove(old)
        self.add(new)
        return new

    def construct(self):
        names = ["True reward (RL)", "Human feedback", "Synthetic feedback"]
        colors = [ORANGE, PURPLE, BLUE]

        with self.beat("s03b01") as b:
            heading = Heading("How close it gets to the true score")
            tag = Tag("method")
            source = Source(self.paper["short"])
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=1.0)
            lanes = [lane(n, c, y) for n, c, y in zip(names, colors, FULL_YS)]
            agents = [lane_agent(y) for y in FULL_YS]
            self.play(LaggedStart(*[AnimationGroup(Create(l.line), FadeIn(l.text)) for l in lanes], lag_ratio=0.4),
                      run_time=2.5)
            self.play(LaggedStart(*[FadeIn(a, scale=0.5) for a in agents], lag_ratio=0.3), run_time=1.0)
            finish = finish_line(FULL_YS)
            score_label = T("True score", size=30, color=INK).move_to([FX, FULL_YS[-1] - 0.85, 0])
            board = scoreboard([FX, FULL_YS[0] + 0.8, 0])
            self.play(Create(finish), FadeIn(score_label), run_time=1.5)
            self.play(FadeIn(board, shift=DOWN * 0.2), run_time=1.0)
            self.wait(1.0)
            for i in [1, 0, 2]:
                self.play(Indicate(lanes[i].text, color=colors[i], scale_factor=1.12), run_time=1.2)

        with self.beat("s03b02") as b:
            tag = self.swap_tag(tag, "method")
            others = [lanes[0], lanes[2]]
            self.play(*[l.animate.set_opacity(0.3) for l in others],
                      *[a.animate.set_opacity(0.3) for a in (agents[0], agents[2])],
                      lanes[1].line.animate.set_stroke(width=8), run_time=0.8)
            who = person([-1.9, 0.65, 0])
            seconds = T("3-5 seconds", size=32, color=INK, weight=MEDIUM).move_to([-0.05, 0.65, 0])
            counter_box = RoundedRectangle(corner_radius=0.12, width=seconds.width + 0.45, height=0.62,
                                           stroke_color=PURPLE, stroke_width=2, fill_color=PANEL,
                                           fill_opacity=1).move_to(seconds)
            per = T("per comparison", size=30, color=SOFT).next_to(counter_box, RIGHT, buff=0.25)
            self.play(FadeIn(who), FadeIn(counter_box), FadeIn(seconds), FadeIn(per), run_time=1.0)
            ticks = VGroup()
            for k in range(3):
                tick = Dot([-0.4 + 0.5 * k, 0, 0], radius=0.09, color=PURPLE)
                ticks.add(tick)
                self.play(who.animate.shift(DOWN * 0.1), counter_box.animate.set_stroke(color=INK),
                          FadeIn(tick, scale=2), run_time=0.45)
                self.play(who.animate.shift(UP * 0.1), counter_box.animate.set_stroke(color=PURPLE), run_time=0.45)
            brace = Brace(Line([LANE_X0, -0.3, 0], [FX, -0.3, 0]), DOWN, color=INK, buff=0.05)
            hours = T("30 minutes to 5 hours", size=30, color=INK).next_to(brace, DOWN, buff=0.12)
            self.play(GrowFromCenter(brace), FadeIn(hours), run_time=1.2)
            self.wait(2.5)
            self.play(FadeOut(VGroup(who, counter_box, seconds, per, ticks, brace, hours)),
                      *[l.animate.set_opacity(1) for l in others],
                      *[a.animate.set_opacity(1) for a in (agents[0], agents[2])],
                      lanes[1].line.animate.set_stroke(width=4), run_time=0.8)

        with self.beat("s03b03") as b:
            tag = self.swap_tag(tag, "observed_result")
            robot = stick_robot(0.8).move_to([-6.0, 2.45, 0])
            robot_label = T("Eight robot tasks", size=30, color=INK).next_to(robot, RIGHT, buff=0.3)
            budget = T("700 comparisons per task", size=30, color=INK).move_to([1.1, 2.45, 0])
            self.play(FadeIn(robot), FadeIn(robot_label), run_time=1.0)
            self.play(FadeIn(budget), run_time=0.8)
            blue_y = FULL_YS[2]

            def wobble(mob, a):
                mob.move_to([START_X + (END_X - 0.12 - START_X) * a, blue_y + 0.16 * np.sin(a * 7 * PI), 0])

            self.play(agents[0].animate.move_to([END_X, FULL_YS[0], 0]),
                      UpdateFromAlphaFunc(agents[2], wobble), run_time=4.5, rate_func=linear)
            nearly = T("Nearly matched", size=30, color=INK, weight=MEDIUM).move_to([3.2, 0.75, 0])
            self.play(FadeIn(nearly), Indicate(agents[0], color=ORANGE), Indicate(agents[2], color=BLUE), run_time=1.2)
            self.wait(max(b.duration - 7.5 - 0.6 - 0.3, 0))
            self.play(FadeOut(nearly), run_time=0.6)

        with self.beat("s03b04") as b:
            tag = self.swap_tag(tag, "observed_result")
            bx = END_X - 0.12
            for k, gap in enumerate([1.4, 0.7, 0.15]):
                if k:
                    self.play(agents[1].animate.move_to([START_X, 0, 0]), run_time=0.3)
                self.play(agents[1].animate.move_to([bx - gap, 0, 0]), run_time=1.3, rate_func=smooth)
                if k == 0:
                    span = Line([bx - 1.4, -0.3, 0], [bx, -0.3, 0])
                    gap_brace = Brace(span, DOWN, color=SOFT, buff=0.05)
                    gap_label = T("Half to equally efficient", size=30, color=INK)
                    gap_label.next_to(gap_brace, DOWN, buff=0.1).align_to([FX - 0.25, 0, 0], RIGHT)
                    self.play(GrowFromCenter(gap_brace), FadeIn(gap_label), run_time=0.8)
            note = T("Human runs - single run each", size=28, color=SOFT).move_to([0.6, -2.85, 0])
            self.play(FadeIn(note), run_time=0.6)
            self.wait(max(b.duration - 5.9 - 0.6 - 0.3, 0))
            self.play(FadeOut(VGroup(gap_brace, gap_label, note)), run_time=0.6)

        with self.beat("s03b05") as b:
            tag = self.swap_tag(tag, "observed_result")
            self.play(FadeOut(VGroup(robot, robot_label, budget, board)), run_time=0.6)
            moves = []
            for i, y in enumerate(TOP_YS):
                moves.append(lanes[i].animate.shift(UP * (y - FULL_YS[i])))
                x = END_X if i == 0 else START_X
                moves.append(agents[i].animate.move_to([x, y, 0]))
            self.play(*moves, Transform(finish, finish_line(TOP_YS)),
                      score_label.animate.move_to([FX, TOP_YS[-1] - 0.75, 0]), run_time=1.0)
            left = Panel(3.0, 2.2).move_to([-2.7, -1.0, 0])
            right = Panel(3.0, 2.2).move_to([0.7, -1.0, 0])
            ground_l = Line([-3.9, -1.65, 0], [-1.5, -1.65, 0], color=FAINT, stroke_width=2)
            ground_r = Line([-0.5, -1.65, 0], [1.9, -1.65, 0], color=FAINT, stroke_width=2)
            up = ant(True)
            up.move_to([-2.7, -1.65 + up.height / 2, 0])
            down = ant(False)
            down.move_to([0.7, -1.65 + down.height / 2, 0])
            ant_label = T("Ant", size=36, color=INK, weight=MEDIUM).move_to([-5.5, -1.0, 0])
            self.play(FadeIn(ant_label), FadeIn(left), FadeIn(right), Create(ground_l), Create(ground_r),
                      FadeIn(up), FadeIn(down), run_time=1.0)
            upright = T("Standing upright", size=30, color=AMBER).move_to([-2.7, -2.45, 0])
            outline = left.copy().set_fill(opacity=0).set_stroke(AMBER, width=4)
            check = VMobject(color=AMBER, stroke_width=6).set_points_as_corners(
                [[-1.75, 0.0, 0], [-1.6, -0.17, 0], [-1.35, 0.13, 0]]).shift(DOWN * 0.15)
            self.play(Create(outline), FadeIn(upright), run_time=1.0)
            self.play(Create(check), run_time=0.4)
            py, by = TOP_YS[1], TOP_YS[2]
            self.play(agents[2].animate(rate_func=linear).move_to([END_X - 1.2, by, 0]),
                      agents[1].animate(rate_func=rush_into).move_to([END_X, py, 0]), run_time=3.0)
            stone = T("Useful stepping stone", size=30, color=INK, width=14).move_to([4.4, -1.0, 0])
            self.play(FadeIn(stone), Indicate(agents[1], color=PURPLE), run_time=0.8)
            self.wait(0.6)
            self.play(FadeOut(VGroup(ant_label, left, right, ground_l, ground_r, up, down, upright, outline, check,
                                     stone)), run_time=0.6)

        with self.beat("s03b06") as b:
            tag = self.swap_tag(tag, "observed_result")
            moves = []
            for i, y in enumerate(LOW_YS):
                moves.append(lanes[i].animate.shift(UP * (y - TOP_YS[i])))
                moves.append(agents[i].animate.move_to([START_X, y, 0]))
            self.play(*moves, Transform(finish, finish_line(LOW_YS)),
                      score_label.animate.move_to([FX, LOW_YS[-1] - 0.8, 0]), run_time=1.2)
            screens = VGroup(*[
                RoundedRectangle(corner_radius=0.06, width=0.85, height=0.65, stroke_color=MUTED, stroke_width=2,
                                 fill_color="#07090B", fill_opacity=1).move_to([-1.575 + 1.1 * i, 1.55, 0])
                for i in range(7)
            ])
            games = T("Seven Atari games", size=30, color=INK).move_to([-4.6, 1.55, 0])
            self.play(FadeIn(games), LaggedStart(*[FadeIn(s) for s in screens], lag_ratio=0.15), run_time=1.5)
            qbert = 4
            blue_fracs = [0.75, 0.55, 0.85, 0.45, 0.3, 0.65, 0.5]
            purple_fracs = [0.6, 0.5, 0.7, 0.35, 0.0, 0.55, 0.4]
            fills = VGroup()
            grows = []
            for i, s in enumerate(screens):
                bf = screen_fill(s, blue_fracs[i], BLUE, -1)
                fills.add(bf)
                grows.append(GrowFromEdge(bf, DOWN))
                if i != qbert:
                    pf = screen_fill(s, purple_fracs[i], PURPLE, 1)
                    fills.add(pf)
                    grows.append(GrowFromEdge(pf, DOWN))
            self.play(LaggedStart(*grows, lag_ratio=0.08), run_time=2.5)
            matched = T("Matched or beat RL on some", size=30, color=INK).move_to([1.725, 2.45, 0])
            self.play(FadeIn(matched), run_time=0.8)
            self.play(agents[0].animate.move_to([END_X, LOW_YS[0], 0]),
                      agents[2].animate.move_to([1.8, LOW_YS[2], 0]),
                      agents[1].animate.move_to([1.2, LOW_YS[1], 0]), run_time=2.5)
            per_game = T("5,500 comparisons per game", size=30, color=PURPLE).move_to([-0.2, -0.55, 0])
            self.play(FadeIn(per_game), Indicate(lanes[1].line, color=PURPLE, scale_factor=1.02), run_time=1.0)
            ring = screens[qbert].copy().set_fill(opacity=0).set_stroke(PURPLE, width=5)
            qlabel = T("Qbert", size=30, color=PURPLE).next_to(screens[qbert], DOWN, buff=0.15)
            cross = VGroup(
                Line([-0.18, -0.18, 0], [0.18, 0.18, 0], color=GRAY, stroke_width=6),
                Line([-0.18, 0.18, 0], [0.18, -0.18, 0], color=GRAY, stroke_width=6),
            ).move_to(screens[qbert].get_center() + RIGHT * 0.12)
            self.play(Create(ring), FadeIn(qlabel), screens[qbert].animate.set_stroke(opacity=0.4), run_time=0.9)
            self.play(Create(cross), run_time=0.7)
            self.wait(max(b.duration - 11.1 - 0.8 - 0.4, 0))
            self.play(FadeOut(VGroup(*lanes, *agents, finish, score_label, matched, per_game, ring, qlabel, cross)),
                      screens[qbert].animate.set_stroke(opacity=1), run_time=0.8)

        with self.beat("s03b07") as b:
            tag = self.swap_tag(tag, "hypothesis")
            bar_x0 = -2.6
            blue_bar = Rectangle(width=5.0 * 0.6, height=0.4, stroke_width=0, fill_color=BLUE, fill_opacity=0.9)
            blue_bar.move_to([bar_x0 + blue_bar.width / 2, 0.35, 0])
            purple_bar = Rectangle(width=5.0, height=0.4, stroke_width=0, fill_color=PURPLE, fill_opacity=0.9)
            purple_bar.move_to([bar_x0 + purple_bar.width / 2, -0.55, 0])
            blue_label = T("Synthetic, 40% fewer", size=30, color=BLUE)
            blue_label.move_to([-2.9 - blue_label.width / 2, 0.35, 0])
            purple_label = T("Human comparisons", size=30, color=PURPLE)
            purple_label.move_to([-2.9 - purple_label.width / 2, -0.55, 0])
            self.play(FadeIn(purple_label), GrowFromEdge(purple_bar, LEFT), run_time=1.5)
            self.play(FadeIn(blue_label), GrowFromEdge(blue_bar, LEFT), run_time=1.5)
            rx = 4.0
            dots = VGroup(Dot([rx, 0.35, 0], radius=0.13, color=BLUE), Dot([rx, -0.55, 0], radius=0.13, color=PURPLE))
            arrows = VGroup(
                Arrow(blue_bar.get_right(), [rx - 0.18, 0.35, 0], buff=0.1, color=BLUE, stroke_width=3,
                      max_tip_length_to_length_ratio=0.08),
                Arrow(purple_bar.get_right(), [rx - 0.18, -0.55, 0], buff=0.1, color=PURPLE, stroke_width=3,
                      max_tip_length_to_length_ratio=0.15),
            )
            self.play(GrowArrow(arrows[1]), GrowArrow(arrows[0]), run_time=1.2)
            self.play(FadeIn(dots, scale=0.5), run_time=0.5)
            marker = DashedLine([rx, 0.8, 0], [rx, -1.0, 0], color=INK, stroke_width=3, dash_length=0.12)
            similar = T("often similar results", size=30, color=INK).move_to([rx, -1.35, 0])
            self.play(Create(marker), FadeIn(similar), run_time=1.2)
            self.wait(4.0)
            tags = VGroup(pill("Labelling errors"), pill("Disagreement"), pill("Uneven labelling"))
            tags.arrange(RIGHT, buff=0.45).move_to([-1.0, -2.5, 0])
            fans = VGroup(*[
                Line(purple_bar.get_bottom() + RIGHT * (k - 1) * 1.2, t.get_top(), color=GRAY, stroke_width=2)
                for k, t in enumerate(tags)
            ])
            self.play(LaggedStart(*[AnimationGroup(Create(f), FadeIn(t, shift=DOWN * 0.2)) for f, t in zip(fans, tags)],
                                  lag_ratio=0.5), run_time=2.5)
