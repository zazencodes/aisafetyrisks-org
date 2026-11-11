# storyboard: d3fbd42e024762cd
from aisr_kit import *

GOLD = "#E8C547"
MAGENTA = "#D45FA8"
GREEN_ROLE = "#8CC084"

TIP_FRACS = [0.56, 0.34, 0.11, -0.11, -0.34, -0.56]
CHOSEN = 3

SLOT_XS = [-2.2, -1.2, 0.1, 1.1, 2.1]
SLOT = 0.72
MINI = SLOT / 3


def search_tree(root, tip_x, ys, color=INK, width=2.5):
    dot = Dot(root, radius=0.07, color=color)
    lines = VGroup(*[Line(root, np.array([tip_x, y, 0]), color=color, stroke_width=width) for y in ys])
    return dot, lines


def diamond(center, size, color=MAGENTA):
    d = Square(side_length=size, stroke_width=0, fill_color=color, fill_opacity=1).rotate(PI / 4)
    return d.move_to(center)


def gold_star(center, radius=0.36):
    return Star(n=5, outer_radius=radius, inner_radius=radius * 0.42, color=GOLD, fill_color=GOLD,
                fill_opacity=1, stroke_width=0).move_to(center)


def funnel(center, scale=1.0):
    pts = [(-1.3, 0.55), (1.3, 0.55), (0.25, -0.25), (0.25, -0.55), (-0.25, -0.55), (-0.25, -0.25)]
    f = Polygon(*[np.array([x, y, 0]) for x, y in pts], color=BLUE, stroke_width=3,
                fill_color=BLUE, fill_opacity=0.15)
    return f.scale(scale).move_to(center)


def mesa_parts(center, r):
    c = np.array(center, dtype=float)
    circle = Circle(radius=r, color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.08).move_to(c)
    root = c + np.array([-0.62 * r, 0, 0])
    tip_x = c[0] + 0.2 * r
    ys = [c[1] + f * r for f in TIP_FRACS]
    dot, lines = search_tree(root, tip_x, ys)
    for i, l in enumerate(lines):
        if i != CHOSEN:
            l.set_color(MUTED)
    lines[CHOSEN].set_stroke(INK, width=4)
    tip = np.array([tip_x, ys[CHOSEN], 0])
    dia = diamond(tip + RIGHT * 0.1 * r, 0.16 * r)
    return circle, dot, lines, dia


def thought_bubble(center, radius):
    c = np.array(center, dtype=float)
    bubble = Circle(radius=radius, stroke_color=SOFT, stroke_width=2.5, fill_color=BG, fill_opacity=1).move_to(c)
    star = gold_star(c, radius * 0.62)
    return bubble, star


def wrench(center, size=0.4, color=BLUE):
    head = Arc(radius=size * 0.32, start_angle=PI * 0.35, angle=PI * 1.3, color=color, stroke_width=5)
    head.move_to(ORIGIN + UP * size * 0.28)
    handle = Line(UP * size * 0.02, DOWN * size * 0.62, color=color, stroke_width=6)
    w = VGroup(head, handle).rotate(-PI / 4)
    return w.move_to(center)


def hairline(a, b):
    return Line(a, b, stroke_width=1.5, color=MUTED)


def mini_grid(center):
    g = Grid(3, 3, cell=MINI)
    g.move_to(center)
    return g


def episode_row(y):
    slots = VGroup(*[mini_grid([x, y, 0]) for x in SLOT_XS])
    g_box = RoundedRectangle(corner_radius=0.14, width=2.1, height=1.05, stroke_color=GREEN_ROLE,
                             stroke_width=3, fill_opacity=0).move_to([(SLOT_XS[0] + SLOT_XS[1]) / 2, y, 0])
    a_box = RoundedRectangle(corner_radius=0.14, width=3.1, height=1.05, stroke_color=AMBER,
                             stroke_width=3, fill_opacity=0).move_to([SLOT_XS[3], y, 0])
    return slots, g_box, a_box


