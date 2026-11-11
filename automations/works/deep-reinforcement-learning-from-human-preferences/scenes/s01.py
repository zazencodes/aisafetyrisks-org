# storyboard: 07a2462fcaf32f05
from aisr_kit import *

BROWN = "#8A6A4F"


def table_motif():
    top = Rectangle(width=5.6, height=0.22, stroke_width=0, fill_color=BROWN, fill_opacity=1).move_to(LEFT * 1.0 + DOWN * 1.0)
    legs = VGroup(*[
        Rectangle(width=0.2, height=1.7, stroke_width=0, fill_color=BROWN, fill_opacity=1).move_to(RIGHT * x + DOWN * 1.96)
        for x in (-3.4, 1.4)
    ])
    xs = [-3.35, -2.95, -2.6, -2.15, -1.8, -1.35, -0.95, -0.55, -0.1, 0.3, 0.75, 1.15]
    lift = [0.0, 0.05, 0.02, 0.07, 0.0, 0.04, 0.08, 0.01, 0.05, 0.0, 0.06, 0.03]
    crumbs = VGroup(*[
        Dot(point=RIGHT * x + UP * (-0.82 + d), radius=0.065, color=SAND) for x, d in zip(xs, lift)
    ])
    return top, legs, crumbs


def robot_arm():
    shoulder = RIGHT * 3.6 + UP * 2.25
    elbow = RIGHT * 2.2 + UP * 1.0
    hand = RIGHT * 0.4 + UP * 0.15
    mount = Rectangle(width=0.8, height=0.2, stroke_width=0, fill_color=GRAY, fill_opacity=1).move_to(shoulder + UP * 0.1)
    upper = Line(shoulder, elbow, color=TEAL, stroke_width=11)
    lower = Line(elbow, hand, color=TEAL, stroke_width=11)
    fingers = VGroup(
        Line(hand, hand + LEFT * 0.18 + DOWN * 0.28, color=TEAL, stroke_width=7),
        Line(hand, hand + RIGHT * 0.18 + DOWN * 0.28, color=TEAL, stroke_width=7),
    )
    joints = VGroup(*[Dot(point=p, radius=0.11, color=INK) for p in (shoulder, elbow, hand)])
    arm = VGroup(mount, upper, lower, fingers, joints)
    arm.mount = mount
    return arm


def stick_robot(angles, seg=0.5, color=TEAL):
    base = ORIGIN
    pts = [base]
    p = base
    for a in angles:
        p = p + seg * np.array([np.sin(a), np.cos(a), 0.0])
        pts.append(p)
    foot = Line(base, base + RIGHT * seg * 0.6, color=color, stroke_width=10)
    limbs = VGroup(*[Line(pts[i], pts[i + 1], color=color, stroke_width=10) for i in range(3)])
    joints = VGroup(*[
        Circle(radius=seg * 0.16, stroke_color=color, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(q)
        for q in pts
    ])
    return VGroup(foot, limbs, joints)


def person(color=INK, r=0.22):
    head = Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=1)
    shoulders = Arc(radius=2 * r, start_angle=0, angle=PI, color=color, stroke_width=9)
    shoulders.move_to(head.get_bottom() + DOWN * (0.1 + r))
    return VGroup(head, shoulders)


def film_panel(letter, robot):
    frame = RoundedRectangle(width=3.0, height=2.1, corner_radius=0.2, stroke_color=SOFT, stroke_width=3,
                             fill_color=PANEL, fill_opacity=1)
    holes = VGroup(*[
        RoundedRectangle(width=0.18, height=0.12, corner_radius=0.03, stroke_width=0, fill_color=FAINT, fill_opacity=1)
        .move_to(frame.get_top() + DOWN * 0.18 + RIGHT * x)
        for x in (-1.0, -0.6, -0.2, 0.2, 0.6, 1.0)
    ])
    track = Line(frame.get_corner(DL) + RIGHT * 0.25 + UP * 0.2, frame.get_corner(DR) + LEFT * 0.25 + UP * 0.2,
                 color=FAINT, stroke_width=5)
    fill = Line(track.get_start(), track.get_end(), color=SOFT, stroke_width=5)
    robot.move_to(frame.get_center() + DOWN * 0.05)
    label = T(letter, size=36, color=INK, weight=SEMIBOLD).next_to(frame, UP, buff=0.2)
    group = VGroup(frame, holes, track, robot, label)
    group.frame, group.track, group.fill, group.robot, group.label = frame, track, fill, robot, label
    return group


