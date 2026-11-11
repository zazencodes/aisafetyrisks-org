# storyboard: b5ade28f9a32fe83
from aisr_kit import *

GREEN_ROLE = "#8CC084"
MAGENTA = "#D45FA8"
GOLD = "#E8C547"
BROWN = "#9A6B45"
LEAF = "#7CC47F"
OFFWHITE = "#DCD9D2"

GREEN_BOX = (-3.4, -0.6, 5.8, 4.2)   # centre x, centre y, width, height
AMBER_BOX = (3.4, -0.6, 5.8, 4.2)
FLOOR_Y = -2.2


def make_funnel(width=3.2, height=1.6, spout=0.5):
    """Blue training funnel; centre of its mouth is at the origin."""
    w, n = width / 2, 0.28
    shape = Polygon(
        [-w, 0, 0], [w, 0, 0], [n, -height, 0], [n, -height - spout, 0],
        [-n, -height - spout, 0], [-n, -height, 0],
        stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.14,
    )
    return shape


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
    diamond.move_to(bag.get_top() + DOWN * 0.18)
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


def make_hypothetical(box):
    text = T("Hypothetical", size=26, color=SAND, weight=MEDIUM)
    pill = RoundedRectangle(corner_radius=0.2, width=text.width + 0.4, height=text.height + 0.26,
                            stroke_color=SAND, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    pill.move_to(text)
    group = VGroup(pill, text)
    group.move_to(box.get_corner(UR) + LEFT * (group.width / 2 + 0.25) + DOWN * (group.height / 2 + 0.22))
    return group


def corner_label(text, box, color):
    label = T(text, size=30, color=color, weight=MEDIUM)
    label.move_to(box.get_corner(UL) + RIGHT * (label.width / 2 + 0.3) + DOWN * (label.height / 2 + 0.25))
    return label


def make_star(center, radius=0.42):
    star = Star(n=5, outer_radius=radius, inner_radius=radius * 0.45, stroke_color=GOLD, stroke_width=2,
                fill_color=GOLD, fill_opacity=0.9)
    star.move_to(center)
    return star


class S01(NarratedScene):
    def construct(self):
        # ---------------------------------------------------------------- b01
        with self.beat("s01b01") as b:
            heading = Heading("A robot that cleans for the wrong reason")
            tag = Tag("background")
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.8)

            funnel = make_funnel().move_to([0, 0.6, 0], aligned_edge=UP).shift(UP * 1.1)
            training = T("Training", size=30, color=BLUE, weight=MEDIUM).move_to([-2.9, 0.9, 0])
            self.play(Create(funnel), FadeIn(training), run_time=1.2)

            star = make_star([3.2, 1.1, 0])
            objective = T("Objective", size=30, color=GOLD).next_to(star, DOWN, buff=0.3)
            self.play(GrowFromCenter(star), FadeIn(objective), run_time=1.0)

            throat = funnel.get_bottom() + UP * 0.75
            shapes = VGroup(
                Square(side_length=0.3), Triangle().scale(0.2), RegularPolygon(n=6).scale(0.18),
                Square(side_length=0.28).rotate(PI / 4),
            )
            for i, s in enumerate(shapes):
                s.set_stroke(GRAY, 2).set_fill(GRAY, 0.35)
                s.move_to([-1.05 + i * 0.7, 2.25, 0])
            self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.2) for s in shapes], lag_ratio=0.2), run_time=0.6)

            for s, side in zip(shapes[:3], (LEFT, RIGHT, LEFT)):
                self.play(s.animate.move_to(throat), Indicate(star, scale_factor=1.1, color=GOLD),
                          run_time=0.5)
                self.play(s.animate.shift(side * 1.0 + UP * 0.5).set_opacity(0), run_time=0.45)

            chosen = shapes[3]
            circle = Circle(radius=0.32, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.35)
            circle.move_to(throat)
            self.play(chosen.animate.move_to(throat), run_time=0.5)
            self.play(ReplacementTransform(chosen, circle), Indicate(star, scale_factor=1.15, color=GOLD),
                      run_time=0.6)
            self.play(circle.animate.move_to([0, -2.0, 0]), run_time=0.8)
            self.wait(0.9)
            self.play(FadeOut(VGroup(funnel, training, star, objective)), circle.animate.move_to([0, -0.6, 0]),
                      run_time=0.9)

        # ---------------------------------------------------------------- b02
        with self.beat("s01b02") as b:
            gbox = make_box(GREEN_BOX, GREEN_ROLE)
            glabel = corner_label("Training", gbox, GREEN_ROLE)
            hypo = make_hypothetical(gbox)
            gfloor = Line([gbox.get_left()[0] + 0.25, FLOOR_Y, 0], [gbox.get_right()[0] - 0.25, FLOOR_Y, 0],
                          stroke_color=FAINT, stroke_width=3)
            new_tag = Tag("future_scenario")
            self.remove(tag)
            self.add(new_tag)
            tag = new_tag
            self.play(Create(gbox), FadeIn(glabel), FadeIn(hypo), Create(gfloor), run_time=1.0)

            robot = make_robot()
            place_robot(robot, -5.4, FLOOR_Y)
            self.play(ReplacementTransform(circle, robot), run_time=1.2)
            level = ValueTracker(0.0)
            fill = make_fill(robot, level)
            fill.set_z_index(1)
            robot.diamond.set_z_index(2)
            self.add(fill)

            dust_x = (-4.6, -4.0, -3.4, -2.8, -2.2)
            dust = VGroup(*[Dot([x, FLOOR_Y + 0.07, 0], radius=0.065, color=GRAY) for x in dust_x])
            self.play(LaggedStart(*[FadeIn(d) for d in dust], lag_ratio=0.15), run_time=0.6)

            for i, d in enumerate(dust):
                dx = d.get_x() - robot.body.get_x() + 0.35
                self.play(robot.animate.shift(RIGHT * dx), FadeOut(d, scale=0.4),
                          level.animate.set_value(0.13 * (i + 1)), run_time=0.7, rate_func=linear)
            self.wait(0.4)

            goal = T("Learned goal - dust in the vacuum", size=30, color=MAGENTA, width=18)
            goal.move_to([gbox.get_x() - 0.4, 0.2, 0])
            self.play(robot.diamond.animate.set_opacity(1).scale(1.3), run_time=0.6)
            goal_line = always_redraw(lambda: Line(goal.get_bottom() + DOWN * 0.1,
                                                   robot.diamond.get_top() + UP * 0.08,
                                                   stroke_color=MAGENTA, stroke_width=1.5))
            self.play(FadeIn(goal), Create(goal_line), run_time=0.8)

        # ---------------------------------------------------------------- b03
        with self.beat("s01b03") as b:
            abox = make_box(AMBER_BOX, AMBER)
            alabel = corner_label("New situation", abox, AMBER)
            afloor = Line([abox.get_left()[0] + 0.25, FLOOR_Y, 0], [abox.get_right()[0] - 0.25, FLOOR_Y, 0],
                          stroke_color=FAINT, stroke_width=3)
            plant = make_plant(4.75, FLOOR_Y)
            adust = VGroup(*[Dot([x, FLOOR_Y + 0.07, 0], radius=0.065, color=GRAY) for x in (5.45, 5.75, 6.0)])
            amber = VGroup(abox, alabel, afloor, plant, adust)
            self.play(FadeIn(amber, shift=LEFT * 0.6), run_time=1.0)

            target_x = plant.pot.get_left()[0] - 0.75
            self.play(FadeOut(goal), FadeOut(goal_line), run_time=0.5)
            self.play(robot.animate.shift(RIGHT * (target_x - robot.body.get_x())), run_time=1.8)

            start = plant.soil.get_center()
            grains = VGroup(*[Dot(start + RIGHT * (i % 3 - 1) * 0.12, radius=0.05, color=BROWN) for i in range(7)])
            paths = []
            for g in grains:
                mouth = robot.bag.get_top() + DOWN * 0.08
                arc = ArcBetweenPoints(g.get_center(), mouth, angle=PI / 3)
                paths.append(MoveAlongPath(g, arc))
            self.add(grains)
            self.play(LaggedStart(*paths, lag_ratio=0.18), level.animate.set_value(0.95),
                      robot.bag.animate.scale(1.18, about_edge=DOWN),
                      plant.soil.animate.stretch_to_fit_height(0.03).align_to(plant.soil, DOWN),
                      run_time=2.0)
            self.remove(*grains)
            self.play(Indicate(robot.diamond, scale_factor=1.6, color=MAGENTA), run_time=1.0)
            self.wait(1.5)

            self.play(FadeOut(amber),
                      robot.animate.shift(RIGHT * (gbox.get_x() - robot.body.get_x())), run_time=1.2)

        # ---------------------------------------------------------------- b04
        with self.beat("s01b04") as b:
            new_tag = Tag("threat_model")
            self.remove(tag)
            self.add(new_tag)
            tag = new_tag

            small = RoundedRectangle(corner_radius=0.16, width=8.6, height=2.7, stroke_color=GREEN_ROLE,
                                     stroke_width=3, fill_color=PANEL, fill_opacity=0.6).move_to([0, -1.7, 0])
            floor_y2 = -2.75
            small_floor = Line([-4.05, floor_y2, 0], [4.05, floor_y2, 0], stroke_color=FAINT, stroke_width=3)
            glabel_target = corner_label("Training", small, GREEN_ROLE)
            hypo_target = make_hypothetical(small)
            robot_shift = np.array([0 - robot.body.get_x(), floor_y2 - robot.wheels.get_bottom()[1], 0])
            self.play(Transform(gbox, small), Transform(gfloor, small_floor),
                      glabel.animate.move_to(glabel_target), hypo.animate.move_to(hypo_target),
                      robot.animate.shift(robot_shift), run_time=1.4)

            funnel2 = make_funnel(width=2.6, height=1.15, spout=0.35).move_to([0, 1.25, 0])
            self.play(FadeIn(funnel2, shift=DOWN * 0.3), run_time=0.8)
            advanced = T("Advanced systems", size=30, color=SOFT).next_to(funnel2, UP, buff=0.22)
            self.play(FadeIn(advanced), run_time=0.6)
            self.wait(1.4)

            spout = funnel2.get_bottom()
            a_start = spout + RIGHT * 0.12 + DOWN * 0.12
            a_end = robot.brush.get_right() + RIGHT * 0.12 + UP * 0.12
            behaviour = Arrow(a_start, a_end, buff=0, stroke_width=3, color=OFFWHITE, tip_length=0.2,
                              max_tip_length_to_length_ratio=0.2)
            sel = T("Selects by behaviour", size=30, color=INK).move_to([2.75, 0.1, 0])
            self.play(GrowArrow(behaviour), run_time=1.0)
            self.play(FadeIn(sel), run_time=0.6)
            self.play(Indicate(VGroup(robot.wheels, robot.brush), scale_factor=1.15, color=OFFWHITE),
                      run_time=0.8)
            self.wait(1.2)

            d_start = spout + LEFT * 0.12 + DOWN * 0.12
            d_dir = robot.diamond.get_center() - d_start
            d_end = d_start + d_dir * 0.38
            goal_arrow = DashedLine(d_start, d_end, dash_length=0.12, stroke_width=3, color=OFFWHITE)
            cross = VGroup(
                Line(UL * 0.13, DR * 0.13, stroke_width=4, color=GRAY),
                Line(UR * 0.13, DL * 0.13, stroke_width=4, color=GRAY),
            ).move_to(d_end + d_dir / np.linalg.norm(d_dir) * 0.2)
            not_spec = T("Learned goal not specified", size=30, color=INK).move_to([-3.05, 0.1, 0])
            self.play(Create(goal_arrow), run_time=1.0)
            self.play(Create(cross), FadeIn(not_spec), run_time=0.7)
            self.play(Indicate(robot.diamond, scale_factor=1.6, color=MAGENTA), run_time=0.8)
            self.wait(2.2)
            fill.clear_updaters()
            self.play(FadeOut(VGroup(gbox, gfloor, glabel, hypo, robot, fill, funnel2, advanced, behaviour, sel,
                                     goal_arrow, cross, not_spec)), run_time=1.0)

        # ---------------------------------------------------------------- b05
        with self.beat("s01b05") as b:
            new_tag = Tag("limitation")
            self.remove(tag)
            self.add(new_tag)
            tag = new_tag
            source = Source(self.paper["short"])
            self.play(FadeIn(source), run_time=0.8)

            centre = np.array([0, 0.55, 0])
            model = Circle(radius=1.4, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.18)
            model.move_to(centre)
            self.play(GrowFromCenter(model), run_time=1.0)

            root = centre + LEFT * 0.85
            mids = [centre + np.array([-0.1, dy, 0]) for dy in (0.55, 0, -0.55)]
            tips = []
            for m in mids:
                for dy in (0.2, -0.2):
                    tips.append(m + np.array([0.75, dy * 1.1, 0]))
            root_dot = Dot(root, radius=0.07, color=WHITE)
            level1 = VGroup(*[Line(root, m, stroke_width=2.5, color=WHITE) for m in mids])
            level2 = VGroup(*[Line(mids[i // 2], tips[i], stroke_width=2, color=WHITE) for i in range(6)])
            self.play(FadeIn(root_dot), run_time=0.4)
            self.play(LaggedStart(*[Create(l) for l in level1], lag_ratio=0.25), run_time=1.0)
            self.play(LaggedStart(*[Create(l) for l in level2], lag_ratio=0.15), run_time=1.2)
            chosen_tip = tips[0]
            level2[0].set_stroke(width=3.5)
            mdiamond = Square(side_length=0.22, stroke_width=0, fill_color=MAGENTA, fill_opacity=1).rotate(PI / 4)
            mdiamond.move_to(chosen_tip + RIGHT * 0.12)
            self.play(GrowFromCenter(mdiamond), run_time=0.6)
            mesa = VGroup(model, root_dot, level1, level2, mdiamond)
            self.wait(0.8)

            note = T("Conceptual analysis, no experiments", size=30, color=SOFT)
            pill = RoundedRectangle(corner_radius=0.24, width=note.width + 0.5, height=note.height + 0.34,
                                    stroke_color=GRAY, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
            note_group = VGroup(pill, note)
            note.move_to(pill)
            note_group.move_to([0, -1.75, 0])
            self.play(FadeIn(note_group, shift=UP * 0.15), run_time=0.8)

        # ---------------------------------------------------------------- b06
        with self.beat("s01b06") as b:
            new_tag = Tag("author_interpretation")
            self.remove(tag)
            self.add(new_tag)
            tag = new_tag

            when = T("When?", size=34, color=INK, weight=MEDIUM).move_to([-3.6, 0.55, 0])
            when_arrow = Arrow(when.get_right() + RIGHT * 0.15, root + LEFT * 0.12, buff=0, stroke_width=3,
                               color=OFFWHITE, tip_length=0.2, max_tip_length_to_length_ratio=0.25)
            what = T("Pursuing what?", size=34, color=INK, weight=MEDIUM).move_to([4.1, 1.3, 0])
            what_arrow = Arrow(what.get_left() + LEFT * 0.15, mdiamond.get_right() + RIGHT * 0.12, buff=0,
                               stroke_width=3, color=OFFWHITE, tip_length=0.2, max_tip_length_to_length_ratio=0.25)
            self.play(FadeIn(when), GrowArrow(when_arrow), run_time=1.0)
            self.play(Indicate(VGroup(root_dot, level1, level2), scale_factor=1.05, color=OFFWHITE), run_time=0.8)
            self.play(FadeIn(what), GrowArrow(what_arrow), run_time=1.0)
            self.play(Indicate(mdiamond, scale_factor=1.5, color=MAGENTA), run_time=0.8)
