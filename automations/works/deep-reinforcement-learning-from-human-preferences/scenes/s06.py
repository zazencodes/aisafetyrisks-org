# storyboard: 1fa8c747e0d49d02
from aisr_kit import *

BROWN = "#8A6A4F"
GREEN_ROLE = "#7CC47F"


def table_motif(scale=1.0, crumb_xs=(), crumb_r=0.065, sw=9, dashed=False):
    """Table with crumbs and a two-segment robot arm above it, centred on the table."""
    k = 1.0 / scale
    shoulder = np.array([2.0, 2.55, 0])
    elbow = np.array([1.3, 1.45, 0])
    hand = np.array([0.2, 0.85, 0])
    if dashed:
        line_color = GRAY
        top = DashedVMobject(Rectangle(width=5.0, height=0.22, stroke_color=line_color, stroke_width=sw * 0.4),
                             num_dashes=34)
        legs = VGroup(*[
            DashedVMobject(Rectangle(width=0.2, height=1.6, stroke_color=line_color, stroke_width=sw * 0.4)
                           .move_to(RIGHT * x + DOWN * 0.91), num_dashes=14)
            for x in (-2.0, 2.0)
        ])
        upper = DashedLine(shoulder, elbow, color=line_color, stroke_width=sw * 0.5, dash_length=0.25)
        lower = DashedLine(elbow, hand, color=line_color, stroke_width=sw * 0.5, dash_length=0.25)
        fingers = VGroup(
            DashedLine(hand, hand + LEFT * 0.16 + DOWN * 0.26, color=line_color, stroke_width=sw * 0.4),
            DashedLine(hand, hand + RIGHT * 0.16 + DOWN * 0.26, color=line_color, stroke_width=sw * 0.4),
        )
        mount = DashedVMobject(Rectangle(width=0.8, height=0.2, stroke_color=line_color, stroke_width=sw * 0.4)
                               .move_to(shoulder + UP * 0.12), num_dashes=8)
        joints = VGroup(*[Circle(radius=0.09, stroke_color=line_color, stroke_width=sw * 0.3).move_to(p)
                          for p in (shoulder, elbow, hand)])
        crumbs = VGroup(*[Dot(RIGHT * x + UP * (0.11 + crumb_r * k), radius=crumb_r * k, color=GRAY)
                          for x in crumb_xs])
    else:
        top = Rectangle(width=5.0, height=0.22, stroke_width=0, fill_color=BROWN, fill_opacity=1)
        legs = VGroup(*[
            Rectangle(width=0.2, height=1.6, stroke_width=0, fill_color=BROWN, fill_opacity=1)
            .move_to(RIGHT * x + DOWN * 0.91)
            for x in (-2.0, 2.0)
        ])
        upper = Line(shoulder, elbow, color=TEAL, stroke_width=sw)
        lower = Line(elbow, hand, color=TEAL, stroke_width=sw)
        fingers = VGroup(
            Line(hand, hand + LEFT * 0.16 + DOWN * 0.26, color=TEAL, stroke_width=sw * 0.65),
            Line(hand, hand + RIGHT * 0.16 + DOWN * 0.26, color=TEAL, stroke_width=sw * 0.65),
        )
        mount = Rectangle(width=0.8, height=0.2, stroke_width=0, fill_color=GRAY, fill_opacity=1)
        mount.move_to(shoulder + UP * 0.12)
        joints = VGroup(*[Dot(p, radius=0.1, color=INK) for p in (shoulder, elbow, hand)])
        crumbs = VGroup(*[Dot(RIGHT * x + UP * (0.11 + crumb_r * k), radius=crumb_r * k, color=SAND)
                          for x in crumb_xs])
    arm = VGroup(upper, lower, fingers, joints)
    group = VGroup(top, legs, crumbs, mount, arm)
    group.scale(scale, about_point=ORIGIN)
    group.top, group.legs, group.crumbs, group.mount, group.arm = top, legs, crumbs, mount, arm
    return group


