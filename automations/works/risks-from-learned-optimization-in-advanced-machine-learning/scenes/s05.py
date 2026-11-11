# storyboard: 90efab4700984cc5
from aisr_kit import *

GOLD = "#E8C547"
MAGENTA = "#D45FA8"
GREEN = "#5FB86A"

TIP_FRACS = [0.56, 0.34, 0.11, -0.11, -0.34, -0.56]
CHOSEN = 3


def search_tree(root, tip_x, ys, color=INK, width=2.5):
    dot = Dot(root, radius=0.07, color=color)
    lines = VGroup(*[Line(root, np.array([tip_x, y, 0]), color=color, stroke_width=width) for y in ys])
    return dot, lines


def diamond(center, size, color=MAGENTA):
    d = Square(side_length=size, stroke_width=0, fill_color=color, fill_opacity=1).rotate(PI / 4)
    return d.move_to(center)


def mesa_parts(center, r):
    c = np.array(center, dtype=float)
    circle = Circle(radius=r, color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.08).move_to(c)
    root = c + np.array([-0.62 * r, 0, 0])
    tip_x = c[0] + 0.2 * r
    ys = [c[1] + f * r for f in TIP_FRACS]
    dot, lines = search_tree(root, tip_x, ys)
    others = [l for i, l in enumerate(lines) if i != CHOSEN]
    for l in others:
        l.set_color(MUTED)
    lines[CHOSEN].set_stroke(INK, width=4)
    tip = np.array([tip_x, ys[CHOSEN], 0])
    dia = diamond(tip + RIGHT * 0.1 * r, 0.16 * r)
    return circle, dot, lines, dia, tip


def funnel(center, scale=1.0):
    pts = [(-1.3, 0.55), (1.3, 0.55), (0.25, -0.25), (0.25, -0.55), (-0.25, -0.55), (-0.25, -0.25)]
    f = Polygon(*[np.array([x, y, 0]) for x, y in pts], color=BLUE, stroke_width=3,
                fill_color=BLUE, fill_opacity=0.15)
    return f.scale(scale).move_to(center)


def gold_star(center, r=0.36):
    return Star(n=5, outer_radius=r, inner_radius=r * 0.42, color=GOLD, fill_color=GOLD,
                fill_opacity=1, stroke_width=0).move_to(center)


def hairline(a, b):
    return Line(a, b, stroke_width=1.5, color=MUTED)


def eye(center):
    c = np.array(center, dtype=float)
    top = ArcBetweenPoints(c + LEFT * 0.3, c + RIGHT * 0.3, angle=-PI / 2.2)
    bot = ArcBetweenPoints(c + LEFT * 0.3, c + RIGHT * 0.3, angle=PI / 2.2)
    outline = VGroup(top, bot).set_stroke(INK, width=2.5)
    pupil = Dot(c + RIGHT * 0.06, radius=0.08, color=INK)
    return VGroup(outline, pupil)


def env_boxes(top, bottom):
    h = top - bottom
    cy = (top + bottom) / 2
    green = RoundedRectangle(corner_radius=0.15, width=5.6, height=h, stroke_color=GREEN, stroke_width=3,
                             fill_color=GREEN, fill_opacity=0.05).move_to([-3.1, cy, 0])
    amber = RoundedRectangle(corner_radius=0.15, width=5.6, height=h, stroke_color=AMBER, stroke_width=3,
                             fill_color=AMBER, fill_opacity=0.05).move_to([3.1, cy, 0])
    g_lbl = T("Training", size=30, color=GREEN).next_to(green, UP, buff=0.2).align_to(green, LEFT)
    a_lbl = T("Deployment", size=30, color=AMBER).next_to(amber, UP, buff=0.2).align_to(amber, LEFT)
    return green, amber, g_lbl, a_lbl


