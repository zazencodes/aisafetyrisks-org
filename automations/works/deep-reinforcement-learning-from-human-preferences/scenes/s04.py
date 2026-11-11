# storyboard: 826d0629f9cc1723
from aisr_kit import *

BOARD_GREY = "#4A4F57"
UPRIGHT = [0.15, -0.2, 0.1]


def stick_robot(angles=UPRIGHT, seg=0.5, color=TEAL, width=10):
    """One-legged jointed robot: foot, three segments, joint circles. Origin at the foot."""
    pts = [ORIGIN]
    p = ORIGIN
    for a in angles:
        p = p + seg * np.array([np.sin(a), np.cos(a), 0.0])
        pts.append(p)
    foot = Line(ORIGIN, RIGHT * seg * 0.6, color=color, stroke_width=width)
    limbs = VGroup(*[Line(pts[i], pts[i + 1], color=color, stroke_width=width) for i in range(3)])
    joints = VGroup(*[
        Circle(radius=seg * 0.16, stroke_color=color, stroke_width=width * 0.4, fill_color=BG, fill_opacity=1).move_to(q)
        for q in pts
    ])
    return VGroup(foot, limbs, joints)


def person(r=0.22, color=INK):
    head = Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=1)
    shoulders = Arc(radius=2 * r, start_angle=0, angle=PI, color=color, stroke_width=9)
    shoulders.move_to(head.get_bottom() + DOWN * (0.1 + r))
    return VGroup(head, shoulders)


def film_panel(width=2.6, height=1.7):
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.2, stroke_color=SOFT, stroke_width=3,
                             fill_color=PANEL, fill_opacity=1)
    n = 6
    holes = VGroup(*[
        RoundedRectangle(width=0.16, height=0.1, corner_radius=0.03, stroke_width=0, fill_color=FAINT, fill_opacity=1)
        .move_to(frame.get_top() + DOWN * 0.16 + RIGHT * (-(width - 0.8) / 2 + (width - 0.8) * i / (n - 1)))
        for i in range(n)
    ])
    track = Line(frame.get_corner(DL) + RIGHT * 0.25 + UP * 0.18, frame.get_corner(DR) + LEFT * 0.25 + UP * 0.18,
                 color=FAINT, stroke_width=5)
    group = VGroup(frame, holes, track)
    group.frame, group.track = frame, track
    return group


def flip_updater(robot, base, path, turns=1.0):
    """Move the robot's centre along `path` while it rotates backwards (counter-clockwise)."""
    def update(mob, alpha):
        mob.become(base.copy().rotate(TAU * turns * alpha).move_to(path.point_from_proportion(alpha)))
    return UpdateFromAlphaFunc(robot, update, rate_func=smooth)


def car(color, fill=1.0):
    body = RoundedRectangle(width=0.95, height=0.46, corner_radius=0.1, stroke_width=0, fill_color=color,
                            fill_opacity=fill)
    glass = RoundedRectangle(width=0.28, height=0.32, corner_radius=0.06, stroke_width=0, fill_color=BG,
                             fill_opacity=0.6).move_to(body.get_center() + RIGHT * 0.15)
    return VGroup(body, glass)


def eye(width=0.9, height=0.42):
    outline = VMobject(stroke_color=INK, stroke_width=4)
    top = ArcBetweenPoints(LEFT * width / 2, RIGHT * width / 2, angle=-PI * 0.6)
    bottom = ArcBetweenPoints(RIGHT * width / 2, LEFT * width / 2, angle=-PI * 0.6)
    outline.set_points(np.concatenate([top.points, bottom.points]))
    outline.stretch_to_fit_height(height)
    pupil = Dot(radius=height * 0.28, color=INK)
    return VGroup(outline, pupil)


