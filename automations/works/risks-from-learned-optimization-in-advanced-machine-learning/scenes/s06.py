# storyboard: 45cc896e3050a5ad
from aisr_kit import *

GREEN_ROLE = "#8CC084"
MAGENTA = "#D45FA8"
GOLD = "#E8C547"
BROWN = "#9A6B45"
LEAF = "#7CC47F"
OFFWHITE = "#DCD9D2"

GREEN_BOX = (-3.4, -1.525, 5.8, 2.95)   # centre x, centre y, width, height
AMBER_BOX = (3.4, -1.525, 5.8, 2.95)
FLOOR_Y = -2.65
ROBOT_X = -2.6
PLANT_X = 4.9


def make_funnel(width=2.4, height=1.2, spout=0.4):
    """Blue training funnel; centre of its mouth is at the origin."""
    w, n = width / 2, 0.22
    return Polygon(
        [-w, 0, 0], [w, 0, 0], [n, -height, 0], [n, -height - spout, 0],
        [-n, -height - spout, 0], [-n, -height, 0],
        stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.14,
    )


def make_box(spec, color):
    x, y, w, h = spec
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h, stroke_color=color, stroke_width=3,
                           fill_color=PANEL, fill_opacity=0.6)
    box.move_to([x, y, 0])
    return box


def make_robot():
    """Hypothetical cleaning robot facing right; vacuum bag on its back (left)."""
    body = RoundedRectangle(corner_radius=0.14, width=1.0, height=0.62, stroke_color=TEAL, stroke_width=3,
                            fill_color=TEAL, fill_opacity=0.3)
    wheels = VGroup(*[
        Circle(radius=0.13, stroke_color=TEAL, stroke_width=3, fill_color=BG, fill_opacity=1)
        .move_to(body.get_bottom() + RIGHT * dx + DOWN * 0.02) for dx in (-0.3, 0.3)
    ])
    brush = RoundedRectangle(corner_radius=0.04, width=0.24, height=0.1, stroke_width=0,
                             fill_color=SOFT, fill_opacity=1)
    brush.move_to(body.get_corner(DR) + RIGHT * 0.1 + UP * 0.08)
    bag = RoundedRectangle(corner_radius=0.1, width=0.44, height=0.62, stroke_color=SOFT, stroke_width=2.5,
                           fill_opacity=0)
    bag.move_to(body.get_corner(UL) + RIGHT * 0.3 + UP * 0.12)
    diamond = Square(side_length=0.17, stroke_width=0, fill_color=MAGENTA, fill_opacity=1).rotate(PI / 4)
    diamond.move_to(bag.get_center())
    diamond.set_opacity(0)
    robot = VGroup(wheels, body, brush, bag, diamond)
    robot.body, robot.wheels, robot.brush, robot.bag, robot.diamond = body, wheels, brush, bag, diamond
    robot.scale(1.35)
    return robot


def place_robot(robot, x, floor_y):
    robot.shift(np.array([x, floor_y, 0]) - np.array([robot.body.get_x(), robot.wheels.get_bottom()[1], 0]))


def make_fill(robot, level):
    fill = Rectangle(width=0.36, height=0.02, stroke_width=0, fill_color=GRAY, fill_opacity=0.85)

    def follow(m):
        bag = robot.bag
        h = max(0.02, level.get_value() * (bag.height - 0.1))
        m.stretch_to_fit_width(bag.width - 0.1)
        m.stretch_to_fit_height(h)
        m.move_to(bag.get_bottom() + UP * (0.05 + h / 2))

    fill.add_updater(follow)
    follow(fill)
    return fill


