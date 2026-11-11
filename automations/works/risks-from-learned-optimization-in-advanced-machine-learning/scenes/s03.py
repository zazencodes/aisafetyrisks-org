# storyboard: 6252c1f2ac73533b
from aisr_kit import *

GOLD = "#E8C547"
MAGENTA = "#D45FA8"
GREEN_ROLE = "#8CC084"
OFFWHITE = "#DCD9D2"
RED = "#E0574F"

BOX_W, BOX_H, BOX_Y = 5.0, 4.0, -0.05
MAZE_W, MAZE_H, MAZE_Y = 3.4, 2.0, -0.35

TIP_FRACS = [0.56, 0.34, 0.11, -0.11, -0.34, -0.56]
CHOSEN = 3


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


def mesa(center, r):
    c = np.array(center, dtype=float)
    circle = Circle(radius=r, color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.08).move_to(c)
    root = c + np.array([-0.62 * r, 0, 0])
    tip_x = c[0] + 0.2 * r
    ys = [c[1] + f * r for f in TIP_FRACS]
    dot = Dot(root, radius=0.06, color=INK)
    lines = VGroup(*[Line(root, np.array([tip_x, y, 0]), color=MUTED, stroke_width=2) for y in ys])
    lines[CHOSEN].set_stroke(INK, width=3.5)
    dia = diamond(np.array([tip_x + 0.12 * r, ys[CHOSEN], 0]), 0.22 * r)
    return VGroup(circle, dot, lines, dia)


def make_box(x, color):
    return RoundedRectangle(corner_radius=0.16, width=BOX_W, height=BOX_H, stroke_color=color, stroke_width=3,
                            fill_color=PANEL, fill_opacity=0.6).move_to([x, BOX_Y, 0])


def corner_label(text, box, color):
    label = T(text, size=30, color=color, weight=MEDIUM)
    label.move_to(box.get_corner(UL) + RIGHT * (label.width / 2 + 0.3) + DOWN * (label.height / 2 + 0.25))
    return label


