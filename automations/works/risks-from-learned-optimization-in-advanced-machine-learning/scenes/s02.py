# storyboard: d6960188a4e5e737
from aisr_kit import *

GOLD = "#E8C547"
MAGENTA = "#D45FA8"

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
    tip = np.array([tip_x, ys[CHOSEN], 0])
    dia = diamond(tip + RIGHT * 0.1 * r, 0.16 * r)
    return circle, dot, lines, dia, tip


def funnel(center, scale=1.0):
    pts = [(-1.3, 0.55), (1.3, 0.55), (0.25, -0.25), (0.25, -0.55), (-0.25, -0.55), (-0.25, -0.25)]
    f = Polygon(*[np.array([x, y, 0]) for x, y in pts], color=BLUE, stroke_width=3,
                fill_color=BLUE, fill_opacity=0.15)
    return f.scale(scale).move_to(center)


def gold_star(center):
    return Star(n=5, outer_radius=0.36, inner_radius=0.15, color=GOLD, fill_color=GOLD,
                fill_opacity=1, stroke_width=0).move_to(center)


def maze_box(center, i):
    h = 0.45
    box = Square(side_length=2 * h, stroke_color=GRAY, stroke_width=2.5, fill_opacity=0).move_to(center)
    variants = [
        (0.2, -0.25, True, 0.15), (-0.2, 0.25, False, -0.2), (0.0, 0.2, True, -0.25),
        (0.25, 0.0, False, 0.25), (-0.25, -0.1, True, 0.25), (0.1, -0.25, False, -0.05),
    ]
    y_in, y_out, wall_top, g = variants[i]
    c = np.array(center)
    if wall_top:
        wall = Line(c + np.array([0, h, 0]), c + np.array([0, g - 0.12, 0]), color=MUTED, stroke_width=2.5)
        gap = (g - 0.12 - h) / 2
    else:
        wall = Line(c + np.array([0, -h, 0]), c + np.array([0, g + 0.12, 0]), color=MUTED, stroke_width=2.5)
        gap = (g + 0.12 + h) / 2
    path_pts = [(-h, y_in), (-0.22, y_in), (-0.22, gap), (0.22, gap), (0.22, y_out), (h, y_out)]
    path = VMobject(color=TEAL, stroke_width=3.5).set_points_as_corners(
        [c + np.array([x, y, 0]) for x, y in path_pts])
    return VGroup(box, wall), path


def hairline(a, b):
    return Line(a, b, stroke_width=1.5, color=MUTED)