class S04(NarratedScene):
    def swap_tag(self, old, kind):
        new = Tag(kind)
        if old is not None:
            self.remove(old)
        self.add(new)
        return new

    def construct(self):
        data = self.dataset("d1")
        points = data["points"]

        with self.beat("s04b01") as b:
            heading = Heading("Tasks without a hand-written reward")
            tag = Tag("author_interpretation")
            source = Source(self.paper["short"])
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            centre = UP * 0.1
            bw, bh = 3.2, 2.0
            board = RoundedRectangle(width=bw, height=bh, corner_radius=0.1, stroke_width=0,
                                     fill_color=BOARD_GREY, fill_opacity=1).move_to(centre)
            cover = Rectangle(width=2.4, height=0.6, stroke_width=0, fill_color="#000000",
                              fill_opacity=1).move_to(centre)
            self.play(FadeIn(board), FadeIn(cover), run_time=1.0)
            self.wait(0.8)

            cell = 0.25
            cols, rows = int(round(bw / cell)), int(round(bh / cell))
            squares = VGroup()
            for r in range(rows):
                for c in range(cols):
                    pos = centre + RIGHT * (-bw / 2 + cell * (c + 0.5)) + UP * (bh / 2 - cell * (r + 0.5))
                    inside = abs(pos[0] - centre[0]) < 1.2 and abs(pos[1] - centre[1]) < 0.3
                    squares.add(Square(side_length=cell * 0.92, stroke_width=0,
                                       fill_color="#000000" if inside else BOARD_GREY, fill_opacity=1).move_to(pos))
            self.remove(board, cover)
            self.add(squares)
            rng = np.random.default_rng(4)
            order = rng.permutation(len(squares))
            falls = [squares[i].animate.shift(DOWN * rng.uniform(2.5, 4.0) + RIGHT * rng.uniform(-0.4, 0.4))
                     .rotate(rng.uniform(-1.2, 1.2)).set_opacity(0) for i in order]
            self.play(LaggedStart(*falls, lag_ratio=0.02), run_time=2.0)
            self.remove(squares)

            no_reward = T("No reward function", size=36, color=INK, weight=MEDIUM).move_to(UP * 2.15)
            self.play(FadeIn(no_reward), run_time=0.8)

            panel_a = film_panel().move_to(LEFT * 1.8 + DOWN * 0.1)
            panel_b = film_panel().move_to(RIGHT * 1.8 + DOWN * 0.1)
            robot_a = stick_robot([0.05, -0.1, 0.3], seg=0.36, width=7)
            robot_b = stick_robot([1.0, 1.6, 2.1], seg=0.36, width=7)
            robot_a.move_to(panel_a.frame.get_center() + DOWN * 0.05)
            robot_b.move_to(panel_b.frame.get_center() + DOWN * 0.05)
            label_a = T("A", size=32, color=INK, weight=SEMIBOLD).next_to(panel_a.frame, UP, buff=0.18)
            label_b = T("B", size=32, color=INK, weight=SEMIBOLD).next_to(panel_b.frame, UP, buff=0.18)
            left = VGroup(panel_a, robot_a, label_a)
            right = VGroup(panel_b, robot_b, label_b)
            viewer = person().move_to(DOWN * 2.25)
            left.shift(LEFT * 6)
            right.shift(RIGHT * 6)
            viewer.shift(DOWN * 2)
            self.add(left, right, viewer)
            self.play(left.animate.shift(RIGHT * 6), right.animate.shift(LEFT * 6), viewer.animate.shift(UP * 2),
                      run_time=1.6)
            self.wait(max(0.0, b.duration - 7.0 - 0.8))
            self.play(FadeOut(VGroup(no_reward, left, right, viewer)), run_time=0.8)

        with self.beat("s04b02") as b:
            tag = self.swap_tag(tag, "observed_result")
            ground_y = -1.7
            ground = Line(LEFT * 5.9 + UP * ground_y, RIGHT * 1.8 + UP * ground_y, color=FAINT, stroke_width=3)
            seg = 0.6
            base = stick_robot(seg=seg)
            xs = [0.7, -1.2, -3.1]
            robot = base.copy()
            robot.shift(RIGHT * xs[0] + UP * ground_y - robot.get_bottom() * UP)
            rest_offset = robot.get_center() - (RIGHT * xs[0] + UP * ground_y)
            centres = [RIGHT * x + UP * ground_y + rest_offset for x in xs]
            # a flip ends one step back, so the third landing spot is a step behind the last listed x
            centres.append(centres[-1] + (centres[1] - centres[0]))
            arcs = [ArcBetweenPoints(centres[i], centres[i + 1], angle=PI * 0.9) for i in range(3)]
            dashed = VGroup(*[DashedVMobject(a, num_dashes=16, dashed_ratio=0.5).set_stroke(MUTED, width=3)
                              for a in arcs])
            start_mark = Dot(RIGHT * xs[0] + UP * ground_y, radius=0.08, color=MUTED)
            name = T("Backflip", size=34, color=TEAL, weight=MEDIUM).move_to(LEFT * 1.6 + DOWN * 2.45)

            # Static result label, faded in as the second sentence ("It took ...") begins.
            anchor = RIGHT * 2.5 + UP * 0.9
            count_label = T(f"{points[0]['display']} comparisons", size=36, color=INK, weight=SEMIBOLD)
            count_label.move_to(anchor, aligned_edge=LEFT)
            hour = T("less than an hour", size=30, color=SOFT).move_to(anchor + DOWN * 0.7, aligned_edge=LEFT)
            result = VGroup(count_label, hour).set_opacity(0)
            second_sentence = 4.74  # beat time of "It took" in the narration word timings
            fade = 0.6
            clock = {"t": 0.0}

            def reveal(mob, dt):
                clock["t"] += dt
                mob.set_opacity(min(1.0, max(0.0, (clock["t"] - second_sentence) / fade)))

            result.add_updater(reveal)
            self.add(result)
            self.play(Create(ground), FadeIn(robot), FadeIn(start_mark), FadeIn(name), run_time=0.8)

            flip_time = 1.55
            crouch_time = 0.35
            for i in range(3):
                upright = base.copy().move_to(centres[i])
                self.play(Create(dashed[i]), robot.animate.stretch(0.78, 1, about_edge=DOWN), run_time=crouch_time)
                self.play(Transform(robot, upright), run_time=crouch_time * 0.6)
                self.play(flip_updater(robot, upright.copy().move_to(ORIGIN), arcs[i]), run_time=flip_time)
            self.wait(max(0.0, b.duration - 0.8 - 3 * (crouch_time * 1.6 + flip_time) - 0.7))
            result.clear_updaters()
            result.set_opacity(1)
            self.play(FadeOut(VGroup(ground, robot, start_mark, dashed, name, result)), run_time=0.7)

        with self.beat("s04b03") as b:
            tag = self.swap_tag(tag, "observed_result")
            # bar chart on the right half, drawn from zero, no numeric ticks
            base_y = -1.45
            axis_x = 0.55
            max_h = 3.3
            top_value = max(p["value"] for p in points)
            slots = [1.6, 3.5, 5.4]
            axis = Line([axis_x, base_y, 0], [axis_x, base_y + max_h + 0.3, 0], color=MUTED, stroke_width=2)
            baseline = Line([axis_x, base_y, 0], [6.3, base_y, 0], color=MUTED, stroke_width=2)
            axis_label = T("Comparisons", size=30, color=SOFT).move_to([axis_x, base_y + max_h + 0.7, 0],
                                                                        aligned_edge=LEFT)
            names = ["Backflip", "One-leg run", "Keep pace in Enduro"]
            bars, values, labels = VGroup(), VGroup(), VGroup()
            for p, x, nm in zip(points, slots, names):
                h = max_h * p["value"] / top_value
                bar = Rectangle(width=0.95, height=h, stroke_width=0, fill_color=TEAL, fill_opacity=0.9)
                bar.move_to([x, base_y + h / 2, 0])
                shown = ("~" + p["display"]) if p["label"] == "Keep pace in Enduro" else p["display"]
                value = T(shown, size=30, color=INK, weight=MEDIUM).next_to(bar, UP, buff=0.15)
                label = T(nm, size=30, color=INK, width=10).next_to([x, base_y, 0], DOWN, buff=0.22)
                bars.add(bar)
                values.add(value)
                labels.add(label)
            self.play(Create(axis), Create(baseline), FadeIn(axis_label), run_time=0.8)
            self.play(GrowFromEdge(bars[0], DOWN), FadeIn(labels[0]), run_time=0.9)
            self.play(FadeIn(values[0]), run_time=0.4)
            self.play(GrowFromEdge(bars[1], DOWN), FadeIn(labels[1]), run_time=1.0)
            self.play(FadeIn(values[1]), run_time=0.4)

            # Enduro: teal car level with two grey cars, background stripes behind
            road_c = LEFT * 3.5 + DOWN * 0.6
            road = Rectangle(width=5.2, height=2.2, stroke_width=0, fill_color="#20242A", fill_opacity=1).move_to(road_c)
            stripe_cols = ["#3A3F46", "#4A4F57", "#5A5F66"]
            stripes = VGroup(*[
                Rectangle(width=5.2, height=0.32, stroke_width=0, fill_color=c, fill_opacity=1)
                .move_to(road.get_top() + UP * (0.16 + 0.32 * k)) for k, c in enumerate(stripe_cols)
            ])
            lane_ys = [road_c[1] + 0.7, road_c[1] + 0.0, road_c[1] - 0.7]
            dashes = VGroup()
            for ly in (road_c[1] + 0.35, road_c[1] - 0.35):
                for k in range(6):
                    dashes.add(Line([0, ly, 0], [0.35, ly, 0], color=MUTED, stroke_width=3)
                               .move_to([road.get_left()[0] + 0.3 + 0.8 * k, ly, 0]))
            left_edge = road.get_left()[0]

            def scroll(mob, dt):
                for d in mob:
                    d.shift(LEFT * 2.4 * dt)
                    if d.get_center()[0] < left_edge + 0.2:
                        d.shift(RIGHT * 0.8 * 6)

            dashes.add_updater(scroll)
            car_x = road_c[0] + 0.4
            teal_car = car(TEAL).move_to([car_x, lane_ys[1], 0])
            grey_cars = VGroup(car(GRAY).move_to([car_x, lane_ys[0], 0]), car(GRAY).move_to([car_x, lane_ys[2], 0]))
            enduro = VGroup(stripes, road, dashes, grey_cars, teal_car)
            self.play(FadeIn(enduro), run_time=0.9)
            self.play(GrowFromEdge(bars[2], DOWN), FadeIn(labels[2]), run_time=1.1)
            self.play(FadeIn(values[2]), run_time=0.4)
            self.wait(2.0)
            night = ["#2E3A5C", "#3D3566", "#5A3F66"]
            self.play(*[s.animate.set_fill(c) for s, c in zip(stripes, night)], run_time=0.9)
            self.play(teal_car.animate.shift(LEFT * 1.1 + UP * 0.12), run_time=1.0)
            self.play(teal_car.animate.move_to([car_x, lane_ys[1], 0]), run_time=1.1)
            used = 0.8 + 0.9 + 0.4 + 1.0 + 0.4 + 0.9 + 1.1 + 0.4 + 2.0 + 0.9 + 1.0 + 1.1
            self.wait(max(0.0, b.duration - used - 0.8))
            self.play(FadeOut(enduro), run_time=0.8)
            dashes.clear_updaters()
            self.remove(enduro)

        with self.beat("s04b04") as b:
            tag = self.swap_tag(tag, "method")
            chart = VGroup(axis, baseline, axis_label, bars, values, labels)
            self.play(chart.animate.set_opacity(0.25), run_time=0.8)

            panel = film_panel(width=2.8, height=1.9).move_to(LEFT * 4.4 + DOWN * 0.1)
            mini_base = stick_robot(seg=0.26, width=6)
            mini = mini_base.copy().move_to(panel.frame.get_center() + DOWN * 0.15)
            fill = Line(panel.track.get_start(), panel.track.get_end(), color=SOFT, stroke_width=5)
            viewer = person().move_to(LEFT * 1.3 + UP * 0.1)
            feedback = T("Feedback from the authors", size=30, color=INK, width=14).next_to(viewer, DOWN, buff=0.35)
            self.play(FadeIn(panel), FadeIn(mini), FadeIn(viewer), run_time=0.8)

            start = mini.get_center()
            hop = VMobject().set_points_smoothly([start, start + UP * 0.3 + LEFT * 0.05, start + UP * 0.38,
                                                  start + UP * 0.3 + RIGHT * 0.05, start])
            self.play(flip_updater(mini, mini_base.copy().move_to(ORIGIN), hop), Create(fill), run_time=1.6)

            seer = eye().move_to(panel.frame.get_top() + UP * 0.55)
            judged = T("Judged by watching", size=30, color=INK).next_to(seer, UP, buff=0.25)
            self.play(FadeIn(seer), FadeIn(judged), run_time=0.6)
            self.play(seer.animate.stretch(0.08, 1), run_time=0.2)
            self.play(seer.animate.stretch(1 / 0.08, 1), run_time=0.2)
            self.play(FadeIn(feedback, shift=UP * 0.15), Indicate(viewer, color=INK, scale_factor=1.08), run_time=0.9)