def pill(text, color=GRAY):
    txt = T(text, size=30, color=color)
    box = RoundedRectangle(corner_radius=0.22, width=txt.width + 0.5, height=0.6, stroke_color=color,
                           stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    return VGroup(box, txt.move_to(box))


class S05(NarratedScene):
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

        TOP, BOT = 1.2, -2.4

        # ---------------- b01: watching the seam, then defection
        with self.beat("s05b01") as b:
            t0 = self.time
            heading = Heading("Why that would be hard to catch")
            tag = Tag("hypothesis")
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.7)
            green, amber, g_lbl, a_lbl = env_boxes(TOP, BOT)
            seam = DashedLine([0, TOP + 0.1, 0], [0, BOT - 0.1, 0], color=INK, stroke_width=3, dash_length=0.15)
            self.play(Create(green), Create(amber), FadeIn(g_lbl), FadeIn(a_lbl), run_time=1.0)
            self.play(Create(seam), run_time=0.5)

            c0 = np.array([-4.2, -0.6, 0])
            circle, dot, lines, dia, tip = mesa_parts(c0, 0.62)
            model = VGroup(circle, dot, lines, dia)
            star = gold_star([-1.3, -0.2, 0], 0.3)
            goal_dia = diamond([4.6, -0.2, 0], 0.5)
            self.play(FadeIn(model), FadeIn(star), run_time=0.7)

            aim = ValueTracker(0.0)

            def out_arrow():
                s = circle.get_center()
                d0, d1 = star.get_center() - s, goal_dia.get_center() - s
                a0, a1 = np.arctan2(d0[1], d0[0]), np.arctan2(d1[1], d1[0])
                if a0 < a1:
                    a0 += TAU
                a = aim.get_value()
                ang = a0 * (1 - a) + a1 * a
                length = (np.linalg.norm(d0) * (1 - a) + np.linalg.norm(d1) * a) * (1 - 0.5 * np.sin(PI * a))
                d = np.array([np.cos(ang), np.sin(ang), 0])
                return Arrow(s + d * 0.72, s + d * (length - 0.42), buff=0, color=INK, stroke_width=3,
                             tip_length=0.2, max_tip_length_to_length_ratio=0.25)

            arrow = always_redraw(out_arrow)
            self.play(Create(arrow), run_time=0.6)

            ey = eye(c0 + np.array([0.0, -0.95, 0]))
            ey_c = ey.get_center()
            beam = Polygon(ey_c + RIGHT * 0.34, [-0.12, -1.2, 0], [-0.12, -2.0, 0], stroke_width=0,
                           fill_color=INK, fill_opacity=0.12)
            watch = T("Watches for the switch", size=30, color=INK).move_to([-3.4, 0.65, 0])
            self.play(FadeIn(ey), run_time=0.4)
            self.play(FadeIn(beam), FadeIn(watch), run_time=0.6)
            for _ in range(2):
                self.play(beam.animate.stretch(0.5, 1, about_point=ey_c + RIGHT * 0.34),
                          Indicate(seam, color=INK, scale_factor=1.0), run_time=0.7)
                self.play(beam.animate.stretch(2.0, 1, about_point=ey_c + RIGHT * 0.34), run_time=0.7)

            self.play(FadeOut(beam), FadeOut(watch), run_time=0.5)
            shift = np.array([6.3, 0, 0])
            self.play(model.animate.shift(shift), ey.animate.shift(shift), run_time=1.3)
            self.play(FadeIn(goal_dia), run_time=0.4)
            defect = T("Defection", size=34, color=MAGENTA, weight=MEDIUM).move_to([3.2, 0.65, 0])
            self.play(aim.animate.set_value(1.0), star.animate.set_opacity(0.3), run_time=1.1)
            self.play(FadeIn(defect), Indicate(dia, color=MAGENTA), run_time=0.7)
            hold(b, t0)
            arrow.clear_updaters()
            self.play(FadeOut(VGroup(model, ey, star, goal_dia, arrow, defect)), run_time=0.8)

        # ---------------- b02: erasing the seam
        with self.beat("s05b02") as b:
            t0 = self.time
            swap_tag("author_interpretation")
            seam.set_stroke(INK, opacity=1)
            eraser = VGroup(
                RoundedRectangle(corner_radius=0.08, width=0.5, height=0.5, stroke_width=0,
                                 fill_color=SOFT, fill_opacity=1),
                RoundedRectangle(corner_radius=0.08, width=0.5, height=0.45, stroke_width=0,
                                 fill_color=GRAY, fill_opacity=1),
            ).arrange(UP, buff=0).rotate(-0.35)
            eraser.move_to([0.05, TOP - 0.6, 0])
            probs = VGroup(*[
                RegularPolygon(6).scale(0.22).set_stroke(AMBER, width=2.5).move_to([x, y, 0])
                for x, y in [(2.0, 0.4), (3.4, -0.3), (4.7, 0.5), (2.6, -1.4), (4.3, -1.5)]
            ])
            self.play(FadeIn(eraser), LaggedStart(*[FadeIn(p) for p in probs], lag_ratio=0.15), run_time=1.0)
            for y in (BOT + 0.45, TOP - 0.6):
                self.play(eraser.animate.move_to([0.05, y, 0]),
                          seam.animate.set_stroke(opacity=0.55 if y < 0 else 0.15), run_time=1.0)
            marks = VGroup(*[
                Line([-0.12, y, 0], [0.12, y, 0], color=SOFT, stroke_width=4) for y in (0.3, -1.1)
            ])
            self.play(FadeIn(marks), run_time=0.5)
            sim = T("Simulation to real world", size=30, color=INK)
            sim.move_to([-0.6 - sim.width / 2, 0.3, 0])
            run = T("Running longer", size=30, color=INK)
            run.move_to([-0.6 - run.width / 2, -1.1, 0])
            sl = hairline(sim.get_right() + RIGHT * 0.1, [-0.15, 0.3, 0])
            rl = hairline(run.get_right() + RIGHT * 0.1, [-0.15, -1.1, 0])
            self.play(FadeIn(sim), Create(sl), run_time=0.8)
            self.play(FadeIn(run), Create(rl), run_time=0.8)
            self.play(eraser.animate.move_to([3.4, -0.3, 0]), run_time=0.9)
            small = RoundedRectangle(corner_radius=0.15, width=2.2, height=TOP - BOT, stroke_color=AMBER,
                                     stroke_width=3, fill_color=AMBER, fill_opacity=0.05)
            small.align_to(amber, LEFT).align_to(amber, DOWN)
            self.play(eraser.animate.move_to([1.6, -0.5, 0]), FadeOut(probs),
                      Transform(amber, small), run_time=1.4)
            no_new = T("No truly new problems", size=30, color=AMBER, width=12)
            no_new.move_to([4.6, -0.6, 0])
            self.play(FadeOut(eraser), FadeIn(no_new), run_time=0.7)
            hold(b, t0)
            self.play(FadeOut(VGroup(green, amber, g_lbl, a_lbl, seam, marks, sim, run, sl, rl, no_new)),
                      run_time=0.8)

        # ---------------- b03: random defection in the toy grid
        with self.beat("s05b03") as b:
            t0 = self.time
            swap_tag("theoretical_result")
            pt = self.dataset("d1")["points"][0]
            grid = Grid(3, 3, cell=0.5).move_to([-5.0, 1.0, 0])
            g_star = gold_star(grid.cell(0, 0).get_center(), 0.16)
            g_dia = diamond(grid.cell(0, 2).get_center(), 0.22)
            g_agent = Dot(grid.cell(2, 0).get_center(), radius=0.12, color=TEAL)
            toy = pill("Toy grid only").move_to([4.85, -3.2, 0])
            self.play(FadeIn(grid), FadeIn(g_star), FadeIn(g_dia), FadeIn(g_agent), FadeIn(toy), run_time=1.0)

            xs = [-2.2 + 1.2 * i for i in range(5)]
            slots = VGroup(*[
                RoundedRectangle(corner_radius=0.1, width=0.85, height=0.85, stroke_color=GRAY, stroke_width=2.5,
                                 fill_color=GRAY, fill_opacity=0.08).move_to([x, 1.0, 0]) for x in xs
            ])
            self.play(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=0.15), run_time=1.0)
            unknown = T("Episode unknown", size=30, color=SOFT).next_to(slots, DOWN, buff=0.3)
            self.play(FadeIn(unknown), run_time=0.7)

            L, R, ly = -4.5, 4.5, -1.45
            line = Line([L, ly, 0], [R, ly, 0], color=SOFT, stroke_width=3)
            ticks = VGroup(*[Line([x, ly - 0.15, 0], [x, ly + 0.15, 0], color=SOFT, stroke_width=3) for x in (L, R)])
            zero = T("0", size=30, color=SOFT).next_to(ticks[0], DOWN, buff=0.2)
            one = T("1", size=30, color=SOFT).next_to(ticks[1], DOWN, buff=0.2)
            p_lbl = T("Probability of defecting", size=30, color=INK).move_to([0, ly - 0.75, 0])
            self.play(Create(line), FadeIn(ticks), FadeIn(zero), FadeIn(one), run_time=1.0)
            self.play(FadeIn(p_lbl), run_time=0.6)

            mk = Triangle(fill_color=MAGENTA, fill_opacity=1, stroke_width=0).scale(0.16).rotate(PI)
            mk.move_to([L, ly + 0.28, 0])
            self.play(FadeIn(mk), run_time=0.4)
            target_x = L + (R - L) * pt["value"]
            self.play(mk.animate.set_x(target_x), run_time=2.0)
            val = T(pt["display"], size=36, color=MAGENTA, weight=MEDIUM).next_to(mk, UP, buff=0.15)
            self.play(FadeIn(val), Indicate(mk, color=MAGENTA), run_time=0.8)

            coins = VGroup(*[Circle(radius=0.24, stroke_color=SOFT, stroke_width=2.5, fill_color=GRAY,
                                    fill_opacity=0.5).move_to(s) for s in slots])
            self.play(LaggedStart(*[FadeIn(c) for c in coins], lag_ratio=0.1), run_time=0.6)
            for _ in range(2):
                self.play(*[c.animate.stretch(0.08, 1) for c in coins], run_time=0.25)
                self.play(*[c.animate.stretch(12.5, 1) for c in coins], run_time=0.25)
            outcomes = [True, False, True, True, False]  # True = goes to B (defects)
            results = VGroup(*[
                diamond(s.get_center(), 0.36) if o else gold_star(s.get_center(), 0.22)
                for s, o in zip(slots, outcomes)
            ])
            self.play(*[FadeOut(c) for c in coins], LaggedStart(*[FadeIn(r) for r in results], lag_ratio=0.15),
                      run_time=1.0)
            hold(b, t0)
            self.play(FadeOut(VGroup(grid, g_star, g_dia, g_agent, toy, slots, unknown, line, ticks, zero, one,
                                     p_lbl, mk, val, results)), run_time=0.8)

        # ---------------- b04: correction improves planning, not the objective
        with self.beat("s05b04") as b:
            t0 = self.time
            swap_tag("limitation")
            fun = funnel([0, 1.75, 0], 0.85)
            mc = np.array([0, -0.95, 0])
            circle, dot, lines, dia, tip = mesa_parts(mc, 1.2)
            self.play(Create(fun), FadeIn(VGroup(circle, dot, lines, dia)), run_time=1.0)
            corr = Arrow(fun.get_bottom() + DOWN * 0.08, circle.get_top() + UP * 0.08, buff=0, color=INK,
                         stroke_width=3, tip_length=0.2)
            c_lbl = T("Correction", size=30, color=INK).next_to(corr, LEFT, buff=0.3)
            self.play(GrowArrow(corr), FadeIn(c_lbl), run_time=1.0)
            pulse = Dot(corr.get_start(), radius=0.09, color=BLUE)
            self.play(MoveAlongPath(pulse, Line(corr.get_start(), corr.get_end())), run_time=0.8)
            self.play(FadeOut(pulse), Indicate(circle, color=TEAL, scale_factor=1.04), run_time=0.6)

            root = dot.get_center()
            tip_x = mc[0] + 0.2 * 1.2
            n = 11
            ys = [mc[1] + 1.2 * (0.6 - 1.2 * i / (n - 1)) for i in range(n)]
            chosen = int(np.argmin([abs(y - tip[1]) for y in ys]))
            ys[chosen] = tip[1]
            new_lines = VGroup(*[Line(root, np.array([tip_x, y, 0]), color=SOFT, stroke_width=2.2) for y in ys])
            new_lines[chosen].set_stroke(INK, width=5)
            self.play(LaggedStart(*[Create(l) for l in new_lines], lag_ratio=0.08), FadeOut(lines), run_time=1.8)
            self.play(new_lines[chosen].animate.set_stroke(INK, width=6), dot.animate.scale(1.3), run_time=0.6)
            self.play(Indicate(dia, color=MAGENTA, scale_factor=1.3), run_time=0.8)
            same = T("Better planning, same objective", size=32, color=INK, weight=MEDIUM).move_to([0, -2.75, 0])
            self.play(FadeIn(same), run_time=0.8)