class S02(NarratedScene):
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

        # ---------------- b01: definition of an optimizer
        with self.beat("s02b01") as b:
            t0 = self.time
            heading = Heading("What makes a model an optimizer")
            tag = Tag("definition")
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.8)
            c0 = np.array([0, -0.45, 0])
            circle, dot, lines, dia, tip = mesa_parts(c0, 1.6)
            title = T("Optimizer", size=34, color=TEAL, weight=MEDIUM).next_to(circle, UP, buff=0.3)
            self.play(Create(circle), FadeIn(title), run_time=1.0)
            self.play(FadeIn(dot), LaggedStart(*[Create(l) for l in lines], lag_ratio=0.15), run_time=1.6)
            searches = T("Searches", size=30, color=INK).move_to(c0 + LEFT * 3.6 + UP * 0.6)
            s_line = hairline(searches.get_right() + RIGHT * 0.12, dot.get_center() + LEFT * 0.15)
            self.play(FadeIn(searches), Create(s_line), run_time=0.7)
            scores = [0.35, 0.55, 0.25, 0.95, 0.45, 0.3]
            bars = VGroup()
            for l, s in zip(lines, scores):
                end = l.get_end()
                bar = Rectangle(width=0.65 * s, height=0.13, stroke_width=0, fill_color=MUTED, fill_opacity=1)
                bar.move_to(end + RIGHT * (0.38 + bar.width / 2))
                bars.add(bar)
            self.play(LaggedStart(*[GrowFromEdge(bar, LEFT) for bar in bars], lag_ratio=0.15), run_time=1.6)
            others = [l for i, l in enumerate(lines) if i != CHOSEN]
            self.play(*[l.animate.set_color(FAINT) for l in others],
                      lines[CHOSEN].animate.set_stroke(INK, width=5),
                      bars[CHOSEN].animate.set_fill(TEAL),
                      *[bars[i].animate.set_fill(FAINT) for i in range(6) if i != CHOSEN], run_time=0.9)
            self.play(GrowFromCenter(dia), run_time=0.6)
            obj = T("Objective inside", size=30, color=MAGENTA).move_to(c0 + RIGHT * 4.1 + DOWN * 1.2)
            o_line = hairline(obj.get_left() + LEFT * 0.12, dia.get_center() + RIGHT * 0.15 + DOWN * 0.05)
            self.play(FadeIn(obj), Create(o_line), run_time=0.7)
            hold(b, t0)
            self.play(FadeOut(VGroup(circle, dot, lines, dia, bars, title, searches, s_line, obj, o_line)),
                      run_time=0.8)

        # ---------------- b02: optimized, not an optimizer
        with self.beat("s02b02") as b:
            t0 = self.time
            swap_tag("definition")
            bx = -4.7
            body = RoundedRectangle(corner_radius=0.15, width=1.1, height=1.9, color=SOFT, stroke_width=3)
            body.move_to([bx, -1.15, 0])
            neck = Rectangle(width=0.44, height=0.4, color=SOFT, stroke_width=3).next_to(body, UP, buff=0)
            cap = Rectangle(width=0.6, height=0.26, color=SOFT, stroke_width=0, fill_color=SOFT,
                            fill_opacity=1).next_to(neck, UP, buff=0)
            water = Rectangle(width=0.96, height=1.25, stroke_width=0, fill_color=BLUE, fill_opacity=0.55)
            water.align_to(body, DOWN).shift(UP * 0.07).set_x(bx)
            self.play(Create(body), Create(neck), FadeIn(cap), run_time=1.1)
            self.play(GrowFromEdge(water, DOWN), run_time=0.8)
            px = -1.9
            p_head = Circle(radius=0.26, color=SOFT, stroke_width=3).move_to([px, 0.85, 0])
            p_body = Arc(radius=0.55, start_angle=0, angle=PI, color=SOFT, stroke_width=3).move_to([px, 0.1, 0])
            person = VGroup(p_head, p_body)
            self.play(Create(person), run_time=0.8)
            proot = np.array([px - 0.75, 0.4, 0])
            pdot, plines = search_tree(proot, px - 1.35, [0.75, 0.55, 0.35, 0.15, -0.05], width=2)
            plines[2].set_stroke(INK, width=3.5)
            for i in (0, 1, 3, 4):
                plines[i].set_color(MUTED)
            self.play(FadeIn(pdot), LaggedStart(*[Create(l) for l in plines], lag_ratio=0.15), run_time=1.0)
            p_arrow = Arrow(np.array([px - 1.45, 0.35, 0]), cap.get_right() + RIGHT * 0.12, buff=0,
                            color=INK, stroke_width=3, tip_length=0.2, max_tip_length_to_length_ratio=0.3)
            opt_by = T("Optimized by", size=30, color=INK).move_to([-3.3, 1.45, 0])
            self.play(GrowArrow(p_arrow), FadeIn(opt_by), run_time=1.0)
            self.play(Indicate(cap, color=INK, scale_factor=1.15), run_time=0.8)
            fx = 3.9
            f_small = funnel([fx, 1.55, 0], 0.75)
            clf = RoundedRectangle(corner_radius=0.1, width=3.2, height=1.1, stroke_color=GRAY, stroke_width=3,
                                   fill_color=GRAY, fill_opacity=0.12).move_to([fx, -0.9, 0])
            clf_label = T("Image classifier", size=30, color=INK).move_to(clf)
            f_arrow = Arrow(f_small.get_bottom() + DOWN * 0.1, clf.get_top() + UP * 0.1, buff=0, color=INK,
                            stroke_width=3, tip_length=0.2)
            self.play(Create(f_small), run_time=0.8)
            self.play(GrowArrow(f_arrow), FadeIn(clf), FadeIn(clf_label), run_time=1.1)
            caption = T("Optimized, not an optimizer", size=32, color=SOFT, weight=MEDIUM).move_to([0, -2.75, 0])
            self.play(FadeIn(caption), run_time=0.8)
            hold(b, t0)
            self.play(FadeOut(VGroup(body, neck, cap, water, person, pdot, plines, p_arrow, opt_by,
                                     f_small, clf, clf_label, f_arrow, caption)), run_time=0.8)

        # ---------------- b03: base optimizer and mesa-optimizer
        mc = np.array([0, -1.3, 0])
        with self.beat("s02b03") as b:
            t0 = self.time
            swap_tag("definition")
            fun = funnel([0, 1.6, 0])
            star = gold_star([2.1, 1.65, 0])
            base_lbl = T("Base optimizer", size=30, color=BLUE).next_to(fun, LEFT, buff=0.45)
            self.play(Create(fun), FadeIn(star), FadeIn(base_lbl), run_time=1.2)
            cands = VGroup(
                Square(0.26), Triangle().scale(0.17), Circle(radius=0.13), Square(0.22).rotate(PI / 4),
                RegularPolygon(5).scale(0.15),
            )
            for i, m in enumerate(cands):
                m.set_stroke(GRAY, width=2.5).move_to([-0.9 + 0.45 * i, 2.75, 0])
            self.play(FadeIn(cands), run_time=0.5)
            self.play(LaggedStart(*[m.animate.move_to([0, 1.25, 0]).scale(0.4).set_opacity(0) for m in cands],
                                  lag_ratio=0.2), run_time=1.6)
            self.remove(cands)
            circle, dot, lines, dia, tip = mesa_parts(mc, 1.1)
            circle.save_state()
            circle.scale(0.2).move_to([0, 0.95, 0])
            self.play(Restore(circle), run_time=1.2)
            self.play(FadeIn(dot), LaggedStart(*[Create(l) for l in lines], lag_ratio=0.15), run_time=1.4)
            others = [l for i, l in enumerate(lines) if i != CHOSEN]
            self.play(*[l.animate.set_color(MUTED) for l in others],
                      lines[CHOSEN].animate.set_stroke(INK, width=4), GrowFromCenter(dia), run_time=0.8)
            mesa_lbl = T("Mesa-optimizer", size=30, color=TEAL).next_to(circle, LEFT, buff=0.5)
            self.play(FadeIn(mesa_lbl), run_time=0.6)
            bx = 3.0
            br1 = Brace(Line([bx, fun.get_top()[1], 0], [bx, fun.get_bottom()[1], 0]), RIGHT, color=MUTED)
            br2 = Brace(Line([bx, circle.get_top()[1], 0], [bx, circle.get_bottom()[1], 0]), RIGHT, color=MUTED)
            l1 = T("Training", size=30, color=INK).next_to(br1, RIGHT, buff=0.2)
            l2 = T("Learned model", size=30, color=INK).next_to(br2, RIGHT, buff=0.2)
            self.play(FadeIn(br1), FadeIn(l1), run_time=0.7)
            self.play(FadeIn(br2), FadeIn(l2), run_time=0.7)
            hold(b, t0)
            self.play(FadeOut(VGroup(base_lbl, mesa_lbl, br1, br2, l1, l2)), run_time=0.8)

        mesa = VGroup(circle, dot, lines, dia)

        # ---------------- b04: base objective and mesa-objective
        with self.beat("s02b04") as b:
            t0 = self.time
            swap_tag("definition")
            base_obj = T("Base objective", size=30, color=GOLD).next_to(star, DOWN, buff=0.25)
            self.play(FadeIn(base_obj), Indicate(star, color=GOLD), run_time=1.0)
            sel = Arrow(fun.get_bottom() + DOWN * 0.08, circle.get_top() + UP * 0.08, buff=0, color=INK,
                        stroke_width=3, tip_length=0.2)
            sel_lbl = T("selects by score", size=30, color=INK).next_to(sel, LEFT, buff=0.3)
            self.play(GrowArrow(sel), FadeIn(sel_lbl), run_time=1.0)
            self.play(Indicate(circle, color=TEAL, scale_factor=1.05), run_time=0.8)
            mesa_obj = T("Mesa-objective", size=30, color=MAGENTA).move_to([3.2, -2.45, 0])
            m_line = hairline(mesa_obj.get_left() + LEFT * 0.12, dia.get_center() + RIGHT * 0.12 + DOWN * 0.06)
            self.play(FadeIn(mesa_obj), Create(m_line), Indicate(dia, color=MAGENTA), run_time=1.0)
            pen_shape = VGroup(
                Polygon([0, 0, 0], [0.12, 0.25, 0], [-0.12, 0.25, 0]),
                Rectangle(width=0.24, height=0.75).move_to([0, 0.625, 0]),
            ).set_stroke(MUTED, width=2.5).rotate(-PI / 4, about_point=ORIGIN)
            pen = VGroup(*[DashedVMobject(p, num_dashes=10) for p in pen_shape]).shift([2.5, -0.15, 0])
            nobody = T("Not written by anyone", size=30, color=SOFT).move_to([4.6, -1.25, 0])
            self.play(FadeIn(pen), FadeIn(nobody), run_time=0.7)
            self.play(pen.animate.shift(np.array([-1.35, -0.7, 0])), run_time=1.3)
            self.play(FadeOut(pen, shift=np.array([0.3, 0.3, 0])), run_time=0.8)
            hold(b, t0)
            self.play(FadeOut(VGroup(base_obj, sel, sel_lbl, mesa_obj, m_line, nobody)), run_time=0.8)

        # ---------------- b05: the evolution analogy
        with self.beat("s02b05") as b:
            t0 = self.time
            swap_tag("author_interpretation")
            analogy = VGroup()
            a_txt = T("Analogy only", size=30, color=GRAY)
            a_pill = RoundedRectangle(corner_radius=0.22, width=a_txt.width + 0.5, height=0.6, stroke_color=GRAY,
                                      stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
            analogy.add(a_pill, a_txt.move_to(a_pill))
            analogy.move_to([5.0, -3.25, 0])
            self.play(FadeIn(analogy), run_time=0.7)
            evo = T("Evolution", size=30, color=BLUE).next_to(fun, LEFT, buff=0.45)
            fit = T("Genetic fitness", size=30, color=GOLD).next_to(star, DOWN, buff=0.25)
            self.play(FadeIn(evo), Indicate(fun, color=BLUE, scale_factor=1.05), run_time=1.0)
            self.play(FadeIn(fit), Indicate(star, color=GOLD), run_time=1.0)
            head_pts = [
                (1.2, -0.05), (1.15, 0.45), (0.85, 1.0), (0.25, 1.3), (-0.45, 1.25), (-1.0, 0.85),
                (-1.15, 0.25), (-0.95, -0.4), (-0.85, -1.15), (0.6, -1.25), (0.75, -0.95), (1.15, -0.85),
                (1.18, -0.5), (1.4, -0.35),
            ]
            head = VMobject(color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.08)
            head.set_points_smoothly([mc + np.array([x, y, 0]) for x, y in head_pts + [head_pts[0]]])
            circle_backup = circle.copy()
            self.play(Transform(circle, head), run_time=1.5)
            own = T("Own goals", size=30, color=MAGENTA).move_to([3.0, -0.75, 0])
            o_line = hairline(own.get_left() + LEFT * 0.12, dia.get_center() + RIGHT * 0.12 + UP * 0.04)
            self.play(Indicate(dia, color=MAGENTA), FadeIn(own), Create(o_line), run_time=1.0)
            away = CurvedArrow(dia.get_center() + RIGHT * 0.2 + DOWN * 0.15, np.array([3.0, -2.55, 0]),
                               angle=0.7, color=INK, stroke_width=3, tip_length=0.2)
            self.play(Create(away), run_time=1.4)
            hold(b, t0)
            self.play(FadeOut(VGroup(evo, fit, own, o_line, away, analogy, fun, star)), run_time=0.8)

        # ---------------- b06: when mesa-optimizers might arise
        with self.beat("s02b06") as b:
            swap_tag("hypothesis")
            self.play(Transform(circle, circle_backup), run_time=1.0)
            target = np.array([-2.4, 1.05, 0])
            self.play(mesa.animate.move_to(target + (mesa.get_center() - circle.get_center())), run_time=1.0)
            boxes, paths = VGroup(), VGroup()
            for i in range(6):
                bxy = np.array([-2.4 + (i - 2.5) * 1.15, -1.0, 0])
                box, path = maze_box(bxy, i)
                boxes.add(box)
                paths.add(path)
            self.play(LaggedStart(*[FadeIn(bx_, shift=LEFT * 0.8) for bx_ in boxes], lag_ratio=0.12),
                      run_time=1.6)
            diverse = T("Diverse situations", size=30, color=INK).next_to(boxes, DOWN, buff=0.35)
            self.play(FadeIn(diverse), run_time=0.6)
            for i in range(6):
                self.play(*[l.animate.set_stroke(MUTED, width=2.5) for l in lines],
                          lines[i].animate.set_stroke(TEAL, width=5), Create(paths[i]), run_time=0.55)
            lookup = VGroup(*[
                Line(LEFT * w / 2, RIGHT * w / 2, color=GRAY, stroke_width=3)
                for w in [2.2, 1.7, 2.0, 1.5, 2.1, 1.8, 1.6, 2.2, 1.9]
            ]).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([4.3, 0.3, 0])
            self.play(LaggedStart(*[Create(l) for l in lookup], lag_ratio=0.1), run_time=1.2)
            self.wait(1.2)
            cdot, clines = search_tree(np.array([3.75, 0.3, 0]), 4.85, [0.85, 0.63, 0.41, 0.19, -0.03, -0.25])
            compact = VGroup(cdot, clines).move_to([4.3, 0.3, 0])
            self.play(ReplacementTransform(lookup, compact), run_time=1.6)
            comp_lbl = T("Compressed", size=30, color=TEAL).next_to(compact, DOWN, buff=0.4)
            self.play(FadeIn(comp_lbl), run_time=0.6)