def stick_robot(height=1.2, color=TEAL):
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
    head = Circle(radius=0.2, stroke_width=0, fill_color=INK, fill_opacity=1)
    shoulders = Arc(radius=0.38, start_angle=0, angle=PI, color=INK, stroke_width=6)
    shoulders.next_to(head, DOWN, buff=0.06)
    return VGroup(head, shoulders).scale(scale)


def film(width, height):
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height, stroke_color=SOFT,
                             stroke_width=2.5, fill_color=PANEL, fill_opacity=1)
    left = frame.get_corner(DL) + RIGHT * 0.18 + UP * 0.15
    right = frame.get_corner(DR) + LEFT * 0.18 + UP * 0.15
    track = Line(left, right, color=FAINT, stroke_width=4)
    fill = Line(left, left + RIGHT * 0.01, color=SOFT, stroke_width=4)
    group = VGroup(frame, track, fill)
    group.frame, group.track, group.fill = frame, track, fill
    return group


def play_fill(panel):
    return panel.fill.animate.put_start_and_end_on(panel.track.get_start(), panel.track.get_end())


def check_mark(color=AMBER):
    a, b, c = np.array([-0.18, 0.0, 0]), np.array([-0.04, -0.15, 0]), np.array([0.22, 0.2, 0])
    return VGroup(Line(a, b, color=color, stroke_width=7), Line(b, c, color=color, stroke_width=7))


