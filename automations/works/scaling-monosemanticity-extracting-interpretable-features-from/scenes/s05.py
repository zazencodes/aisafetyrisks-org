# storyboard: e7d0263792d5112d
from aisr_kit import *


HOPE = KIND_COLORS["future_scenario"]


def lamp(r=0.3, lit=0.0, rim=None):
    glow = Circle(radius=r * 1.55, stroke_width=0, fill_color=AMBER, fill_opacity=0.2 * lit)
    body = Circle(radius=r, stroke_color=rim if rim else GRAY, stroke_width=3 if rim else 2,
                  fill_color=PANEL, fill_opacity=1)
    core = Circle(radius=r * (0.86 if rim else 1.0), stroke_width=0, fill_color=AMBER, fill_opacity=lit)
    group = VGroup(glow, body, core)
    group.glow, group.body, group.core = glow, body, core
    return group


def light(l, level):
    return AnimationGroup(l.core.animate.set_fill(AMBER, opacity=level),
                          l.glow.animate.set_fill(AMBER, opacity=0.22 * level))


def box(width, height, color=SOFT, fill=PANEL):
    return RoundedRectangle(corner_radius=0.12, width=width, height=height, stroke_color=color, stroke_width=2,
                            fill_color=fill, fill_opacity=1)


def text_lines(width, n, color=MUTED, stroke=3, buff=0.24):
    return VGroup(*[Line(LEFT * width / 2, RIGHT * (width / 2 - 0.45 * (i % 3)), color=color, stroke_width=stroke)
                    for i in range(n)]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def lamp_row(n, r, gap, rims=()):
    row = VGroup(*[lamp(r, rim=ROSE if i in rims else None) for i in range(n)])
    row.arrange(RIGHT, buff=gap)
    return row


def dashed(mob, n=24, color=HOPE, width=3):
    mob.set_stroke(color, width=width)
    return DashedVMobject(mob, num_dashes=n)


def patchwork(cols, rows, w, h, seed=7):
    rng = np.random.default_rng(seed)
    xs = np.linspace(-w / 2, w / 2, cols + 1)
    ys = np.linspace(h / 2, -h / 2, rows + 1)
    pts = np.zeros((rows + 1, cols + 1, 3))
    for i in range(rows + 1):
        for j in range(cols + 1):
            dx = rng.uniform(-0.18, 0.18) * (w / cols)
            dy = rng.uniform(-0.18, 0.18) * (h / rows)
            pts[i, j] = [xs[j] + dx, ys[i] + dy, 0]
    cells = VGroup()
    for i in range(rows):
        for j in range(cols):
            a, bb, c, d = pts[i, j], pts[i, j + 1], pts[i + 1, j + 1], pts[i + 1, j]
            top_mid = (a + bb) / 2 + np.array([0, rng.uniform(-0.08, 0.08), 0])
            right_mid = (bb + c) / 2 + np.array([rng.uniform(-0.08, 0.08), 0, 0])
            cell = Polygon(a, top_mid, bb, right_mid, c, d, stroke_color=GRAY, stroke_width=2,
                           fill_color=PANEL, fill_opacity=1)
            cells.add(cell)
    return cells


class S05(NarratedScene):
    def finish(self, b, start, mobs, t=0.6):
        left = b.duration - t - (self.renderer.time - start)
        if left > 0:
            self.wait(left)
        self.play(FadeOut(*mobs), run_time=t)

    def set_tag(self, kind):
        if self.tag_kind == kind:
            return
        if self.tag is not None:
            self.remove(self.tag)
        self.tag = Tag(kind)
        self.tag_kind = kind
        self.add(self.tag)

    def construct(self):
        self.tag = None
        self.tag_kind = None

        # b01: a dashed gauge and a dashed barrier over red-rimmed lamps
        with self.beat("s05b01") as b:
            t0 = self.renderer.time
            heading = Heading("Hopes and gaps")
            self.play(FadeIn(heading), run_time=0.6)
            self.set_tag("future_scenario")
            row = lamp_row(7, 0.3, 0.9, rims=(1, 5)).move_to([0, -1.2, 0])
            self.play(LaggedStart(*[FadeIn(l) for l in row], lag_ratio=0.1), run_time=1.2)
            hope = T("Future hope", size=34, color=HOPE, weight=MEDIUM).move_to([0, 1.9, 0])
            self.play(FadeIn(hope, shift=DOWN * 0.15), run_time=0.7)

            left_lamp, right_lamp = row[1], row[5]
            gx = left_lamp.get_center()[0]
            pivot = np.array([gx, 0.0, 0])
            arc = dashed(Arc(radius=0.95, start_angle=PI, angle=-PI, arc_center=pivot), n=14)
            needle = DashedLine(pivot, pivot + 0.8 * np.array([np.cos(5 * PI / 6), np.sin(5 * PI / 6), 0]),
                                color=HOPE, stroke_width=5, dash_length=0.1)
            hub = Dot(pivot, radius=0.07, color=HOPE)
            stem = DashedLine(left_lamp.get_top() + UP * 0.08, pivot + DOWN * 0.08, color=HOPE, stroke_width=2,
                              dash_length=0.08)
            deception = T("Detect deception", size=30, weight=MEDIUM).move_to([gx, -2.25, 0])
            self.play(Create(arc), Create(stem), FadeIn(hub), Create(needle), run_time=1.2)
            self.play(Rotate(needle, angle=-PI / 2, about_point=pivot), FadeIn(deception), run_time=1.4)
            self.play(Rotate(needle, angle=PI / 6, about_point=pivot), run_time=0.6)
            self.wait(0.6)

            rx = right_lamp.get_center()[0]
            ly = right_lamp.get_center()[1]
            post_l = DashedLine([rx - 0.7, ly - 0.45, 0], [rx - 0.7, ly + 1.4, 0], color=HOPE, stroke_width=3,
                                dash_length=0.1)
            post_r = DashedLine([rx + 0.7, ly - 0.45, 0], [rx + 0.7, ly + 1.4, 0], color=HOPE, stroke_width=3,
                                dash_length=0.1)
            bar = dashed(Rectangle(width=1.7, height=0.24), n=22, width=4).move_to([rx, ly + 1.4, 0])
            harmful = T("Stop very harmful help", size=30, weight=MEDIUM).move_to([rx, -2.25, 0])
            self.play(Create(post_l), Create(post_r), FadeIn(bar), run_time=0.9)
            self.play(light(right_lamp, 0.8), run_time=0.6)
            self.play(bar.animate.move_to([rx, ly, 0]), FadeIn(harmful), run_time=1.4)
            self.finish(b, t0, [row, hope, arc, needle, hub, stem, deception, post_l, post_r, bar, harmful])

        # b02: text and images light the same lamp; deployment stays faint
        with self.beat("s05b02") as b:
            t0 = self.renderer.time
            self.set_tag("hypothesis")
            pw, ph = 3.3, 4.0
            p_text = Panel(pw, ph).move_to([-4.4, 0.05, 0])
            p_img = Panel(pw, ph).move_to([-0.5, 0.05, 0])
            p_dep = DashedVMobject(RoundedRectangle(corner_radius=0.2, width=pw, height=ph, stroke_color=MUTED,
                                                    stroke_width=2), num_dashes=40).move_to([4.3, 0.05, 0])
            l_text = T("Text", size=32, weight=MEDIUM).move_to([-4.4, 1.75, 0])
            l_img = T("Images", size=32, weight=MEDIUM).move_to([-0.5, 1.75, 0])
            row_t = lamp_row(4, 0.2, 0.3).move_to([-4.4, -1.35, 0])
            row_i = lamp_row(4, 0.2, 0.3).move_to([-0.5, -1.35, 0])
            card = box(2.5, 1.4).move_to([-4.4, 0.35, 0])
            lines = text_lines(1.9, 4, buff=0.2).move_to(card)
            frame = box(2.5, 1.4, color=SOFT).move_to([-0.5, 0.35, 0])
            mountain = Polygon([-1.0, -0.5, 0], [-0.25, 0.3, 0], [0.15, -0.1, 0], [0.45, 0.2, 0], [1.0, -0.5, 0],
                               stroke_width=0, fill_color=TEAL, fill_opacity=0.8).move_to([-0.5, 0.15, 0])
            sun = Circle(radius=0.17, stroke_width=0, fill_color=SAND, fill_opacity=0.9).move_to([0.2, 0.75, 0])
            image = VGroup(frame, mountain, sun)
            self.play(FadeIn(p_text), FadeIn(p_img), FadeIn(l_text), FadeIn(l_img), FadeIn(row_t), FadeIn(row_i),
                      run_time=1.0)
            self.play(FadeIn(card), Create(lines), run_time=0.9)
            wire_t = Line(card.get_bottom() + DOWN * 0.05, row_t[1].get_top() + UP * 0.05, color=AMBER,
                          stroke_width=2)
            self.play(Create(wire_t), light(row_t[1], 1.0), run_time=1.0)
            self.wait(0.8)
            self.play(FadeIn(image), run_time=0.9)
            wire_i = Line(frame.get_bottom() + DOWN * 0.05, row_i[1].get_top() + UP * 0.05, color=AMBER,
                          stroke_width=2)
            self.play(Create(wire_i), light(row_i[1], 1.0), run_time=1.0)
            self.play(Indicate(row_t[1], color=AMBER, scale_factor=1.15),
                      Indicate(row_i[1], color=AMBER, scale_factor=1.15), run_time=1.0)
            arrow = DashedLine(p_img.get_right() + RIGHT * 0.15, p_dep.get_left() + LEFT * 0.15, color=MUTED,
                               stroke_width=3, dash_length=0.12).add_tip(tip_length=0.2)
            l_dep = T("Deployment?", size=30, color=SOFT).move_to([4.3, 0.05, 0])
            self.play(Create(arrow), Create(p_dep), run_time=1.2)
            self.play(FadeIn(l_dep), run_time=0.7)
            self.wait(1.4)
            stamp_text = T("Very preliminary", size=30, color=KIND_COLORS["hypothesis"], weight=SEMIBOLD)
            stamp_box = SurroundingRectangle(stamp_text, buff=0.16, color=KIND_COLORS["hypothesis"],
                                             stroke_width=3, corner_radius=0.08)
            stamp = VGroup(stamp_box, stamp_text).rotate(4 * DEGREES).move_to([-2.45, -2.75, 0])
            self.play(FadeIn(stamp, scale=1.3), run_time=0.7)
            self.finish(b, t0, [p_text, p_img, p_dep, l_text, l_img, row_t, row_i, card, lines, image, wire_t, wire_i,
                                arrow, l_dep, stamp])

        # b03: borough patchwork partly lit, bar fills to the share
        with self.beat("s05b03") as b:
            t0 = self.renderer.time
            self.set_tag("limitation")
            d3 = self.dataset("d3")
            point = d3["points"][0]
            share = point["value"] / 100.0
            title = T("London boroughs with a feature", size=32, weight=MEDIUM).move_to([0, 2.05, 0])
            cells = patchwork(5, 4, 5.4, 3.6).move_to([-2.2, -0.6, 0])
            self.play(FadeIn(title), LaggedStart(*[Create(c) for c in cells], lag_ratio=0.04), run_time=1.6)
            n_lit = int(round(share * len(cells)))
            order = np.random.default_rng(11).permutation(len(cells))
            lit = [cells[int(i)] for i in order[:n_lit]]

            bar_h, bar_w = 3.6, 0.9
            bx, base_y = 3.4, -2.4
            outline = Rectangle(width=bar_w, height=bar_h, stroke_color=GRAY, stroke_width=2).move_to(
                [bx, base_y + bar_h / 2, 0])
            baseline = Line([bx - 0.8, base_y, 0], [bx + 0.8, base_y, 0], color=MUTED, stroke_width=2)
            fill = Rectangle(width=bar_w, height=bar_h * share, stroke_width=0, fill_color=AMBER,
                             fill_opacity=0.9).move_to([bx, base_y + bar_h * share / 2, 0])
            value = T(point["display"], size=32, weight=MEDIUM).next_to(fill, RIGHT, buff=0.3).align_to(fill, UP)
            self.wait(1.2)
            self.play(FadeIn(outline), Create(baseline), run_time=0.7)
            self.play(LaggedStart(*[c.animate.set_fill(AMBER, opacity=0.85) for c in lit], lag_ratio=0.12),
                      GrowFromEdge(fill, DOWN), run_time=3.0)
            self.play(FadeIn(value), run_time=0.6)
            dark = VGroup(*[cells[int(i)] for i in order[n_lit:]])
            self.wait(1.4)
            self.play(Indicate(dark, color=SOFT, scale_factor=1.0), run_time=1.4)
            self.finish(b, t0, [title, cells, outline, baseline, fill, value])

        # b04: the longest row shrinks to a short segment of a far longer row, layers behind
        with self.beat("s05b04") as b:
            t0 = self.renderer.time
            self.set_tag("limitation")
            row = lamp_row(11, 0.24, 0.45).move_to([0, -0.9, 0])
            for i in (2, 6, 9):
                row[i].core.set_fill(AMBER, opacity=1)
                row[i].glow.set_fill(AMBER, opacity=0.22)
            self.play(LaggedStart(*[FadeIn(l) for l in row], lag_ratio=0.05), run_time=1.0)
            self.wait(0.4)
            seg_w = 2.4
            self.play(row.animate.scale(seg_w / row.width).move_to([-6.1 + seg_w / 2, -0.9, 0]), run_time=1.4)
            y0 = -0.9
            rail_w = 15.0
            rail = DashedVMobject(Rectangle(width=rail_w, height=0.5, stroke_color=SOFT, stroke_width=2),
                                  num_dashes=120).move_to([-6.25 + rail_w / 2, y0, 0])
            ghosts = VGroup(*[Circle(radius=0.04, stroke_width=1.5, stroke_color=MUTED).move_to([x, y0, 0])
                              for x in np.arange(-3.4, 7.4, 0.42)])
            self.play(Create(rail), LaggedStart(*[FadeIn(g) for g in ghosts], lag_ratio=0.02), run_time=1.6)
            short = T("Orders of magnitude short", size=32, weight=MEDIUM).move_to([-6.2, -2.1, 0], aligned_edge=LEFT)
            brace = Brace(row, DOWN, color=AMBER, buff=0.25)
            self.play(FadeIn(brace), FadeIn(short), run_time=0.8)
            self.wait(0.6)
            layers = VGroup()
            for k in range(1, 5):
                layer = DashedVMobject(Rectangle(width=rail_w, height=0.5, stroke_color=FAINT, stroke_width=2),
                                       num_dashes=100).move_to(rail.get_center() + np.array([0.22 * k, 0.42 * k, 0]))
                layer.set_z_index(-1)
                layers.add(layer)
            all_layers = T("All layers", size=32, weight=MEDIUM).move_to([-4.9, 1.7, 0])
            self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in layers], lag_ratio=0.25), run_time=1.6)
            self.play(FadeIn(all_layers), run_time=0.6)
            self.finish(b, t0, [row, rail, ghosts, short, brace, layers, all_layers])

        # b05: a measuring stick without scale marks next to a lamp
        with self.beat("s05b05") as b:
            t0 = self.renderer.time
            self.set_tag("limitation")
            l = lamp(0.55, 0.0).move_to([-3.6, 0.0, 0])
            self.play(FadeIn(l), run_time=0.7)
            self.play(light(l, 1.0), run_time=0.8)
            stick = RoundedRectangle(corner_radius=0.06, width=0.9, height=4.4, stroke_color=SAND, stroke_width=3,
                                     fill_color=PANEL, fill_opacity=1).move_to([-1.6, -0.1, 0])
            slots = VGroup(*[DashedLine([-1.95, y, 0], [-1.95 + (0.35 if k % 2 else 0.2), y, 0], color=FAINT,
                                        stroke_width=2, dash_length=0.04)
                             for k, y in enumerate(np.linspace(1.75, -1.55, 9))])
            self.play(Create(stick), run_time=1.0)
            self.play(FadeIn(slots), run_time=0.6)
            q = Serif("?", size=56, color=AMBER, weight=BOLD).move_to([-1.6, -1.95, 0])
            self.play(FadeIn(q, scale=1.4), run_time=0.8)
            proxy = T("Proxy objective", size=34, weight=MEDIUM).move_to([2.6, 0.7, 0])
            nocheck = T("No rigorous check", size=34, weight=MEDIUM, color=ROSE).move_to([2.6, -0.7, 0])
            self.wait(1.2)
            self.play(FadeIn(proxy, shift=LEFT * 0.2), run_time=0.7)
            self.wait(3.0)
            self.play(FadeIn(nocheck, shift=LEFT * 0.2), Indicate(q, color=ROSE), run_time=1.0)