def hourglass(color=INK):
    w, h = 0.45, 0.6
    glass = VGroup(
        Polygon(LEFT * w + UP * h, RIGHT * w + UP * h, ORIGIN, color=color, stroke_width=5),
        Polygon(ORIGIN, LEFT * w + DOWN * h, RIGHT * w + DOWN * h, color=color, stroke_width=5),
    )
    sand = Polygon(LEFT * w * 0.6 + DOWN * h, RIGHT * w * 0.6 + DOWN * h, DOWN * h * 0.45,
                   stroke_width=0, fill_color=SAND, fill_opacity=0.8)
    caps = VGroup(
        Line(LEFT * (w + 0.12) + UP * h, RIGHT * (w + 0.12) + UP * h, color=color, stroke_width=8),
        Line(LEFT * (w + 0.12) + DOWN * h, RIGHT * (w + 0.12) + DOWN * h, color=color, stroke_width=8),
    )
    return VGroup(sand, glass, caps)


def check_mark(point):
    tick = VMobject(color=AMBER, stroke_width=8)
    tick.set_points_as_corners([point + LEFT * 0.2, point + LEFT * 0.05 + DOWN * 0.16, point + RIGHT * 0.24 + UP * 0.22])
    return tick


class S01(NarratedScene):
    def construct(self):
        with self.beat("s01b01") as b:
            heading = Heading("A goal that is hard to write down")
            tag = Tag("background")
            top, legs, crumbs = table_motif()
            arm = robot_arm()
            goal = T("Clean the table", size=34, color=INK, weight=MEDIUM).move_to(LEFT * 3.6 + UP * 1.3)
            question = T("?", size=64, color=AMBER, weight=SEMIBOLD).move_to(RIGHT * 3.1 + UP * 0.35)
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.8)
            self.play(GrowFromEdge(top, LEFT), run_time=1.2)
            self.play(LaggedStart(*[GrowFromEdge(leg, UP) for leg in legs], lag_ratio=0.4), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 1.2) for c in crumbs], lag_ratio=0.15), run_time=1.5)
            arm.shift(RIGHT * 3.5 + UP * 2.5)
            self.add(arm)
            self.play(arm.animate.shift(LEFT * 3.5 + DOWN * 2.5), run_time=1.5)
            self.play(FadeIn(goal), run_time=0.8)
            self.play(FadeIn(question, scale=0.5), run_time=0.6)
            self.wait(0.8)
            self.play(FadeOut(question, scale=0.2), run_time=0.7)

        with self.beat("s01b02") as b:
            self.play(FadeOut(tag), run_time=0.3)
            tag = Tag("threat_model")
            self.play(FadeIn(tag), run_time=0.3)
            board = RoundedRectangle(width=2.1, height=1.6, corner_radius=0.12, stroke_color=GRAY, stroke_width=3,
                                     fill_color="#2A2E34", fill_opacity=1).move_to(RIGHT * 5.3 + UP * 0.9)
            score_label = T("Score", size=30, color=SOFT).move_to(board.get_top() + DOWN * 0.35)
            tracker = ValueTracker(0)
            number = always_redraw(lambda: T(str(int(tracker.get_value())), size=max(20, 48 * board.width / 2.1),
                                             color=INK, weight=SEMIBOLD)
                                   .move_to(board.get_center() + DOWN * 0.25 * board.width / 2.1))
            link = always_redraw(lambda: Line(arm.mount.get_right(), board.get_top(), color=GRAY, stroke_width=2))
            hypo_text = T("Hypothetical", size=24, color=GRAY)
            hypo_pill = RoundedRectangle(width=hypo_text.width + 0.4, height=0.48, corner_radius=0.2,
                                         stroke_color=GRAY, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
            hypo = VGroup(hypo_pill, hypo_text).move_to(RIGHT * 5.5 + DOWN * 3.3)
            self.play(FadeIn(board), FadeIn(score_label), FadeIn(number), Create(link), FadeIn(hypo), run_time=1.2)
            slid = [crumbs[2], crumbs[3], crumbs[5]]
            slide_to = [RIGHT * 0.95 + UP * -0.79, RIGHT * 1.3 + UP * -0.82, RIGHT * 1.55 + UP * -0.78]
            self.play(arm.animate.shift(LEFT * 2.4), tracker.animate.set_value(260), run_time=0.7)
            self.play(arm.animate.shift(RIGHT * 2.4), tracker.animate.set_value(510),
                      *[c.animate.move_to(p) for c, p in zip(slid, slide_to)], run_time=0.7)
            self.play(arm.animate.shift(LEFT * 2.4), tracker.animate.set_value(760), run_time=0.7)
            self.play(arm.animate.shift(RIGHT * 2.4), tracker.animate.set_value(980), run_time=0.7)
            up_label = T("Score goes up", size=30, color=INK).next_to(board, DOWN, buff=0.35)
            self.play(FadeIn(up_label), Indicate(board, color=GRAY, scale_factor=1.05), run_time=0.8)
            self.play(crumbs.animate.set_color(ROSE), run_time=0.8)
            self.play(LaggedStart(*[Indicate(c, color=ROSE, scale_factor=1.8) for c in crumbs], lag_ratio=0.05), run_time=1.0)
            dirty = T("Table still dirty", size=30, color=ROSE).move_to(LEFT * 1.0 + DOWN * 3.2)
            self.play(FadeIn(dirty), run_time=0.8)
            number.clear_updaters()
            link.clear_updaters()

        with self.beat("s01b03") as b:
            self.play(FadeOut(up_label), FadeOut(dirty), FadeOut(goal), run_time=0.8)
            world = VGroup(top, legs, crumbs, arm, board, score_label, number, link)
            self.play(world.animate.scale(0.85, about_point=ORIGIN).shift(UP * 0.45), run_time=1.5)
            want = T("What we want", size=32, color=INK).move_to(LEFT * 1.6 + DOWN * 2.5)
            optimizes = T("What it optimizes", size=32, color=GRAY).move_to(RIGHT * 4.4 + DOWN * 2.5)
            self.play(LaggedStart(FadeIn(want, shift=UP * 0.2), FadeIn(optimizes, shift=UP * 0.2), lag_ratio=0.5), run_time=1.5)
            left_end = want.get_right() + RIGHT * 0.25
            right_end = optimizes.get_left() + LEFT * 0.25
            mid = (left_end + right_end) / 2
            left_half = DashedLine(mid, left_end, color=INK, stroke_width=3, dash_length=0.12)
            right_half = DashedLine(mid, right_end, color=INK, stroke_width=3, dash_length=0.12)
            self.play(Create(left_half), Create(right_half), run_time=1.0)
            self.wait(1.5)
            vertex = mid + DOWN * 0.4
            left_arrow = Arrow(vertex, left_end + UP * 0.2, buff=0, color=INK, stroke_width=4)
            right_arrow = Arrow(vertex, right_end + UP * 0.2, buff=0, color=GRAY, stroke_width=4)
            self.play(ReplacementTransform(left_half, left_arrow), ReplacementTransform(right_half, right_arrow), run_time=1.5)
            misalign = T("Misalignment", size=32, color=ROSE, weight=MEDIUM).next_to(vertex, DOWN, buff=0.2)
            self.play(FadeIn(misalign), run_time=1.0)
            self.wait(max(0.0, b.duration - 8.8 - 1.0))
            self.play(FadeOut(VGroup(want, optimizes, left_arrow, right_arrow, misalign, board, score_label, number, link, hypo)),
                      crumbs.animate.set_color(SAND), run_time=1.0)

        with self.beat("s01b04") as b:
            self.play(FadeOut(tag), run_time=0.3)
            tag = Tag("background")
            self.play(FadeIn(tag), run_time=0.3)
            scene_motif = VGroup(top, legs, crumbs, arm)
            self.play(scene_motif.animate.scale(0.55).move_to(LEFT * 4.7 + UP * 1.0).set_opacity(0.35), run_time=1.5)
            demo = T("Hard to demonstrate", size=30, color=INK).move_to(LEFT * 4.6 + DOWN * 0.6)
            self.play(FadeIn(demo), run_time=1.0)
            self.wait(1.4)
            centre = LEFT * 1.6 + DOWN * 1.2
            dial = Circle(radius=0.55, stroke_color=INK, stroke_width=4).move_to(centre)
            crown = Rectangle(width=0.2, height=0.16, stroke_width=0, fill_color=INK, fill_opacity=1).next_to(dial, UP, buff=0.03)
            hand = Line(centre, centre + UP * 0.42, color=AMBER, stroke_width=5)
            watch = VGroup(dial, crown, hand)
            self.play(FadeIn(watch), run_time=1.0)
            ticks = VGroup(*[
                Line(UP * 0.2, DOWN * 0.2, color=GRAY, stroke_width=3).move_to(RIGHT * (-0.7 + 0.16 * i) + DOWN * 1.2)
                for i in range(44)
            ])
            tapped = VGroup(*[ticks[i].copy().set_color(INK).set_stroke(width=5) for i in range(4)])
            human = person(INK).move_to(LEFT * 0.7 + DOWN * 2.3)
            hours = T("Hundreds of hours of experience", size=30, color=INK).move_to(RIGHT * 2.8 + DOWN * 0.3)
            self.add(human)
            self.play(
                LaggedStart(*[FadeIn(t) for t in ticks], lag_ratio=0.08),
                Rotate(hand, angle=-TAU * 3, about_point=centre, rate_func=linear),
                human.animate(rate_func=linear).shift(RIGHT * 0.48),
                LaggedStart(*[FadeIn(t) for t in tapped], lag_ratio=1.0),
                FadeIn(hours),
                run_time=5.0,
            )
            self.play(human.animate.set_color(GRAY), run_time=1.2)
            self.wait(max(0.0, b.duration - 11.7 - 0.8))
            self.play(FadeOut(VGroup(scene_motif, demo, watch, ticks, tapped, human, hours, tag)), run_time=0.8)

        with self.beat("s01b05") as b:
            tag = Tag("method")
            source = Source(self.paper["short"])
            self.play(FadeIn(tag), FadeIn(source), run_time=0.8)
            panel_a = film_panel("A", stick_robot([0.15, -0.2, 0.1])).move_to(LEFT * 1.9 + UP * 0.75)
            panel_b = film_panel("B", stick_robot([0.7, 1.3, 1.8])).move_to(RIGHT * 1.9 + UP * 0.75)
            for p in (panel_a, panel_b):
                p.fill.move_to(p.track)
            panels = VGroup(panel_a, panel_b)
            panels.shift(DOWN * 5)
            self.add(panels)
            self.play(panels.animate.shift(UP * 5), run_time=1.5)
            for p in (panel_a, panel_b):
                p.fill.move_to(p.track)
            viewer = person(INK).move_to(DOWN * 1.9)
            self.play(FadeIn(viewer, shift=UP * 0.3), run_time=1.0)
            pose_a = stick_robot([0.05, -0.1, 0.3]).move_to(panel_a.robot)
            pose_b = stick_robot([1.0, 1.6, 2.1]).move_to(panel_b.robot)
            self.play(Create(panel_a.fill), Create(panel_b.fill),
                      Transform(panel_a.robot, pose_a), Transform(panel_b.robot, pose_b),
                      rate_func=linear, run_time=3.0)
            self.wait(0.8)
            outline = panel_a.frame.copy().set_fill(opacity=0).set_stroke(AMBER, width=7)
            tick = check_mark(panel_a.frame.get_corner(UR) + LEFT * 0.4 + DOWN * 0.55)
            self.play(Create(outline), Create(tick), Indicate(viewer, color=INK, scale_factor=1.08), run_time=1.2)

        with self.beat("s01b06") as b:
            chosen = VGroup(panel_a, panel_b, panel_a.fill, panel_b.fill, outline, tick)
            self.play(FadeOut(tag), FadeOut(viewer),
                      chosen.animate.scale(0.55).move_to(UP * 1.95), run_time=1.5)
            glass = hourglass().move_to(LEFT * 2.8 + DOWN * 0.9)
            time_label = T("Little human time?", size=32, color=INK).move_to(LEFT * 2.8 + DOWN * 2.4)
            big = stick_robot([0.2, -0.25, 0.15], seg=0.75)
            big.move_to(RIGHT * 2.8).align_to(DOWN * 1.85, DOWN)
            task_label = T("Complex tasks?", size=32, color=TEAL).move_to(RIGHT * 2.8 + DOWN * 2.4)
            self.play(FadeIn(glass), FadeIn(time_label), run_time=1.0)
            self.play(FadeIn(big), FadeIn(task_label), run_time=1.0)
            mark = T("?", size=72, color=AMBER, weight=SEMIBOLD).move_to(DOWN * 1.6).set_opacity(0)
            self.play(mark.animate.move_to(DOWN * 0.6).set_opacity(1), run_time=1.2)
