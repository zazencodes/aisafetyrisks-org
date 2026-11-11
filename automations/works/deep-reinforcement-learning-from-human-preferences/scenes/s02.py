# storyboard: 5f8e50415d798df3
from aisr_kit import *

GREEN_ROLE = "#7CC47F"
OFF_WHITE = INK


def robot(height=1.2, color=TEAL):
    """Teal jointed stick robot: three thick segments joined by small circles, with a foot."""
    s = height / 1.2
    p0 = np.array([0.0, 0.0, 0.0])
    p1 = np.array([0.16, 0.42, 0.0]) * s
    p2 = np.array([-0.1, 0.82, 0.0]) * s
    p3 = np.array([0.08, 1.2, 0.0]) * s
    foot = Line(p0 + LEFT * 0.26 * s, p0 + RIGHT * 0.26 * s, color=color, stroke_width=8 * s)
    segs = VGroup(*[Line(a, b, color=color, stroke_width=9 * s) for a, b in ((p0, p1), (p1, p2), (p2, p3))])
    joints = VGroup(*[Circle(radius=0.075 * s, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(p)
                      for p in (p1, p2, p3)])
    return VGroup(foot, segs, joints)


def person(scale=1.0):
    head = Circle(radius=0.2, stroke_width=0, fill_color=OFF_WHITE, fill_opacity=1)
    shoulders = Arc(radius=0.38, start_angle=0, angle=PI, color=OFF_WHITE, stroke_width=6)
    shoulders.next_to(head, DOWN, buff=0.06)
    return VGroup(head, shoulders).scale(scale)


def film_panel(letter, width=3.2, height=2.0):
    frame = RoundedRectangle(corner_radius=0.16, width=width, height=height, stroke_color=SOFT,
                             stroke_width=2.5, fill_color=PANEL, fill_opacity=1)
    left = frame.get_corner(DL) + RIGHT * 0.2 + UP * 0.18
    right = frame.get_corner(DR) + LEFT * 0.2 + UP * 0.18
    track = Line(left, right, color=FAINT, stroke_width=5)
    fill = Line(left, left + RIGHT * 0.01, color=SOFT, stroke_width=5)
    ground = Line(left + UP * 0.32, right + UP * 0.32, color=MUTED, stroke_width=2)
    label = T(letter, size=34, color=INK, weight=SEMIBOLD).next_to(frame, UP, buff=0.2)
    group = VGroup(frame, ground, track, fill)
    group.frame, group.track, group.fill, group.ground, group.label = frame, track, fill, ground, label
    return group


def check_mark(color=AMBER):
    a, b, c = np.array([-0.18, 0.0, 0]), np.array([-0.04, -0.15, 0]), np.array([0.22, 0.2, 0])
    return VGroup(Line(a, b, color=color, stroke_width=7), Line(b, c, color=color, stroke_width=7))


def predictor(width=3.7, height=2.0, radius=0.55, label=True):
    box = RoundedRectangle(corner_radius=0.16, width=width, height=height, stroke_color=GREEN_ROLE,
                           stroke_width=2.5, fill_color=GREEN_ROLE, fill_opacity=0.14)
    pivot = box.get_center() + (UP * 0.05 if label else DOWN * height * 0.25)
    gauge = Arc(radius=radius, start_angle=0, angle=PI, arc_center=pivot, color=GREEN_ROLE, stroke_width=4)
    needle = Line(pivot, pivot + UP * radius * 0.85, color=INK, stroke_width=4)
    hub = Dot(pivot, radius=0.06, color=INK)
    group = VGroup(box, gauge, needle, hub)
    group.box, group.gauge, group.needle, group.hub = box, gauge, needle, hub
    group.angle = 0.0
    if label:
        text = T("Reward predictor", size=30, color=INK, weight=MEDIUM)
        text.next_to(pivot, DOWN, buff=0.28)
        group.add(text)
        group.label = text
    return group


def turn(pred, target):
    """Rotate a predictor's needle to `target` radians (positive = left)."""
    delta = target - pred.angle
    pred.angle = target
    return Rotate(pred.needle, angle=delta, about_point=pred.gauge.get_arc_center())


def clip_pair():
    a = RoundedRectangle(corner_radius=0.06, width=0.46, height=0.34, stroke_color=SOFT, stroke_width=2,
                         fill_color=PANEL, fill_opacity=1)
    b = a.copy().next_to(a, RIGHT, buff=0.1)
    return VGroup(a, b)


class S02(NarratedScene):
    def construct(self):
        # ---------------- Beat 1: tests, hidden score ----------------
        with self.beat("s02b01") as b:
            heading = Heading("How comparisons become a reward")
            tag = Tag("method")
            source = Source(self.paper["short"])
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            floor = Line(LEFT * 5.2 + DOWN * 1.6, LEFT * 1.6 + DOWN * 1.6, color=MUTED, stroke_width=3)
            bot = robot(1.5).move_to(LEFT * 3.4 + DOWN * 0.85)
            bot.shift(UP * (floor.get_y() - bot[0].get_y()))
            robot_label = T("Simulated robots", size=30, color=INK).move_to(LEFT * 3.4 + DOWN * 2.2)
            self.play(Create(floor), FadeIn(bot, shift=UP * 0.2), FadeIn(robot_label), run_time=1.6)

            screen = Rectangle(width=3.2, height=2.2, stroke_color=MUTED, stroke_width=2.5,
                               fill_color="#05070A", fill_opacity=1).move_to(RIGHT * 3.4 + DOWN * 0.5)
            paddle = Rectangle(width=0.8, height=0.14, stroke_width=0, fill_color=TEAL, fill_opacity=1)
            paddle.move_to(screen.get_bottom() + UP * 0.25 + LEFT * 0.6)
            ball = Dot(screen.get_center() + UP * 0.3 + RIGHT * 0.4, radius=0.07, color=SOFT)
            atari_label = T("Atari games", size=30, color=INK).move_to(RIGHT * 3.4 + DOWN * 2.2)
            self.play(FadeIn(screen), FadeIn(paddle), FadeIn(ball), FadeIn(atari_label), run_time=1.4)
            self.play(paddle.animate.shift(RIGHT * 1.0), ball.animate.shift(DOWN * 0.9 + RIGHT * 0.2),
                      bot.animate.shift(RIGHT * 0.5), run_time=1.6)

            def scoreboard(center):
                board = RoundedRectangle(corner_radius=0.06, width=1.8, height=0.55, stroke_width=0,
                                         fill_color=GRAY, fill_opacity=0.85).move_to(center)
                ticks = VGroup(*[Rectangle(width=0.26, height=0.3, stroke_width=0, fill_color=PANEL,
                                           fill_opacity=0.9) for _ in range(4)]).arrange(RIGHT, buff=0.12)
                ticks.move_to(board)
                cover = Rectangle(width=1.86, height=0.61, stroke_color=FAINT, stroke_width=1.5,
                                  fill_color="#000000", fill_opacity=1)
                cover.stretch_to_fit_width(0.02).align_to(board, LEFT).set_y(board.get_y())
                return VGroup(board, ticks), cover

            atari_board, atari_cover = scoreboard(RIGHT * 3.4 + UP * 1.2)
            robot_board, robot_cover = scoreboard(LEFT * 3.4 + UP * 1.2)
            self.play(FadeIn(atari_board), FadeIn(robot_board), run_time=0.8)
            self.add(atari_cover, robot_cover)
            self.play(atari_cover.animate.stretch_to_fit_width(1.86).align_to(atari_board, LEFT), run_time=1.0)
            self.play(robot_cover.animate.stretch_to_fit_width(1.86).align_to(robot_board, LEFT), run_time=1.0)
            hidden = T("True score hidden", size=30, color=SOFT).move_to(UP * 2.05)
            self.play(FadeIn(hidden), run_time=0.6)
            self.wait(1.4)
            judge = person(1.0).move_to(DOWN * 0.4)
            self.play(FadeOut(atari_board), FadeOut(atari_cover), FadeOut(robot_board), FadeOut(robot_cover),
                      FadeOut(hidden), FadeIn(judge), run_time=1.2)
            self.wait(1.2)
            self.play(FadeOut(floor), FadeOut(bot), FadeOut(robot_label), FadeOut(screen), FadeOut(paddle),
                      FadeOut(ball), FadeOut(atari_label), run_time=0.9)

        # ---------------- Beat 2: a person compares two clips ----------------
        with self.beat("s02b02") as b:
            pa = film_panel("A").move_to(LEFT * 1.9 + UP * 0.6)
            pb = film_panel("B").move_to(RIGHT * 2.3 + UP * 0.6)
            pa.label.next_to(pa.frame, UP, buff=0.2)
            pb.label.next_to(pb.frame, UP, buff=0.2)
            ra = robot(1.0).move_to(pa.frame.get_center() + LEFT * 0.8)
            ra.shift(UP * (pa.ground.get_y() - ra[0].get_y()))
            rb = robot(1.0).move_to(pb.frame.get_center())
            rb.shift(UP * (pb.ground.get_y() - rb[0].get_y()))
            self.play(judge.animate.move_to(LEFT * 5.4 + UP * 0.4), FadeIn(pa), FadeIn(pb), FadeIn(pa.label),
                      FadeIn(pb.label), FadeIn(ra), FadeIn(rb), run_time=1.3)
            self.play(pa.fill.animate.put_start_and_end_on(pa.track.get_start(), pa.track.get_end()),
                      pb.fill.animate.put_start_and_end_on(pb.track.get_start(), pb.track.get_end()),
                      ra.animate.shift(RIGHT * 1.5),
                      Rotate(rb, angle=-PI * 0.45, about_point=rb[0].get_right()),
                      run_time=3.0)
            seconds = T("1 to 2 seconds", size=30, color=SOFT).move_to(UP * 0.6).set_x(0.2)
            seconds.next_to(VGroup(pa.frame, pb.frame), DOWN, buff=0.3)
            self.play(FadeIn(seconds), run_time=0.7)

            def button(text):
                label = T(text, size=30, color=INK)
                box = RoundedRectangle(corner_radius=0.14, width=2.5, height=0.66, stroke_color=MUTED,
                                       stroke_width=2, fill_color=PANEL, fill_opacity=1)
                label.move_to(box)
                g = VGroup(box, label)
                g.box = box
                return g

            buttons = VGroup(button("Prefer A"), button("Equal"), button("Can't tell")).arrange(RIGHT, buff=0.35)
            buttons.move_to(RIGHT * 0.2 + DOWN * 2.1)
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in buttons], lag_ratio=0.35), run_time=1.4)
            tick = check_mark().move_to(pa.frame.get_corner(UR) + LEFT * 0.35 + DOWN * 0.32)
            self.play(pa.frame.animate.set_stroke(AMBER, width=5), FadeIn(tick, scale=0.6),
                      buttons[0].box.animate.set_stroke(AMBER, width=3).set_fill(AMBER, opacity=0.25),
                      run_time=1.2)
            self.wait(4.4)
            self.play(FadeOut(buttons), FadeOut(seconds), FadeOut(tick),
                      pa.frame.animate.set_stroke(SOFT, width=2.5), run_time=0.8)

        # ---------------- Beat 3: agent learns from predicted reward ----------------
        with self.beat("s02b03") as b:
            comp = VGroup(pa, pb, ra, rb)
            self.play(FadeOut(pa.label), FadeOut(pb.label), run_time=0.4)
            self.play(comp.animate.scale(0.453).move_to(LEFT * 3.5 + DOWN * 1.4),
                      judge.animate.scale(0.8).move_to(LEFT * 5.95 + DOWN * 1.4), run_time=1.3)
            la = T("A", size=30, color=INK, weight=SEMIBOLD).next_to(pa.frame, DOWN, buff=0.18)
            lb = T("B", size=30, color=INK, weight=SEMIBOLD).next_to(pb.frame, DOWN, buff=0.18)
            self.play(FadeIn(la), FadeIn(lb), run_time=0.4)

            agent = Node("Agent", color=TEAL, width=2.4, height=1.0, size=30).move_to(UP * 1.7)
            trial = T("Trial and error", size=30, color=TEAL).move_to(LEFT * 3.6 + UP * 1.7)
            self.play(FadeIn(agent), FadeIn(trial), run_time=1.0)
            pred = predictor().move_to(RIGHT * 3.9 + DOWN * 1.5)
            self.play(FadeIn(pred), run_time=1.0)
            reward_arrow = CurvedArrow(pred.get_top() + UP * 0.1, agent.get_right() + RIGHT * 0.12,
                                       angle=PI / 3, color=GREEN_ROLE, stroke_width=4, tip_length=0.22)
            reward_label = T("predicted reward", size=30, color=GREEN_ROLE).move_to(RIGHT * 4.45 + UP * 1.2)
            self.play(Create(reward_arrow), FadeIn(reward_label), run_time=1.2)
            drift = [0.35, -0.25, 0.5]
            for target in drift:
                dot = Dot(reward_arrow.get_start(), radius=0.1, color=GREEN_ROLE)
                self.add(dot)
                self.play(MoveAlongPath(dot, reward_arrow), turn(pred, target), run_time=1.1)
                self.remove(dot)
                self.play(agent.box.animate.set_fill(TEAL, opacity=0.55), run_time=0.3)
                self.play(agent.box.animate.set_fill(TEAL, opacity=0.14), run_time=0.4)

        # ---------------- Beat 4: reward gap -> choice probability; loop closes ----------------
        with self.beat("s02b04") as b:
            self.play(FadeOut(trial), turn(pred, 0.0), run_time=0.5)
            gap = ValueTracker(0.3)
            base_y = pa.frame.get_top()[1] + 0.12
            b_height = 0.6
            bar_w = 0.5

            def bar_a():
                h = b_height + gap.get_value()
                return Rectangle(width=bar_w, height=h, stroke_width=0, fill_color=GREEN_ROLE,
                                 fill_opacity=0.85).move_to([pa.frame.get_x(), base_y + h / 2, 0])

            bar_b = Rectangle(width=bar_w, height=b_height, stroke_width=0, fill_color=GREEN_ROLE,
                              fill_opacity=0.85).move_to([pb.frame.get_x(), base_y + b_height / 2, 0])
            bx = pb.frame.get_x() + 0.5

            def bracket():
                top = base_y + b_height + gap.get_value()
                low = base_y + b_height
                guide = DashedLine([pa.frame.get_x() + bar_w / 2, top, 0], [bx, top, 0], color=MUTED,
                                   stroke_width=2, dash_length=0.08)
                vert = Line([bx, low, 0], [bx, top, 0], color=AMBER, stroke_width=4)
                caps = VGroup(Line([bx - 0.1, low, 0], [bx + 0.1, low, 0], color=AMBER, stroke_width=4),
                              Line([bx - 0.1, top, 0], [bx + 0.1, top, 0], color=AMBER, stroke_width=4))
                return VGroup(guide, vert, caps)

            grow_a = bar_a()
            self.play(GrowFromEdge(grow_a, DOWN), GrowFromEdge(bar_b, DOWN), run_time=1.0)
            live_a = always_redraw(bar_a)
            self.remove(grow_a)
            self.add(live_a)
            br = always_redraw(bracket)
            gap_label = T("Gap in predicted reward", size=30, color=AMBER).move_to(LEFT * 3.85 + UP * 1.75)
            self.play(FadeIn(br), FadeIn(gap_label), run_time=0.8)

            track_w = 3.0
            track_left = np.array([-0.5, -0.1, 0])
            track = RoundedRectangle(corner_radius=0.12, width=track_w, height=0.32, stroke_color=MUTED,
                                     stroke_width=2, fill_color=PANEL, fill_opacity=1)
            track.move_to(track_left + RIGHT * track_w / 2)

            def prob_fill():
                p = 1 / (1 + np.exp(-2.4 * gap.get_value()))
                return Rectangle(width=track_w * p, height=0.24, stroke_width=0, fill_color=AMBER,
                                 fill_opacity=0.9).move_to(track_left + RIGHT * (track_w * p / 2 + 0.0))

            fill = always_redraw(prob_fill)
            chance = T("Chance of choosing A", size=30, color=INK).next_to(track, UP, buff=0.22)
            self.play(FadeIn(track), FadeIn(fill), FadeIn(chance), run_time=0.8)
            self.play(gap.animate.set_value(1.3), run_time=1.5)
            self.play(gap.animate.set_value(0.45), run_time=1.3)
            self.play(FadeOut(live_a), FadeOut(bar_b), FadeOut(br), FadeOut(gap_label), FadeOut(track),
                      FadeOut(fill), FadeOut(chance), run_time=0.5)

            clips_arrow = CurvedArrow(agent.get_left() + LEFT * 0.12, pa.frame.get_top() + RIGHT * 0.9 + UP * 0.12,
                                      angle=PI / 3, color=TEAL, stroke_width=4, tip_length=0.22)
            clips_label = T("clips", size=30, color=TEAL).move_to(LEFT * 3.25 + UP * 1.05)
            choices_arrow = Arrow(pb.frame.get_right() + RIGHT * 0.12, [pred.get_left()[0] - 0.12, pb.frame.get_y(), 0],
                                  buff=0, color=AMBER, stroke_width=4, tip_length=0.22,
                                  max_tip_length_to_length_ratio=0.2)
            choices_label = T("choices", size=30, color=AMBER).next_to(choices_arrow, DOWN, buff=0.18)
            self.play(Create(clips_arrow), FadeIn(clips_label), GrowArrow(choices_arrow), FadeIn(choices_label),
                      run_time=1.0)
            loop = [(clips_arrow, TEAL), (choices_arrow, AMBER), (reward_arrow, GREEN_ROLE)]
            for _ in range(2):
                for path, color in loop:
                    dot = Dot(path.get_start(), radius=0.1, color=color)
                    self.add(dot)
                    self.play(MoveAlongPath(dot, path), run_time=0.7)
                    self.remove(dot)

        # ---------------- Beat 5: ensemble picks the most disputed pair ----------------
        with self.beat("s02b05") as b:
            smalls = VGroup(*[predictor(width=2.0, height=0.92, radius=0.3, label=False) for _ in range(3)])
            smalls.arrange(DOWN, buff=0.18).move_to(RIGHT * 3.9 + DOWN * 0.1)
            faint_shapes = VGroup(agent.box, pa, pb, ra, rb)
            faint_arrows = VGroup(clips_arrow, choices_arrow, reward_arrow)
            self.play(faint_shapes.animate.set_opacity(0.15), agent.label.animate.set_opacity(0.25),
                      faint_arrows.animate.set_stroke(opacity=0.15).set_fill(opacity=0),
                      FadeOut(clips_label), FadeOut(choices_label), FadeOut(reward_label), FadeOut(la), FadeOut(lb),
                      FadeOut(pred), *[ReplacementTransform(pred.box.copy(), s) for s in smalls], run_time=1.0)
            several = T("Several predictors", size=30, color=GREEN_ROLE).next_to(smalls, UP, buff=0.25)
            pairs = VGroup(*[clip_pair() for _ in range(5)]).arrange(RIGHT, buff=0.32)
            pairs.move_to(RIGHT * 2.9 + DOWN * 2.55)
            pairs_target = pairs.get_center()
            pairs.shift(RIGHT * 5)
            self.add(pairs)
            self.play(FadeIn(several), pairs.animate.move_to(pairs_target), run_time=1.2)
            scanner = SurroundingRectangle(pairs[0], buff=0.1, color=SOFT, stroke_width=2, corner_radius=0.08)
            readings = [(0.3, 0.38, 0.22), (-0.4, -0.3, -0.48), (0.12, -0.08, 0.04), (1.0, -0.95, 0.15),
                        (0.55, 0.62, 0.45)]
            self.play(Create(scanner), *[turn(s, a) for s, a in zip(smalls, readings[0])], run_time=0.5)
            for i in range(1, 5):
                self.play(scanner.animate.move_to(pairs[i]), *[turn(s, a) for s, a in zip(smalls, readings[i])],
                          run_time=0.45)
            pick = 3
            self.play(scanner.animate.move_to(pairs[pick]).set_stroke(AMBER, width=4),
                      *[turn(s, a) for s, a in zip(smalls, readings[pick])], run_time=0.5)
            chosen = VGroup(pairs[pick], scanner)
            most = T("Most disagreement", size=30, color=AMBER).next_to(chosen, DOWN, buff=0.15)
            self.play(chosen.animate.shift(UP * 0.2), FadeIn(most), run_time=0.5)
            dest = judge.get_center() + RIGHT * 1.35 + DOWN * 0.95
            travel = ArcBetweenPoints(chosen.get_center(), dest, angle=PI / 5)
            ask = T("Ask the person", size=30, color=INK).move_to(LEFT * 5.1 + DOWN * 3.05)
            self.play(MoveAlongPath(chosen, travel), FadeOut(most), run_time=1.2)
            self.play(FadeIn(ask), Indicate(judge, color=AMBER, scale_factor=1.1), run_time=0.6)

        # ---------------- Beat 6: limitation ----------------
        with self.beat("s02b06") as b:
            new_tag = Tag("limitation")
            self.play(FadeOut(tag), scanner.animate.set_stroke(GRAY, width=3), run_time=0.4)
            self.play(FadeIn(new_tag), run_time=0.4)
            crude_text = T("Crude approximation", size=30, color=GRAY)
            crude_pill = RoundedRectangle(corner_radius=0.22, width=crude_text.width + 0.5, height=0.62,
                                          stroke_color=GRAY, stroke_width=2, fill_color=PANEL, fill_opacity=1)
            crude = VGroup(crude_pill, crude_text.move_to(crude_pill))
            crude.next_to(smalls, LEFT, buff=0.35)
            self.play(FadeIn(crude, shift=RIGHT * 0.15), run_time=0.8)
            for path, color in [(clips_arrow, TEAL), (choices_arrow, AMBER), (reward_arrow, GREEN_ROLE)]:
                dot = Dot(path.get_start(), radius=0.09, color=color).set_opacity(0.35)
                self.add(dot)
                self.play(MoveAlongPath(dot, path), run_time=1.6, rate_func=linear)
                self.remove(dot)