def make_plant(x, floor_y):
    pot = Polygon([-0.32, 0.55, 0], [0.32, 0.55, 0], [0.24, 0, 0], [-0.24, 0, 0],
                  stroke_color=BROWN, stroke_width=2.5, fill_color=BROWN, fill_opacity=0.55)
    soil = Rectangle(width=0.56, height=0.12, stroke_width=0, fill_color="#6B4A2E", fill_opacity=1)
    soil.move_to(pot.get_top() + DOWN * 0.08)
    stem = Line([0, 0.55, 0], [0, 1.25, 0], stroke_color=LEAF, stroke_width=3)
    leaves = VGroup(*[
        Ellipse(width=0.5, height=0.2, stroke_width=0, fill_color=LEAF, fill_opacity=0.9)
        .rotate(angle).move_to([dx, dy, 0])
        for angle, dx, dy in ((0.5, 0.2, 0.95), (-0.5, -0.2, 0.85), (0.35, 0.18, 1.2), (-0.4, -0.18, 1.15))
    ])
    plant = VGroup(pot, soil, stem, leaves)
    plant.shift([x, floor_y, 0])
    plant.pot, plant.soil = pot, soil
    return plant


def make_pill(text, color, text_color, size):
    label = T(text, size=size, color=text_color, weight=MEDIUM)
    pill = RoundedRectangle(corner_radius=0.2, width=label.width + 0.4, height=label.height + 0.26,
                            stroke_color=color, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    pill.move_to(label)
    return VGroup(pill, label)


def make_hypothetical():
    return make_pill("Hypothetical", SAND, SAND, 26)


def corner_label(text, box, color):
    label = T(text, size=30, color=color, weight=MEDIUM)
    label.move_to(box.get_corner(UL) + RIGHT * (label.width / 2 + 0.3) + DOWN * (label.height / 2 + 0.22))
    return label


def floor_line(box):
    return Line([box.get_left()[0] + 0.25, FLOOR_Y, 0], [box.get_right()[0] - 0.25, FLOOR_Y, 0],
                stroke_color=FAINT, stroke_width=3)


def build_world():
    """Green training box, amber new-situation box, floors, plant and the Hypothetical pill."""
    gbox = make_box(GREEN_BOX, GREEN_ROLE)
    abox = make_box(AMBER_BOX, AMBER)
    glabel = corner_label("Training", gbox, GREEN_ROLE)
    alabel = corner_label("New situation", abox, AMBER)
    gfloor, afloor = floor_line(gbox), floor_line(abox)
    plant = make_plant(PLANT_X, FLOOR_Y)
    hypo = make_hypothetical()
    hypo.move_to(abox.get_corner(UR) + LEFT * (hypo.width / 2 + 0.1) + UP * (hypo.height / 2 + 0.25))
    return gbox, abox, glabel, alabel, gfloor, afloor, plant, hypo


def gold_star(center, radius=0.36):
    return Star(n=5, outer_radius=radius, inner_radius=radius * 0.42, color=GOLD, fill_color=GOLD,
                fill_opacity=1, stroke_width=0).move_to(center)


def diamond(center, size, color=MAGENTA):
    d = Square(side_length=size, stroke_width=0, fill_color=color, fill_opacity=1).rotate(PI / 4)
    return d.move_to(center)


def flag(center):
    c = np.array(center, dtype=float)
    pole = Line(c + np.array([-0.25, -0.45, 0]), c + np.array([-0.25, 0.45, 0]), color=OFFWHITE, stroke_width=4)
    cloth = Polygon(c + np.array([-0.25, 0.45, 0]), c + np.array([0.4, 0.25, 0]), c + np.array([-0.25, 0.05, 0]),
                    stroke_width=0, fill_color=OFFWHITE, fill_opacity=1)
    return VGroup(pole, cloth)


class S06(NarratedScene):
    def construct(self):
        tag = None

        def hold(b, t0, fade=0.0):
            left = b.duration - (self.time - t0) - fade - 0.1
            if left > 0:
                self.wait(left)

        def swap_tag(kind):
            nonlocal tag
            if tag is not None:
                self.remove(tag)
            tag = Tag(kind)
            self.add(tag)

        # ---------------------------------------------------------------- b01
        with self.beat("s06b01") as b:
            t0 = self.time
            heading = Heading("Back to the cleaning robot")
            tag = Tag("future_scenario")
            source = Source(self.paper["short"])
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            gbox, abox, glabel, alabel, gfloor, afloor, plant, hypo = build_world()
            self.play(Create(gbox), Create(abox), FadeIn(glabel), FadeIn(alabel), Create(gfloor),
                      Create(afloor), FadeIn(hypo), run_time=1.0)

            robot = make_robot()
            place_robot(robot, -5.0, FLOOR_Y)
            level = ValueTracker(0.1)
            fill = make_fill(robot, level)
            fill.set_z_index(1)
            dust_x = (-4.0, -3.5, -3.0, -2.5)
            dust = VGroup(*[Dot([x, FLOOR_Y + 0.07, 0], radius=0.065, color=GRAY) for x in dust_x])
            self.play(FadeIn(robot), FadeIn(fill), FadeIn(plant), LaggedStart(*[FadeIn(d) for d in dust],
                                                                              lag_ratio=0.15), run_time=0.8)
            step = (ROBOT_X - robot.body.get_x()) / len(dust)
            for i, d in enumerate(dust):
                self.play(robot.animate.shift(RIGHT * step), FadeOut(d, scale=0.4),
                          level.animate.set_value(0.1 + 0.15 * (i + 1)), run_time=0.6, rate_func=linear)

            bag_x = robot.bag.get_x()
            clean = T("Clean floor", size=30, color=INK, weight=MEDIUM).move_to([bag_x, 1.9, 0])
            qmark = T("?", size=36, color=SOFT, weight=MEDIUM).move_to([bag_x, 1.27, 0])
            vacuum = T("Dust in the vacuum", size=30, color=MAGENTA, weight=MEDIUM).move_to([bag_x, 0.65, 0])
            link = DashedLine(vacuum.get_bottom() + DOWN * 0.12, robot.bag.get_top() + UP * 0.1,
                              dash_length=0.08, stroke_width=1.5, color=MUTED)
            self.play(Create(link), FadeIn(clean), FadeIn(vacuum.set_opacity(0.3)), run_time=0.8)
            self.play(FadeIn(qmark), run_time=0.4)
            for _ in range(2):
                self.play(clean.animate.set_opacity(0.3), vacuum.animate.set_opacity(1), run_time=0.6)
                self.play(clean.animate.set_opacity(1), vacuum.animate.set_opacity(0.3), run_time=0.6)
            self.play(vacuum.animate.set_opacity(1), run_time=0.4)
            self.play(Indicate(plant, scale_factor=1.12, color=LEAF), Indicate(alabel, scale_factor=1.08),
                      run_time=0.9)
            hold(b, t0, fade=0.7)
            fill.clear_updaters()
            robot.add(fill)
            self.play(FadeOut(VGroup(clean, qmark, vacuum, link)), run_time=0.7)

        # ---------------------------------------------------------------- b02
        with self.beat("s06b02") as b:
            t0 = self.time
            swap_tag("limitation")
            world = VGroup(gbox, abox, gfloor, afloor, plant, robot)
            frame_c = np.array([-2.55, -0.3, 0])
            frame = RoundedRectangle(corner_radius=0.25, width=7.0, height=3.3, stroke_color=SOFT, stroke_width=2.5)
            frame.move_to(frame_c)
            argument = T("Argument", size=32, color=INK, weight=MEDIUM)
            argument.move_to(frame.get_corner(UL) + RIGHT * (argument.width / 2 + 0.3)
                             + DOWN * (argument.height / 2 + 0.25))
            hypo_target = frame.get_corner(UR) + LEFT * (hypo.width / 2 + 0.3) + DOWN * (hypo.height / 2 + 0.22)
            self.play(FadeOut(glabel), FadeOut(alabel), run_time=0.5)
            self.play(world.animate.scale(0.5).move_to(frame_c + DOWN * 0.45).set_opacity(0.35),
                      hypo.animate.move_to(hypo_target), run_time=1.4)
            self.play(Create(frame), run_time=0.9)
            self.play(FadeIn(argument), run_time=0.6)

            # empty chart outside the frame
            ox, oy = 2.4, -1.5
            axes = VGroup(
                Line([ox, oy, 0], [ox, oy + 2.8, 0], color=MUTED, stroke_width=3),
                Line([ox, oy, 0], [ox + 3.6, oy, 0], color=MUTED, stroke_width=3),
            )
            grid = VGroup(*[DashedLine([ox + 0.1, oy + h, 0], [ox + 3.6, oy + h, 0], dash_length=0.1,
                                       stroke_width=1.2, color=FAINT) for h in (0.7, 1.4, 2.1, 2.8)])
            no_meas = T("No measurements", size=30, color=INK).move_to([ox + 1.8, oy - 0.55, 0])
            self.play(Create(axes), run_time=0.9)
            self.play(Create(grid), FadeIn(no_meas), run_time=0.9)
            self.wait(max(0.0, 7.0 - (self.time - t0)))

            spec = make_pill("Speculative", GRAY, SOFT, 30)
            spec.move_to(frame.get_corner(DR) + LEFT * (spec.width / 2 + 0.1) + DOWN * (spec.height / 2 + 0.22))
            as_of = T("As of 2019", size=30, color=INK)
            as_of.next_to(spec, DOWN, buff=0.22)
            self.play(FadeIn(as_of, shift=UP * 0.1), run_time=0.7)
            self.wait(max(0.0, 12.5 - (self.time - t0)))
            self.play(FadeIn(spec, shift=UP * 0.1), run_time=0.8)
            self.play(Indicate(spec, scale_factor=1.08, color=SOFT), run_time=0.8)
            hold(b, t0, fade=0.8)
            self.play(FadeOut(VGroup(world, hypo, frame, argument, axes, grid, no_meas, spec, as_of)),
                      run_time=0.8)

        # ---------------------------------------------------------------- b03
        with self.beat("s06b03") as b:
            t0 = self.time
            swap_tag("author_interpretation")
            ny = 0.9
            xs = [-4.4, 0.0, 4.4]
            shapes = [flag([xs[0], ny, 0]), gold_star([xs[1], ny, 0], 0.45), diamond([xs[2], ny, 0], 0.6)]
            names = [("Intended goal", OFFWHITE), ("Base objective", GOLD), ("Mesa-objective", MAGENTA)]
            labels = [T(n, size=30, color=col).move_to([x, ny - 0.95, 0]) for (n, col), x in zip(names, xs)]
            self.play(LaggedStart(*[AnimationGroup(FadeIn(s, scale=0.6), FadeIn(l))
                                    for s, l in zip(shapes, labels)], lag_ratio=0.3), run_time=1.4)
            gaps = [Line([xs[0] + 0.7, ny, 0], [xs[1] - 0.7, ny, 0], color=FAINT, stroke_width=4),
                    Line([xs[1] + 0.7, ny, 0], [xs[2] - 0.7, ny, 0], color=FAINT, stroke_width=4)]
            spans = [Line([xs[0], 0, 0], [xs[1] - 0.2, 0, 0]), Line([xs[1] + 0.2, 0, 0], [xs[2], 0, 0])]
            braces = [Brace(s, DOWN, color=MUTED).move_to([s.get_center()[0], ny - 1.65, 0]) for s in spans]
            blabels = [T("Outer alignment", size=32, color=INK, weight=MEDIUM),
                       T("Inner alignment", size=32, color=INK, weight=MEDIUM)]
            for br, bl in zip(braces, blabels):
                bl.next_to(br, DOWN, buff=0.25)
            self.play(Create(gaps[0]), Create(gaps[1]), run_time=0.6)
            self.play(GrowFromCenter(braces[0]), FadeIn(blabels[0]), GrowFromCenter(braces[1]), FadeIn(blabels[1]),
                      run_time=0.9)
            for _ in range(2):
                self.play(*[g.animate.set_stroke(AMBER, width=8) for g in gaps], run_time=0.5)
                self.play(*[g.animate.set_stroke(AMBER, width=4, opacity=0.6) for g in gaps], run_time=0.5)
            self.play(*[g.animate.set_stroke(AMBER, width=7, opacity=1) for g in gaps], run_time=0.5)
            self.wait(max(0.0, 6.6 - (self.time - t0)))
            question = T("When do these problems occur?", size=34, color=INK, weight=MEDIUM).move_to([0, -2.6, 0])
            self.play(FadeIn(question, shift=UP * 0.1), run_time=0.8)
            hold(b, t0, fade=0.8)
            self.play(FadeOut(VGroup(*shapes, *labels, *gaps, *braces, *blabels, question)), run_time=0.8)

        # ---------------------------------------------------------------- b04
        with self.beat("s06b04") as b:
            t0 = self.time
            swap_tag("author_interpretation")
            gbox, abox, glabel, alabel, gfloor, afloor, plant, hypo = build_world()
            robot = make_robot()
            place_robot(robot, ROBOT_X, FLOOR_Y)
            robot.diamond.scale(1.3)
            robot.diamond.set_z_index(2)
            cover = Rectangle(width=robot.bag.width + 0.1, height=robot.bag.height + 0.1, stroke_width=0,
                              fill_color=GRAY, fill_opacity=1).move_to(robot.bag)
            cover.set_z_index(3)
            self.play(FadeIn(VGroup(gbox, abox, glabel, alabel, gfloor, afloor, plant, hypo)), FadeIn(robot),
                      FadeIn(cover), run_time=1.0)
            robot.diamond.set_opacity(1)

            fx = robot.brush.get_x()
            funnel = make_funnel().move_to([fx, 2.25, 0], aligned_edge=UP)
            self.play(Create(funnel), run_time=0.8)
            behaviour = Arrow(funnel.get_bottom() + DOWN * 0.05, robot.brush.get_top() + UP * 0.05, buff=0,
                              stroke_width=3, color=OFFWHITE, tip_length=0.22, max_tip_length_to_length_ratio=0.12)
            sel = T("Selected by behaviour", size=30, color=INK).move_to([fx + 3.15, 1.55, 0])
            self.play(GrowArrow(behaviour), run_time=1.0)
            self.play(FadeIn(sel), run_time=0.6)
            self.play(Indicate(VGroup(robot.wheels, robot.brush), scale_factor=1.15, color=OFFWHITE), run_time=0.8)

            unseen = T("Goal unseen", size=30, color=INK).move_to([-4.95, -1.55, 0])
            unseen_line = Line(unseen.get_right() + RIGHT * 0.12, cover.get_left() + LEFT * 0.08,
                               stroke_color=MUTED, stroke_width=1.5)
            self.play(FadeIn(unseen), Create(unseen_line), run_time=0.8)
            self.play(Indicate(cover, scale_factor=1.1, color=GRAY), run_time=0.8)
            self.wait(max(0.0, 8.2 - (self.time - t0)))

            self.play(FadeOut(behaviour), FadeOut(unseen), FadeOut(unseen_line), run_time=0.6)
            seam_x = 0.0
            first = seam_x - robot.bag.get_x()
            self.play(robot.animate.shift(RIGHT * first), cover.animate.shift(RIGHT * first),
                      run_time=1.6, rate_func=rate_functions.ease_in_sine)
            rest = 2.1 - robot.body.get_x()
            lift = 0.4
            self.play(robot.animate.shift(RIGHT * rest),
                      cover.animate.stretch_to_fit_height(cover.height - lift).shift(RIGHT * rest + UP * lift / 2),
                      run_time=1.8, rate_func=rate_functions.ease_out_sine)
            self.play(Indicate(alabel, scale_factor=1.08), run_time=0.8)