def hypothetical_pill(box):
    text = T("Hypothetical", size=26, color=SAND, weight=MEDIUM)
    pill = RoundedRectangle(corner_radius=0.2, width=text.width + 0.4, height=text.height + 0.26,
                            stroke_color=SAND, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    pill.move_to(text)
    group = VGroup(pill, text)
    group.move_to(box.get_corner(UR) + LEFT * group.width / 2 + UP * (group.height / 2 + 0.2))
    return group


def wall(c, a, b):
    return Line(c + np.array([a[0], a[1], 0]), c + np.array([b[0], b[1], 0]), color=MUTED, stroke_width=3)


def polyline(c, pts, color, width=3.5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [c + np.array([x, y, 0]) for x, y in pts])


def frame_rect(c):
    return Rectangle(width=MAZE_W, height=MAZE_H, stroke_color=MUTED, stroke_width=3).move_to(c)


def check_mark(center):
    return VMobject(stroke_color=TEAL, stroke_width=6).set_points_as_corners(
        [center + np.array(p) for p in ([-0.16, 0.0, 0], [-0.05, -0.13, 0], [0.18, 0.16, 0])])


def cross_mark(center):
    s = 0.14
    return VGroup(Line(center + np.array([-s, -s, 0]), center + np.array([s, s, 0])),
                  Line(center + np.array([-s, s, 0]), center + np.array([s, -s, 0]))).set_stroke(ROSE, width=6)


HEAD_PTS = [
    (1.2, -0.05), (1.15, 0.45), (0.85, 1.0), (0.25, 1.3), (-0.45, 1.25), (-1.0, 0.85),
    (-1.15, 0.25), (-0.95, -0.4), (-0.85, -1.15), (0.6, -1.25), (0.75, -0.95), (1.15, -0.85),
    (1.18, -0.5), (1.4, -0.35),
]


class S03(NarratedScene):
    def construct(self):
        tag = None

        def hold(b, t0, fade=0.8):
            left = b.duration - (self.time - t0) - fade - 0.1
            if left > 0:
                self.wait(left)

        def swap_tag(kind):
            nonlocal tag
            if tag is not None:
                self.remove(tag)
            tag = Tag(kind)
            self.add(tag)

        # ---------------- b01: outer and inner alignment
        with self.beat("s03b01") as b:
            t0 = self.time
            heading = Heading("Two gaps between goal and behaviour")
            tag = Tag("definition")
            source = Source(self.paper["short"])
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)
            ny = 0.6
            xs = [-4.4, 0.0, 4.4]
            shapes = [flag([xs[0], ny, 0]), gold_star([xs[1], ny, 0], 0.45), diamond([xs[2], ny, 0], 0.6)]
            names = [("Intended goal", OFFWHITE), ("Base objective", GOLD), ("Mesa-objective", MAGENTA)]
            labels = [T(n, size=30, color=col).move_to([x, ny - 0.95, 0]) for (n, col), x in zip(names, xs)]
            for s, l in zip(shapes, labels):
                self.play(FadeIn(s, scale=0.6), FadeIn(l), run_time=0.9)
            gaps = [Line([xs[0] + 0.7, ny, 0], [xs[1] - 0.7, ny, 0], color=FAINT, stroke_width=4),
                    Line([xs[1] + 0.7, ny, 0], [xs[2] - 0.7, ny, 0], color=FAINT, stroke_width=4)]
            spans = [Line([xs[0], 0, 0], [xs[1] - 0.2, 0, 0]), Line([xs[1] + 0.2, 0, 0], [xs[2], 0, 0])]
            braces = [Brace(s, DOWN, color=MUTED).move_to([s.get_center()[0], ny - 1.65, 0]) for s in spans]
            blabels = [T("Outer alignment", size=32, color=INK, weight=MEDIUM),
                       T("Inner alignment", size=32, color=INK, weight=MEDIUM)]
            for br, bl in zip(braces, blabels):
                bl.next_to(br, DOWN, buff=0.25)
            self.play(Create(gaps[0]), Create(gaps[1]), run_time=0.7)
            # first gap: outer alignment
            self.play(GrowFromCenter(braces[0]), FadeIn(blabels[0]), run_time=0.9)
            self.play(gaps[0].animate.set_stroke(OFFWHITE, width=7), run_time=0.5)
            self.play(gaps[0].animate.set_stroke(FAINT, width=4), run_time=0.5)
            self.play(gaps[0].animate.set_stroke(OFFWHITE, width=7), run_time=0.5)
            self.play(gaps[0].animate.set_stroke(FAINT, width=4), run_time=0.5)
            self.wait(max(0.0, 7.5 - (self.time - t0)))
            # second gap: inner alignment
            self.play(GrowFromCenter(braces[1]), FadeIn(blabels[1]), run_time=0.9)
            self.play(gaps[1].animate.set_stroke(MAGENTA, width=7), run_time=0.5)
            self.play(gaps[1].animate.set_stroke(FAINT, width=4), run_time=0.5)
            self.play(gaps[1].animate.set_stroke(MAGENTA, width=7), run_time=0.5)
            self.play(gaps[1].animate.set_stroke(FAINT, width=4), run_time=0.5)
            hold(b, t0)
            self.play(FadeOut(VGroup(*shapes, *labels, *gaps, *braces, *blabels)), run_time=0.8)

        # ---------------- b02: pseudo-alignment
        gbox = make_box(-3.4, GREEN_ROLE)
        abox = make_box(3.4, AMBER)
        glabel = corner_label("Training", gbox, GREEN_ROLE)
        alabel = corner_label("New situation", abox, AMBER)
        boxes = VGroup(gbox, abox, glabel, alabel)
        with self.beat("s03b02") as b:
            t0 = self.time
            swap_tag("definition")
            self.play(FadeIn(gbox), FadeIn(glabel), FadeIn(abox), FadeIn(alabel), run_time=1.0)
            gc = np.array([-3.4, -0.35, 0])
            ac = np.array([3.4, -0.35, 0])
            g_star, g_dia = gold_star(gc, 0.6), diamond(gc, 0.42)
            a_star, a_dia = gold_star(ac, 0.6), diamond(ac, 0.42)
            self.play(FadeIn(g_star, scale=0.6), FadeIn(a_star, scale=0.6), run_time=0.8)
            self.play(FadeIn(g_dia, scale=0.6), FadeIn(a_dia, scale=0.6), run_time=0.8)
            self.play(Indicate(g_dia, color=MAGENTA, scale_factor=1.2), run_time=0.8)
            self.play(a_star.animate.shift(LEFT * 1.1 + UP * 0.25), a_dia.animate.shift(RIGHT * 1.1 + DOWN * 0.35),
                      run_time=2.2)
            pseudo = T("Pseudo-aligned", size=34, color=INK, weight=MEDIUM).move_to([0, -2.6, 0])
            self.play(FadeIn(pseudo), run_time=0.7)
            hold(b, t0)
            self.play(FadeOut(VGroup(g_star, g_dia, a_star, a_dia, pseudo)), run_time=0.8)

        # ---------------- b03: the red-doors maze
        gm = np.array([-3.4, MAZE_Y, 0])
        am = np.array([3.4, MAZE_Y, 0])
        with self.beat("s03b03") as b:
            t0 = self.time
            swap_tag("hypothesis")
            # training maze: red door on the right wall
            g_maze = VGroup(frame_rect(gm), wall(gm, (-0.55, 1.0), (-0.55, -0.3)), wall(gm, (0.55, -1.0), (0.55, 0.3)))
            g_door = Rectangle(width=0.16, height=0.45, stroke_width=0, fill_color=RED, fill_opacity=1)
            g_door.move_to(gm + np.array([MAZE_W / 2, 0.65, 0]))
            g_pts = [(-1.3, 0.55), (-1.3, -0.65), (0.0, -0.65), (0.0, 0.65), (1.5, 0.65)]
            g_path = polyline(gm, g_pts, TEAL, width=3).set_stroke(opacity=0.55)
            g_agent = Dot(gm + np.array([-1.3, 0.55, 0]), radius=0.13, color=TEAL)
            self.play(Create(g_maze), FadeIn(g_door), run_time=1.0)
            self.play(FadeIn(g_agent, scale=0.5), run_time=0.4)
            self.play(Create(g_path), MoveAlongPath(g_agent, g_path.copy()), run_time=2.2, rate_func=linear)
            red_doors = T("Red doors", size=30, color=RED, weight=MEDIUM).move_to(gm + np.array([0, -1.35, 0]))
            self.play(FadeIn(red_doors), Indicate(g_door, color=RED, scale_factor=1.3), run_time=0.8)
            # new maze: blue door on the left wall, red block at top right
            a_maze = VGroup(frame_rect(am), wall(am, (-0.7, -0.1), (0.7, -0.1)), wall(am, (0.0, -0.1), (0.0, 1.0)))
            a_door = Rectangle(width=0.16, height=0.45, stroke_width=0, fill_color=BLUE, fill_opacity=1)
            a_door.move_to(am + np.array([-MAZE_W / 2, 0.55, 0]))
            a_block = Square(side_length=0.36, stroke_width=0, fill_color=RED, fill_opacity=1)
            a_block.move_to(am + np.array([1.1, 0.62, 0]))
            a_agent = Dot(am + np.array([0.0, -0.6, 0]), radius=0.13, color=TEAL)
            hyp = hypothetical_pill(abox)
            self.play(Create(a_maze), FadeIn(a_door), FadeIn(a_block), FadeIn(hyp), run_time=1.1)
            self.play(FadeIn(a_agent, scale=0.5), run_time=0.4)
            blue_base = polyline(am, [(0.0, -0.6), (-1.1, -0.6), (-1.1, 0.55), (-1.5, 0.55)], BLUE)
            red_base = polyline(am, [(0.0, -0.6), (1.1, -0.6), (1.1, 0.22)], RED)
            blue_path = DashedVMobject(blue_base, num_dashes=14)
            red_path = DashedVMobject(red_base, num_dashes=12)
            robust = T("Robust", size=30, color=BLUE, weight=MEDIUM).move_to(am + np.array([-1.0, -1.35, 0]))
            pseudo = T("Pseudo", size=30, color=RED, weight=MEDIUM).move_to(am + np.array([1.0, -1.35, 0]))
            self.play(Create(blue_path), run_time=1.0)
            self.play(FadeIn(robust), run_time=0.5)
            self.play(Create(red_path), run_time=1.0)
            self.play(FadeIn(pseudo), run_time=0.5)

        # ---------------- b04: capabilities generalize, objective does not
        with self.beat("s03b04") as b:
            t0 = self.time
            swap_tag("threat_model")
            self.play(blue_path.animate.set_stroke(opacity=0.3), robust.animate.set_opacity(0.4), run_time=0.6)
            self.play(MoveAlongPath(a_agent, red_base.copy()), run_time=3.0, rate_func=smooth)
            self.play(Indicate(a_block, color=RED, scale_factor=1.25), run_time=0.7)
            cap = T("Capability carries over", size=30, color=INK)
            obj = T("Objective does not", size=30, color=INK)
            cap.next_to(abox, DOWN, buff=0.35).align_to(abox, LEFT).shift(RIGHT * 0.75)
            obj.next_to(cap, DOWN, buff=0.3).align_to(cap, LEFT)
            tick = check_mark(cap.get_left() + LEFT * 0.4)
            cross = cross_mark(obj.get_left() + LEFT * 0.4)
            self.play(FadeIn(cap), Create(tick), run_time=0.9)
            self.play(FadeIn(obj), Create(cross), run_time=0.9)
            hold(b, t0)
            self.play(FadeOut(VGroup(boxes, g_maze, g_door, g_path, g_agent, red_doors, a_maze, a_door, a_block,
                                     a_agent, hyp, blue_path, red_path, robust, pseudo, cap, obj, tick, cross)),
                      run_time=0.8)

        # ---------------- b05: button and lamp
        with self.beat("s03b05") as b:
            t0 = self.time
            swap_tag("author_interpretation")
            bc = np.array([-1.8, 1.2, 0])
            btn_base = Rectangle(width=0.9, height=0.25, stroke_color=GRAY, stroke_width=3,
                                 fill_color=GRAY, fill_opacity=0.3).move_to(bc)
            btn_cap = RoundedRectangle(corner_radius=0.08, width=0.5, height=0.2, stroke_width=0,
                                       fill_color=ROSE, fill_opacity=1).next_to(btn_base, UP, buff=0)
            lc = np.array([1.8, 1.8, 0])
            bulb = Circle(radius=0.36, stroke_color=SOFT, stroke_width=3, fill_color=GOLD,
                          fill_opacity=0).move_to(lc)
            l_base = Rectangle(width=0.3, height=0.22, stroke_color=SOFT, stroke_width=3).next_to(bulb, DOWN, buff=0)
            glow = Circle(radius=0.62, stroke_width=0, fill_color=GOLD, fill_opacity=0).move_to(lc)
            wire = Line(btn_base.get_right(), [l_base.get_left()[0], btn_base.get_right()[1], 0],
                        color=MUTED, stroke_width=2.5)
            wire_up = Line(wire.get_end(), l_base.get_left(), color=MUTED, stroke_width=2.5)
            self.play(FadeIn(btn_base), FadeIn(btn_cap), run_time=0.6)
            self.play(Create(wire), Create(wire_up), FadeIn(bulb), FadeIn(l_base), FadeIn(glow), run_time=1.0)
            m_left = mesa([-3.2, -0.9, 0], 0.7)
            m_right = mesa([3.2, -0.9, 0], 0.7)
            self.play(FadeIn(m_left), FadeIn(m_right), run_time=0.9)
            press_at = btn_base.get_bottom()
            arm_l = Line(m_left[0].get_top() + DOWN * 0.05 + RIGHT * 0.15, press_at + LEFT * 0.2,
                         color=FAINT, stroke_width=2.5)
            arm_r = Line(m_right[0].get_left() + UP * 0.35 + RIGHT * 0.1, press_at + RIGHT * 0.2,
                         color=FAINT, stroke_width=2.5)
            self.play(Create(arm_l), Create(arm_r), run_time=0.6)

            def press():
                self.play(arm_l.animate.set_stroke(OFFWHITE, width=4), arm_r.animate.set_stroke(OFFWHITE, width=4),
                          btn_cap.animate.shift(DOWN * 0.1), run_time=0.35)
                self.play(bulb.animate.set_fill(opacity=0.9), glow.animate.set_fill(opacity=0.3), run_time=0.3)
                self.play(arm_l.animate.set_stroke(FAINT, width=2.5), arm_r.animate.set_stroke(FAINT, width=2.5),
                          btn_cap.animate.shift(UP * 0.1), bulb.animate.set_fill(opacity=0),
                          glow.animate.set_fill(opacity=0), run_time=0.55)

            for _ in range(3):
                press()
            self.wait(max(0.0, 10.0 - (self.time - t0)))
            presses = T("Presses", size=32, color=MAGENTA, weight=MEDIUM).next_to(m_left, DOWN, buff=0.3)
            light = T("Light", size=32, color=MAGENTA, weight=MEDIUM).next_to(m_right, DOWN, buff=0.3)
            self.play(FadeIn(presses), Indicate(m_left[3], color=MAGENTA, scale_factor=1.4), run_time=0.7)
            self.play(FadeIn(light), Indicate(m_right[3], color=MAGENTA, scale_factor=1.4), run_time=0.7)
            eq = VGroup(Line(LEFT * 0.35, RIGHT * 0.35), Line(LEFT * 0.35, RIGHT * 0.35).shift(DOWN * 0.22))
            eq.set_stroke(INK, width=5).move_to([0, -0.9, 0])
            same = T("Same behaviour in training", size=30, color=INK).move_to([0, -2.75, 0])
            self.play(Create(eq), FadeIn(same), run_time=0.8)
            press()
            hold(b, t0)
            self.play(FadeOut(VGroup(btn_base, btn_cap, bulb, l_base, glow, wire, wire_up, m_left, m_right,
                                     arm_l, arm_r, presses, light, eq, same)), run_time=0.8)

        # ---------------- b06: simple proxies, humans
        with self.beat("s03b06") as b:
            t0 = self.time
            swap_tag("hypothesis")
            pivot = np.array([-3.2, -0.3, 0])
            post = Line(pivot + DOWN * 1.9, pivot, color=MUTED, stroke_width=4)
            foot = Line(pivot + DOWN * 1.9 + LEFT * 0.6, pivot + DOWN * 1.9 + RIGHT * 0.6, color=MUTED,
                        stroke_width=4)
            beam = Line(pivot + LEFT * 2.1, pivot + RIGHT * 2.1, color=SOFT, stroke_width=4)

            def pan(end):
                string = Line(end, end + DOWN * 0.8, color=MUTED, stroke_width=2)
                dish = Arc(radius=0.7, start_angle=PI + 0.6, angle=PI - 1.2, color=SOFT, stroke_width=3)
                dish.move_to(end + DOWN * 0.95)
                return VGroup(string, dish)

            l_end, r_end = beam.get_start(), beam.get_end()
            pan_l, pan_r = pan(l_end), pan(r_end)
            self.play(Create(post), Create(foot), Create(beam), FadeIn(pan_l), FadeIn(pan_r), run_time=1.1)

            def food(c, r=0.16):
                return Circle(radius=r, stroke_width=0, fill_color=AMBER, fill_opacity=1).move_to(c)

            def pain(c, s=0.36):
                return Triangle(stroke_width=0, fill_color=ROSE, fill_opacity=1).scale(s / 2).move_to(c)

            def genes(c, w=1.5):
                pts = [np.array([-w / 2 + w * t, 0.14 * np.sin(t * 7 * PI) + 0.1 * np.sin(t * 17 * PI), 0])
                       for t in np.linspace(0, 1, 60)]
                return VMobject(stroke_color=VIOLET, stroke_width=3).set_points_smoothly(pts).move_to(c)

            lp = l_end + DOWN * 0.85
            rp = r_end + DOWN * 0.85
            simple = VGroup(food(lp + LEFT * 0.22), pain(lp + RIGHT * 0.22 + UP * 0.02))
            complex_ = genes(rp + UP * 0.08, 1.2)
            self.play(FadeIn(simple, scale=0.5), Create(complex_), run_time=1.3)
            angle = 0.22
            new_l = pivot + rotate_vector(l_end - pivot, angle)
            new_r = pivot + rotate_vector(r_end - pivot, angle)
            self.play(Rotate(beam, angle, about_point=pivot),
                      VGroup(pan_l, simple).animate.shift(new_l - l_end),
                      VGroup(pan_r, complex_).animate.shift(new_r - r_end), run_time=1.6)
            self.wait(max(0.0, 6.0 - (self.time - t0)))
            hc = np.array([3.6, -0.15, 0])
            head = VMobject(color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.08)
            head.set_points_smoothly([hc + 1.35 * np.array([x, y, 0]) for x, y in HEAD_PTS + [HEAD_PTS[0]]])
            self.play(Create(head), run_time=1.2)
            f_icon = food(hc + np.array([-0.75, 0.85, 0]), 0.2)
            p_icon = pain(hc + np.array([-0.75, 0.15, 0]), 0.44)
            f_lbl = T("Food", size=30, color=INK).next_to(f_icon, RIGHT, buff=0.3)
            p_lbl = T("Pain", size=30, color=INK).next_to(p_icon, RIGHT, buff=0.3)
            self.play(FadeIn(f_icon, scale=0.5), FadeIn(f_lbl), run_time=0.8)
            self.play(FadeIn(p_icon, scale=0.5), FadeIn(p_lbl), run_time=0.8)
            g_icon = genes(hc + np.array([0.0, -0.75, 0]), 1.9)
            g_lbl = T("Spreading genes", size=30, color=SOFT).next_to(head, DOWN, buff=0.3)
            g_line = Line(g_lbl.get_top() + UP * 0.06, g_icon.get_bottom() + DOWN * 0.08, color=MUTED,
                          stroke_width=1.5)
            self.play(Create(g_icon), FadeIn(g_lbl), Create(g_line), run_time=1.0)
            self.play(Indicate(VGroup(f_icon, p_icon), scale_factor=1.2), run_time=0.8)