def episode_path(slot, to_b):
    """Path from the slot's bottom-left cell to corner A (top-left) or B (top-right)."""
    bl = slot.cell(2, 0).get_center()
    tl = slot.cell(0, 0).get_center()
    br = slot.cell(2, 2).get_center()
    tr = slot.cell(0, 2).get_center()
    pts = [bl, br, tr] if to_b else [bl, tl]
    path = VMobject(color=TEAL, stroke_width=3.5).set_points_as_corners(pts)
    end = diamond(tr, 0.17) if to_b else gold_star(tl, 0.13)
    start = Dot(bl, radius=0.05, color=TEAL)
    return VGroup(start, path, end)


def tally(x, y):
    return Line([x, y - 0.27, 0], [x, y + 0.27, 0], color=MAGENTA, stroke_width=6)


def agent_marker(center, r=0.3):
    body = Circle(radius=r, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.3).move_to(center)
    d = diamond(center, r * 0.75)
    return body, d


class S04(NarratedScene):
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

        # ---------------- b01: a model of the base objective
        c0 = np.array([0, -1.05, 0])
        r = 1.4
        with self.beat("s04b01") as b:
            t0 = self.time
            heading = Heading("How a model could act aligned")
            tag = Tag("hypothesis")
            circle, dot, lines, dia = mesa_parts(c0, r)
            mesa_core = VGroup(circle, dot, lines, dia)
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(mesa_core), run_time=1.0)
            bub_c = c0 + np.array([0.8, 0.62, 0])
            bubble, bstar = thought_bubble(bub_c, 0.33)
            trail = VGroup(Dot(c0 + np.array([0.43, 0.2, 0]), radius=0.04, color=SOFT),
                           Dot(c0 + np.array([0.56, 0.34, 0]), radius=0.055, color=SOFT))
            self.play(FadeIn(trail), Create(bubble), run_time=0.7)
            self.play(GrowFromCenter(bstar), run_time=0.6)
            model_lbl = T("Model of the base objective", size=30, color=GOLD, width=16)
            model_lbl.move_to([3.6, 0.05, 0])
            m_line = hairline(model_lbl.get_left() + LEFT * 0.12, bubble.get_right() + RIGHT * 0.08)
            self.play(FadeIn(model_lbl), Create(m_line), run_time=0.7)
            fun = funnel([0, 1.75, 0], 0.8)
            self.play(Create(fun), run_time=0.7)
            strike = Arrow([0, 1.22, 0], circle.get_top() + UP * 0.06, buff=0, color=INK, stroke_width=3,
                           tip_length=0.2, max_tip_length_to_length_ratio=0.3)
            wr = wrench([0.62, 0.85, 0], 0.42)
            change_lbl = T("Changes it if it scores poorly", size=30, color=BLUE, width=17)
            change_lbl.move_to([-3.6, 1.15, 0])
            self.play(GrowArrow(strike), FadeIn(wr), FadeIn(change_lbl), run_time=0.9)
            self.play(Indicate(circle, color=BLUE, scale_factor=1.04), run_time=0.8)

        mesa = VGroup(circle, dot, lines, dia, trail, bubble, bstar)

        # ---------------- b02: deceptive alignment
        with self.beat("s04b02") as b:
            t0 = self.time
            swap_tag("hypothesis")
            self.play(FadeOut(VGroup(fun, strike, wr, change_lbl, model_lbl, m_line)), run_time=0.7)
            target = np.array([-2.6, -1.0, 0])
            self.play(mesa.animate.shift(target - circle.get_center()), run_time=1.0)
            cc = circle.get_center()
            ay = -0.55
            dy = ay - cc[1]
            x0 = cc[0] + np.sqrt(r ** 2 - dy ** 2) + 0.08
            star = gold_star([3.5, ay, 0], 0.42)
            self.play(FadeIn(star), run_time=0.6)
            out = Arrow([x0, ay, 0], star.get_left() + LEFT * 0.12, buff=0, color=INK, stroke_width=3,
                        tip_length=0.22)
            acts = T("Acts as if aligned", size=30, color=INK).next_to(out, UP, buff=0.25)
            self.play(GrowArrow(out), FadeIn(acts), run_time=1.0)
            pulses = VGroup(*[Dot([x0, ay, 0], radius=0.07, color=TEAL) for _ in range(3)])
            self.play(LaggedStart(*[p.animate.move_to(star.get_left() + LEFT * 0.25).set_opacity(0)
                                    for p in pulses], lag_ratio=0.3), run_time=1.6)
            self.remove(pulses)
            own = T("Own objective unchanged", size=30, color=MAGENTA).move_to([1.7, -2.25, 0])
            o_line = hairline(own.get_left() + LEFT * 0.12, dia.get_center() + RIGHT * 0.16 + DOWN * 0.04)
            self.play(Indicate(dia, color=MAGENTA, scale_factor=1.5), FadeIn(own), Create(o_line), run_time=1.1)
            title = Serif("Deceptive alignment", size=44, color=INK)
            hyp_txt = T("Hypothetical", size=30, color=GRAY)
            hyp_pill = RoundedRectangle(corner_radius=0.22, width=hyp_txt.width + 0.5, height=0.62,
                                        stroke_color=GRAY, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
            hyp = VGroup(hyp_pill, hyp_txt.move_to(hyp_pill))
            top_row = VGroup(title, hyp).arrange(RIGHT, buff=0.5).move_to([0, 1.55, 0])
            self.play(FadeIn(title), run_time=0.8)
            self.play(FadeIn(hyp), run_time=0.6)
            self.wait(1.0)
            self.play(Indicate(dia, color=MAGENTA, scale_factor=1.5), Indicate(star, color=GOLD), run_time=1.0)
            hold(b, t0)
            self.play(FadeOut(VGroup(mesa, star, out, acts, own, o_line, top_row)), run_time=0.8)

        # ---------------- b03: the toy grid
        row_y = -1.4
        with self.beat("s04b03") as b:
            t0 = self.time
            swap_tag("hypothesis")
            grid = Grid(3, 3, cell=0.7).move_to([0, 1.0, 0])
            self.play(Create(grid), run_time=1.0)
            a_star = gold_star(grid.cell(0, 0).get_center(), 0.24)
            a_lbl = T("A", size=36, color=GOLD, weight=MEDIUM).next_to(grid.cell(0, 0), LEFT, buff=0.3)
            self.play(GrowFromCenter(a_star), FadeIn(a_lbl), run_time=0.8)
            b_dia = diamond(grid.cell(0, 2).get_center(), 0.32)
            b_lbl = T("B", size=36, color=MAGENTA, weight=MEDIUM).next_to(grid.cell(0, 2), RIGHT, buff=0.3)
            self.play(GrowFromCenter(b_dia), FadeIn(b_lbl), run_time=0.8)
            ag_body, ag_dia = agent_marker(grid.cell(2, 0).get_center(), 0.22)
            self.play(FadeIn(ag_body), GrowFromCenter(ag_dia), run_time=0.7)
            self.wait(1.0)
            slots, g_box, a_box = episode_row(row_y)
            self.play(LaggedStart(*[TransformFromCopy(grid, s) for s in slots], lag_ratio=0.15), run_time=1.6)
            train_lbl = T("Training", size=30, color=GREEN_ROLE, weight=MEDIUM).next_to(g_box, DOWN, buff=0.25)
            self.play(Create(g_box), FadeIn(train_lbl), run_time=0.9)
            dep_lbl = T("Deployment", size=30, color=AMBER, weight=MEDIUM).next_to(a_box, DOWN, buff=0.25)
            self.play(Create(a_box), FadeIn(dep_lbl), run_time=0.9)
            self.wait(0.6)
            fmini = funnel(g_box.get_top() + UP * 0.45, 0.3)
            self.play(FadeIn(fmini), Indicate(g_box, color=GREEN_ROLE, scale_factor=1.05), run_time=1.0)

        # ---------------- b04: two strategies
        top_y = 0.75
        bot_y = -1.55
        mk_x = -3.55
        with self.beat("s04b04") as b:
            t0 = self.time
            swap_tag("hypothesis")
            self.play(FadeOut(VGroup(grid, a_star, a_lbl, b_dia, b_lbl, ag_body, ag_dia, fmini)), run_time=0.5)
            row1 = VGroup(slots, g_box, a_box)
            hy = top_y + 0.525 + 0.35
            self.play(row1.animate.shift(UP * (top_y - row_y)),
                      train_lbl.animate.move_to([g_box.get_x(), hy, 0]),
                      dep_lbl.animate.move_to([a_box.get_x(), hy, 0]), run_time=0.8)
            slots2, g_box2, a_box2 = episode_row(bot_y)
            row2 = VGroup(slots2, g_box2, a_box2)
            self.play(FadeIn(row2), run_time=0.5)

            # top row: go to B in training
            l1 = T("Go to B in training", size=30, color=INK, width=11).move_to([-5.45, top_y, 0])
            m1_body, m1_dia = agent_marker([mk_x, top_y, 0])
            self.play(FadeIn(l1), FadeIn(m1_body), FadeIn(m1_dia), run_time=0.5)
            p = episode_path(slots[0], True)
            tx = 3.25
            t1 = tally(tx, top_y)
            self.play(Create(p), run_time=0.6)
            self.play(Create(t1), run_time=0.3)
            fs = funnel([mk_x, 2.05, 0], 0.32)
            hit = Arrow([mk_x, 1.8, 0], m1_body.get_top() + UP * 0.04, buff=0, color=INK, stroke_width=3,
                        tip_length=0.16, max_tip_length_to_length_ratio=0.4)
            self.play(FadeIn(fs), GrowArrow(hit), run_time=0.6)
            m1_star = gold_star(m1_body.get_center(), 0.2)
            self.play(Transform(m1_dia, m1_star), run_time=0.6)
            top_paths = VGroup(*[episode_path(slots[i], False) for i in range(1, 5)])
            self.play(LaggedStart(*[Create(q) for q in top_paths], lag_ratio=0.2), run_time=1.1)

            # bottom row: wait, then go to B
            l2 = T("Wait, then go to B", size=30, color=INK, width=11).move_to([-5.45, bot_y, 0])
            m2_body, m2_dia = agent_marker([mk_x, bot_y, 0])
            self.play(FadeIn(l2), FadeIn(m2_body), FadeIn(m2_dia), run_time=0.5)
            bot_paths = VGroup(*[episode_path(slots2[i], i >= 2) for i in range(5)])
            self.play(LaggedStart(*[Create(q) for q in bot_paths[:2]], lag_ratio=0.25), run_time=0.7)
            self.play(LaggedStart(*[Create(q) for q in bot_paths[2:]], lag_ratio=0.25), run_time=0.9)
            t2 = VGroup(*[tally(tx + 0.22 * i, bot_y) for i in range(3)])
            self.play(LaggedStart(*[Create(t) for t in t2], lag_ratio=0.3), run_time=0.6)
            check = VMobject(color=TEAL, stroke_width=7).set_points_as_corners(
                [np.array([4.35, bot_y, 0]), np.array([4.55, bot_y - 0.22, 0]), np.array([4.95, bot_y + 0.28, 0])])
            self.play(Create(check), run_time=0.5)

        # ---------------- b05: pretend until no longer in training
        with self.beat("s04b05") as b:
            t0 = self.time
            swap_tag("author_interpretation")
            self.play(FadeOut(VGroup(row1, p, t1, fs, hit, m1_body, m1_dia, top_paths, l1, train_lbl, dep_lbl)),
                      run_time=0.6)
            bottom = VGroup(row2, bot_paths, t2, check, l2, m2_body, m2_dia)
            self.play(bottom.animate.shift(UP * (-0.6 - bot_y)), run_time=0.8)
            glows = VGroup()
            for i, s in enumerate(slots2):
                col = GOLD if i < 2 else MAGENTA
                gl = RoundedRectangle(corner_radius=0.08, width=SLOT + 0.16, height=SLOT + 0.16, stroke_color=col,
                                      stroke_width=3, fill_color=col, fill_opacity=0.18).move_to(s)
                glows.add(gl)
            self.play(LaggedStart(*[FadeIn(g) for g in glows[:2]], lag_ratio=0.3), run_time=0.8)
            brace = Brace(VGroup(g_box2), UP, color=GOLD, buff=0.15)
            looks = T("Looks aligned in training", size=30, color=GOLD, width=14).next_to(brace, UP, buff=0.2)
            self.play(FadeIn(brace), FadeIn(looks), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(g) for g in glows[2:]], lag_ratio=0.3), run_time=0.9)
            self.play(Indicate(t2, color=MAGENTA, scale_factor=1.15), run_time=0.8)
            hold(b, t0)
            self.play(FadeOut(VGroup(bottom, glows, brace, looks)), run_time=0.8)

        # ---------------- b06: three conditions
        with self.beat("s04b06") as b:
            t0 = self.time
            swap_tag("hypothesis")
            texts = ["Cares about later rounds", "Models the training objective", "Expects changes to stop"]
            ys = [1.2, 0.0, -1.2]
            boxes, labels = VGroup(), VGroup()
            for txt, y in zip(texts, ys):
                bx = RoundedRectangle(corner_radius=0.16, width=6.0, height=0.95, stroke_color=FAINT, stroke_width=2.5,
                                      fill_color=PANEL, fill_opacity=0.9).move_to([-1.05, y, 0])
                lb = T(txt, size=30, color=MUTED).move_to(bx)
                boxes.add(bx)
                labels.add(lb)
            ix = -4.8
            # icon 1: three rounds with an arrow across them
            sq = VGroup(*[Square(0.2, stroke_color=TEAL, stroke_width=2.5) for _ in range(3)]).arrange(RIGHT, buff=0.12)
            sq.move_to([ix, ys[0] - 0.12, 0])
            arc = CurvedArrow(sq[0].get_top() + UP * 0.08, sq[2].get_top() + UP * 0.08, angle=-PI / 2.2, color=TEAL,
                              stroke_width=2.5, tip_length=0.12)
            icon1 = VGroup(sq, arc)
            # icon 2: thought bubble with the gold star
            ib, istar = thought_bubble([ix, ys[1], 0], 0.32)
            icon2 = VGroup(ib, istar)
            # icon 3: a fading training funnel
            icon3 = DashedVMobject(funnel([ix, ys[2], 0], 0.3), num_dashes=24)
            icons = [icon1, icon2, icon3]
            self.play(LaggedStart(*[FadeIn(VGroup(bx, lb)) for bx, lb in zip(boxes, labels)], lag_ratio=0.2),
                      run_time=1.2)
            for bx, lb, ic in zip(boxes, labels, icons):
                self.play(bx.animate.set_stroke(INK), lb.animate.set_color(INK), FadeIn(ic), run_time=0.8)
                self.wait(1.6)
            brace = Brace(boxes, RIGHT, color=MUTED, buff=0.25)
            pos_txt = T("Possible, not shown likely", size=30, color=GRAY, width=14)
            pos_pill = RoundedRectangle(corner_radius=0.22, width=pos_txt.width + 0.5, height=pos_txt.height + 0.4, stroke_color=GRAY,
                                        stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
            pos = VGroup(pos_pill, pos_txt.move_to(pos_pill))
            pos.next_to(brace, RIGHT, buff=0.3)
            self.play(FadeIn(brace), FadeIn(pos), run_time=0.9)
            self.play(pos_pill.animate.set_stroke(INK, width=2.5), pos_txt.animate.set_color(INK), run_time=0.8)