def pill(text, color=GRAY, size=26):
    label = T(text, size=size, color=color)
    box = RoundedRectangle(corner_radius=0.2, width=label.width + 0.45, height=label.height + 0.28,
                           stroke_color=color, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    label.move_to(box)
    return VGroup(box, label)


def scoreboard(width=1.9, height=1.3):
    board = RoundedRectangle(corner_radius=0.1, width=width, height=height, stroke_color=GRAY, stroke_width=2,
                             fill_color=GRAY, fill_opacity=0.85)
    cells = VGroup(*[Rectangle(width=0.3, height=0.5, stroke_width=0, fill_color=PANEL, fill_opacity=0.9)
                     for _ in range(4)]).arrange(RIGHT, buff=0.1).move_to(board)
    return VGroup(board, cells)


def predictor(width=2.4, height=1.25, radius=0.42):
    box = RoundedRectangle(corner_radius=0.14, width=width, height=height, stroke_color=GREEN_ROLE,
                           stroke_width=2.5, fill_color=GREEN_ROLE, fill_opacity=0.14)
    pivot = box.get_center() + DOWN * height * 0.22
    gauge = Arc(radius=radius, start_angle=0, angle=PI, arc_center=pivot, color=GREEN_ROLE, stroke_width=4)
    needle = Line(pivot, pivot + UP * radius * 0.85, color=INK, stroke_width=4)
    hub = Dot(pivot, radius=0.05, color=INK)
    group = VGroup(box, gauge, needle, hub)
    group.box, group.needle, group.pivot = box, needle, pivot
    return group


class S06(NarratedScene):
    def construct(self):
        # ---------------- Beat 1: the table returns; a comparison replaces the score ----------------
        with self.beat("s06b01") as b:
            heading = Heading("Back to the table")
            tag = Tag("author_interpretation")
            source = Source(self.paper["short"])
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            crumb_xs = [-2.2, -1.75, -1.3, -0.85, -0.4, 0.15, 0.6, 1.05, 1.5, 1.95]
            big = table_motif(0.72, crumb_xs, crumb_r=0.06, sw=9).move_to(LEFT * 4.25 + DOWN * 0.35)
            arm_offset = RIGHT * 2.0 + UP * 1.4
            big.arm.shift(arm_offset)
            big.mount.shift(arm_offset)
            self.play(GrowFromEdge(big.top, LEFT), LaggedStart(*[GrowFromEdge(l, UP) for l in big.legs],
                                                               lag_ratio=0.4), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.6) for c in big.crumbs], lag_ratio=0.12),
                      run_time=0.9)
            self.play(VGroup(big.arm, big.mount).animate.shift(-arm_offset), run_time=1.0)

            pa = film(2.5, 1.9).move_to(RIGHT * 0.95 + UP * 0.4)
            pb = film(2.5, 1.9).move_to(RIGHT * 3.95 + UP * 0.4)
            mini_a = table_motif(0.27, [-2.1, -1.45, -0.8, -0.1, 0.55, 1.2, 1.9], crumb_r=0.06, sw=4)
            mini_b = table_motif(0.27, [-1.2, 1.4], crumb_r=0.06, sw=4)
            mini_a.move_to(pa.frame.get_center() + UP * 0.12)
            mini_b.move_to(pb.frame.get_center() + UP * 0.12)
            la = T("A", size=34, color=INK, weight=SEMIBOLD).next_to(pa.frame, UP, buff=0.2)
            lb = T("B", size=34, color=INK, weight=SEMIBOLD).next_to(pb.frame, UP, buff=0.2)
            hypo = pill("Hypothetical").move_to(RIGHT * 2.45 + UP * 2.4)
            viewer = person().move_to(RIGHT * 2.45 + DOWN * 1.25)
            self.play(FadeIn(pa), FadeIn(pb), FadeIn(mini_a), FadeIn(mini_b), FadeIn(la), FadeIn(lb),
                      FadeIn(hypo), run_time=1.0)
            self.play(FadeIn(viewer, shift=UP * 0.2), run_time=0.6)
            sweep = 0.28
            self.play(play_fill(pa), play_fill(pb),
                      VGroup(mini_a.arm, mini_a.mount).animate(rate_func=there_and_back).shift(LEFT * sweep),
                      VGroup(mini_b.arm, mini_b.mount).animate(rate_func=there_and_back).shift(LEFT * sweep),
                      VGroup(big.arm, big.mount).animate(rate_func=there_and_back).shift(LEFT * 0.6),
                      run_time=2.6)
            tick = check_mark().next_to(lb, RIGHT, buff=0.25)
            self.play(pb.frame.animate.set_stroke(AMBER, width=5), FadeIn(tick, scale=0.6),
                      Indicate(viewer, color=INK, scale_factor=1.08), run_time=0.9)
            question = T("Cheap enough oversight?", size=32, color=INK, weight=MEDIUM)
            question.move_to(RIGHT * 2.45 + DOWN * 2.45)
            self.play(FadeIn(question, shift=UP * 0.15), run_time=0.8)
            used = 0.8 + 1.0 + 0.9 + 1.0 + 1.0 + 0.6 + 2.6 + 0.9 + 0.8
            self.wait(max(0.0, b.duration - used - 0.9))
            self.play(FadeOut(VGroup(big, pa, pb, mini_a, mini_b, la, lb, hypo, viewer, tick, question)),
                      run_time=0.9)

        # ---------------- Beat 2: cost estimate and sparse feedback ----------------
        with self.beat("s06b02") as b:
            self.remove(tag)
            tag = Tag("author_interpretation")
            self.add(tag)
            data = self.dataset("d2")
            chart = BarChart(data["points"], colors=[GRAY, VIOLET], width=5.6, height=2.3,
                             unit="US dollars, one Atari run", label_size=30)
            chart.unit.set_color(SOFT)
            chart.unit.shift(UP * 0.3)
            chart.move_to(UP * 0.7)
            self.play(FadeIn(chart.frame), run_time=0.8)
            self.play(bars_grow(chart), run_time=1.6)
            self.play(FadeIn(chart.values), run_time=0.7)
            self.wait(1.4)

            n = 420
            x0, x1 = -5.4, 5.4
            y = -2.45
            xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
            ticks = VGroup(*[Line([x, y - 0.14, 0], [x, y + 0.14, 0], color=GRAY, stroke_width=1.0) for x in xs])
            strip_label = T("Agent's interactions", size=26, color=SOFT)
            strip_label.next_to([x1, y + 0.2, 0], UP, buff=0.15).align_to([x1, 0, 0], RIGHT)
            # irregular positions spread along the whole strip, with no schedule implied
            picks = [63, 247, 318]
            marks = VGroup(*[Line([xs[i], y - 0.26, 0], [xs[i], y + 0.26, 0], color=VIOLET, stroke_width=4.5)
                             for i in picks])
            self.play(FadeIn(ticks, lag_ratio=0.01), FadeIn(strip_label), run_time=1.5)
            self.play(LaggedStart(*[GrowFromCenter(m) for m in marks], lag_ratio=0.35), run_time=1.4)
            few = T("less than 1% got feedback", size=30, color=VIOLET).move_to(DOWN * 3.1)
            self.play(FadeIn(few, shift=UP * 0.1), run_time=0.7)
            used = 0.8 + 1.6 + 0.7 + 1.4 + 1.5 + 1.4 + 0.7
            self.wait(max(0.0, b.duration - used - 0.9))
            self.play(FadeOut(VGroup(chart, ticks, strip_label, marks, few)), run_time=0.9)

        # ---------------- Beat 3: evidence boundary ----------------
        with self.beat("s06b03") as b:
            self.remove(tag)
            tag = Tag("limitation")
            self.add(tag)
            box = RoundedRectangle(corner_radius=0.25, width=5.8, height=4.1, stroke_color=TEAL, stroke_width=3,
                                   fill_color=PANEL, fill_opacity=0.6).move_to(LEFT * 3.2 + DOWN * 0.2)
            tested = T("Tested", size=34, color=TEAL, weight=SEMIBOLD).move_to(box.get_top() + DOWN * 0.45)
            floor = Line(LEFT * 5.2 + DOWN * 0.95, LEFT * 3.6 + DOWN * 0.95, color=MUTED, stroke_width=3)
            bot = stick_robot(1.3)
            bot.shift(LEFT * 4.4 + DOWN * 0.95 - bot[0].get_center())
            screen = Rectangle(width=1.9, height=1.4, stroke_color=MUTED, stroke_width=2.5,
                               fill_color="#05070A", fill_opacity=1).move_to(LEFT * 1.95 + DOWN * 0.25)
            paddle = Rectangle(width=0.55, height=0.12, stroke_width=0, fill_color=TEAL, fill_opacity=1)
            paddle.move_to(screen.get_bottom() + UP * 0.2 + LEFT * 0.4)
            ball = Dot(screen.get_center() + UP * 0.3 + RIGHT * 0.3, radius=0.06, color=SOFT)
            sims = T("Simulated robots and Atari", size=30, color=INK).move_to(box.get_bottom() + UP * 0.5)
            self.play(Create(box), FadeIn(tested), run_time=1.2)
            self.play(Create(floor), FadeIn(bot, shift=UP * 0.2), FadeIn(screen), FadeIn(paddle), FadeIn(ball),
                      run_time=1.2)
            self.play(bot.animate.shift(UP * 0.35), paddle.animate.shift(RIGHT * 0.7),
                      ball.animate.shift(DOWN * 0.7 + RIGHT * 0.05), run_time=0.6)
            self.play(bot.animate.shift(DOWN * 0.35), paddle.animate.shift(LEFT * 0.2),
                      ball.animate.shift(UP * 0.5 + LEFT * 0.4), run_time=0.6)
            self.play(FadeIn(sims), run_time=0.7)
            self.wait(4.6)

            ghost = table_motif(0.58, [-1.9, -1.1, -0.3, 0.6, 1.5], crumb_r=0.05, sw=7, dashed=True)
            ghost.set_stroke(opacity=0.55).move_to(RIGHT * 3.6 + UP * 0.55)
            ghost.crumbs.set_fill(opacity=0.55)
            not_tested = T("Not tested", size=32, color=GRAY, weight=SEMIBOLD).move_to(RIGHT * 3.6 + DOWN * 1.2)
            real = T("Real robots and deployed systems", size=30, color=SOFT, width=18)
            real.next_to(not_tested, DOWN, buff=0.3)
            self.play(FadeIn(ghost), run_time=1.2)
            self.play(FadeIn(not_tested), FadeIn(real), run_time=0.8)
            used = 1.2 + 1.2 + 0.6 + 0.6 + 0.7 + 4.6 + 1.2 + 0.8
            self.wait(max(0.0, b.duration - used - 0.9))
            self.play(FadeOut(VGroup(box, tested, floor, bot, screen, paddle, ball, sims, ghost, not_tested, real)),
                      run_time=0.9)

        # ---------------- Beat 4: the long-term hope, a balance ----------------
        with self.beat("s06b04") as b:
            self.remove(tag)
            tag = Tag("author_interpretation")
            self.add(tag)
            qa = film(1.3, 0.95)
            qb = film(1.3, 0.95).next_to(qa, RIGHT, buff=0.2)
            for q in (qa, qb):
                q.fill.put_start_and_end_on(q.track.get_start(), q.track.get_end())
            ra = stick_robot(0.55).move_to(qa.frame.get_center() + UP * 0.05)
            rb = stick_robot(0.55).move_to(qb.frame.get_center() + UP * 0.05)
            la = T("A", size=30, color=INK, weight=SEMIBOLD).next_to(qa.frame, UP, buff=0.12)
            lb = T("B", size=30, color=INK, weight=SEMIBOLD).next_to(qb.frame, UP, buff=0.12)
            who = person(0.85).next_to(VGroup(qa, qb), LEFT, buff=0.3).align_to(qa.frame, DOWN)
            prefs = T("Human preferences", size=32, color=VIOLET, weight=MEDIUM)
            body = VGroup(who, qa, qb, ra, rb, la, lb)
            prefs.next_to(body, UP, buff=0.3)
            left_side = VGroup(body, prefs)

            board = scoreboard()
            prog = T("Programmed score", size=32, color=SOFT, weight=MEDIUM).next_to(board, UP, buff=0.3)
            right_side = VGroup(board, prog)

            pivot_pt = np.array([0.0, -1.55, 0])
            theta = ValueTracker(0.2)
            dl = ValueTracker(3.4)
            dr = ValueTracker(4.1)

            def u():
                t = theta.get_value()
                return np.array([np.cos(t), np.sin(t), 0])

            def lift(m):
                return m.height / 2 + m.width / 2 * abs(np.tan(theta.get_value())) + 0.14

            beam = always_redraw(lambda: Line(pivot_pt - 5.0 * u(), pivot_pt + 5.0 * u(), color=INK, stroke_width=5))
            stand = Polygon(pivot_pt, pivot_pt + DOWN * 0.7 + LEFT * 0.45, pivot_pt + DOWN * 0.7 + RIGHT * 0.45,
                            stroke_width=0, fill_color=MUTED, fill_opacity=1)
            left_side.add_updater(lambda m: m.move_to(pivot_pt - dl.get_value() * u() + UP * lift(m)))
            right_side.add_updater(lambda m: m.move_to(pivot_pt + dr.get_value() * u() + UP * lift(m)))
            self.play(FadeIn(stand), Create(beam), run_time=0.8)
            self.play(FadeIn(left_side), run_time=1.0)
            self.play(FadeIn(right_side), run_time=1.0)
            self.wait(0.8)
            self.play(theta.animate.set_value(0.0), dl.animate.set_value(2.45), dr.animate.set_value(2.45),
                      run_time=3.6)
            left_side.clear_updaters()
            right_side.clear_updaters()
            beam.clear_updaters()
            used = 0.8 + 1.0 + 1.0 + 0.8 + 3.6
            self.wait(max(0.0, b.duration - used - 0.9))
            self.play(FadeOut(VGroup(left_side, right_side, beam, stand)), run_time=0.9)

        # ---------------- Beat 5: the takeaway loop ----------------
        with self.beat("s06b05") as b:
            self.remove(tag)
            tag = Tag("author_interpretation")
            self.add(tag)
            ghost = table_motif(0.36, [-1.9, -0.9, 0.2, 1.3], crumb_r=0.045, sw=5, dashed=True)
            ghost.set_stroke(opacity=0.4).move_to(RIGHT * 5.45 + UP * 0.95)
            ghost.crumbs.set_fill(opacity=0.4)
            not_tested = T("Not tested", size=30, color=GRAY).next_to(ghost, DOWN, buff=0.3)

            ground_y = 0.35
            floor = Line(LEFT * 1.55 + UP * ground_y, RIGHT * 0.05 + UP * ground_y, color=MUTED, stroke_width=3)
            bot = stick_robot(1.3)
            bot.shift(LEFT * 0.75 + UP * ground_y - bot[0].get_center())

            qa = film(1.3, 0.95).move_to(LEFT * 4.55 + DOWN * 1.3)
            qb = film(1.3, 0.95).move_to(LEFT * 3.05 + DOWN * 1.3)
            for q in (qa, qb):
                q.fill.put_start_and_end_on(q.track.get_start(), q.track.get_end())
            ra = stick_robot(0.55).move_to(qa.frame.get_center() + UP * 0.05)
            rb = stick_robot(0.55).move_to(qb.frame.get_center() + UP * 0.05)
            la = T("A", size=30, color=INK, weight=SEMIBOLD).next_to(qa.frame, DOWN, buff=0.15)
            lb = T("B", size=30, color=INK, weight=SEMIBOLD).next_to(qb.frame, DOWN, buff=0.15)
            panels = VGroup(qa, qb, ra, rb)
            pred = predictor().move_to(RIGHT * 2.2 + DOWN * 1.3)

            a1 = CurvedArrow(bot.get_left() + LEFT * 0.3 + UP * 0.2, panels.get_top() + UP * 0.15,
                             angle=PI / 4, color=SOFT, stroke_width=4, tip_length=0.22)
            a2 = Arrow(qb.frame.get_right() + RIGHT * 0.12, pred.box.get_left() + LEFT * 0.12, buff=0,
                       color=SOFT, stroke_width=4, tip_length=0.22, max_tip_length_to_length_ratio=0.2)
            a3 = CurvedArrow(pred.box.get_top() + UP * 0.15, bot.get_right() + RIGHT * 0.3 + UP * 0.2,
                             angle=PI / 4, color=SOFT, stroke_width=4, tip_length=0.22)
            arrows = [a1, a2, a3]

            self.play(FadeIn(ghost), FadeIn(not_tested), run_time=0.8)
            self.play(Create(floor), FadeIn(bot, shift=DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(panels), FadeIn(la), FadeIn(lb), FadeIn(pred), run_time=0.9)
            self.play(*[Create(a) for a in arrows], run_time=1.2)
            scope = T("In these experiments", size=30, color=SOFT).move_to(RIGHT * 1.8 + UP * 2.05)
            self.play(FadeIn(scope), run_time=0.6)

            pick = T("Pick the better clip", size=30, color=AMBER, weight=MEDIUM).move_to(LEFT * 3.8 + DOWN * 2.8)
            tick = check_mark().scale(0.8).next_to(lb, RIGHT, buff=0.2)
            self.play(qb.frame.animate.set_stroke(AMBER, width=5), FadeIn(tick, scale=0.6), FadeIn(pick),
                      run_time=0.9)

            base = bot.copy()
            pivot = bot.get_center()

            def flip(m, a):
                m.become(base.copy())
                m.rotate(TAU * smooth(a), about_point=pivot)
                m.shift(UP * 1.1 * 4 * a * (1 - a))

            pulse = Succession(*[ShowPassingFlash(a.copy().set_stroke(AMBER, width=8), time_width=0.6)
                                 for a in arrows])
            self.play(pulse, UpdateFromAlphaFunc(bot, flip), run_time=2.4)
            bot.become(base)
            keep = T("Keep the feedback coming", size=30, color=AMBER, weight=MEDIUM).move_to(RIGHT * 2.2 + DOWN * 2.8)
            self.play(FadeIn(keep), Indicate(pred.box, color=GREEN_ROLE, scale_factor=1.04), run_time=0.9)
