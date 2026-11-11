# storyboard: 0ccf70703824a702
from aisr_kit import *

IN_LENGTHS = [0.7, 0.4, 0.9, 0.55, 0.3, 0.8, 0.65, 0.45, 0.85, 0.35, 0.6, 0.75]
OUT_LENGTHS = [0.6, 0.4, 0.8, 0.0, 0.3, 0.7, 0.5, 0.45, 0.85, 0.0, 0.5, 0.6]


def lamp(radius=0.17, lit=False):
    color = AMBER if lit else MUTED
    return Circle(radius=radius, stroke_color=color, stroke_width=2,
                  fill_color=AMBER if lit else PANEL, fill_opacity=1)


def light(mob):
    return mob.animate.set_fill(AMBER, opacity=1).set_stroke(AMBER)


def act_column(lengths, x_left, y_center, color=GRAY, ghost=False):
    """A column of thin horizontal bars of varying length (a dense activation vector)."""
    bars = VGroup()
    top = y_center + (len(lengths) - 1) * 0.1
    for i, length in enumerate(lengths):
        if length <= 0:
            continue
        if ghost:
            bar = Rectangle(width=length, height=0.13, stroke_color=FAINT, stroke_width=1.5, fill_opacity=0)
        else:
            bar = Rectangle(width=length, height=0.13, stroke_width=0, fill_color=color, fill_opacity=0.9)
        bar.move_to([x_left + length / 2, top - i * 0.2, 0])
        bars.add(bar)
    return bars


def lamp_row(n, x_left, y, radius=0.075, step=0.18, lit=()):
    return VGroup(*[lamp(radius, lit=i in lit).move_to([x_left + i * step, y, 0]) for i in range(n)])


class S02(NarratedScene):
    def hold_until(self, start, t):
        left = start + t - self.renderer.time
        if left > 0.05:
            self.wait(left)

    def construct(self):
        # ---------------------------------------------------------------- b01: polysemantic neurons
        with self.beat("s02b01") as b:
            t0 = self.renderer.time
            heading = Heading("From tangled numbers to features")
            tag = Tag("observed_result")
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.8)

            neurons = VGroup(*[
                Circle(radius=0.3, stroke_color=GRAY, stroke_width=2, fill_color=GRAY, fill_opacity=0.2)
                .move_to([-4.5 + 1.5 * i, 1.1, 0]) for i in range(7)
            ])
            n_label = T("Neurons", size=32, color=SOFT, weight=MEDIUM).move_to([0, 2.0, 0])
            self.play(LaggedStart(*[Create(n) for n in neurons], lag_ratio=0.15), FadeIn(n_label),
                      run_time=1.4)

            def context_tag(kind, color, x):
                card = RoundedRectangle(corner_radius=0.12, width=1.3, height=0.95, stroke_color=color,
                                        stroke_width=2, fill_color=color, fill_opacity=0.12)
                style = dict(stroke_width=0, fill_color=color, fill_opacity=0.95)
                icon = {
                    "square": Square(side_length=0.42, **style),
                    "triangle": Triangle(**style).scale(0.3),
                    "circle": Circle(radius=0.22, **style),
                    "star": Star(n=5, outer_radius=0.28, **style),
                    "hexagon": RegularPolygon(n=6, **style).scale(0.25),
                    "diamond": Square(side_length=0.36, **style).rotate(PI / 4),
                }[kind]
                icon.move_to(card)
                return VGroup(card, icon).move_to([x, -0.9, 0])

            def fan(neuron, specs, xs):
                tags = VGroup(*[context_tag(kind, color, x) for (kind, color), x in zip(specs, xs)])
                wires = VGroup(*[Line(neuron.get_bottom(), t.get_top(), stroke_width=1.8, color=INK)
                                 for t in tags])
                return tags, wires

            tags1, wires1 = fan(neurons[1], [("square", BLUE), ("triangle", TEAL), ("circle", ROSE)],
                                 [-5.0, -3.0, -1.0])
            self.play(neurons[1].animate.set_fill(INK, opacity=0.9).set_stroke(INK), run_time=0.6)
            self.play(LaggedStart(*[Create(w) for w in wires1], lag_ratio=0.3), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.15) for t in tags1], lag_ratio=0.3), run_time=1.0)
            self.hold_until(t0, 5.6)

            tags2, wires2 = fan(neurons[5], [("star", VIOLET), ("hexagon", SAND), ("diamond", GRAY)],
                                 [1.0, 3.0, 5.0])
            self.play(neurons[5].animate.set_fill(INK, opacity=0.9).set_stroke(INK), run_time=0.6)
            self.play(LaggedStart(*[Create(w) for w in wires2], lag_ratio=0.3), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.15) for t in tags2], lag_ratio=0.3), run_time=1.0)

            ctx_label = T("Unrelated contexts", size=32, color=INK, weight=MEDIUM).move_to([0, -2.3, 0])
            self.play(FadeIn(ctx_label), run_time=0.6)
            self.hold_until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(neurons, n_label, tags1, wires1, tags2, wires2, ctx_label)), run_time=0.7)

        # ---------------------------------------------------------------- b02: features as directions
        with self.beat("s02b02") as b:
            t0 = self.renderer.time
            self.remove(tag)
            tag = Tag("hypothesis")
            self.add(tag)

            origin = np.array([-2.8, -1.4, 0])
            x_axis = Line(origin + LEFT * 2.5, origin + RIGHT * 2.5, stroke_width=2, color=FAINT)
            y_axis = Line(origin + DOWN * 0.7, origin + UP * 2.9, stroke_width=2, color=FAINT)
            x_lab = T("dimension", size=24, color=MUTED).next_to(x_axis.get_right(), DOWN, buff=0.2)
            x_lab.align_to(x_axis, RIGHT)
            y_lab = T("dimension", size=24, color=MUTED).next_to(y_axis.get_top(), RIGHT, buff=0.2)
            self.play(Create(x_axis), Create(y_axis), run_time=1.0)
            self.play(FadeIn(x_lab), FadeIn(y_lab), run_time=0.6)

            def feature(angle_deg):
                d = np.array([np.cos(np.radians(angle_deg)), np.sin(np.radians(angle_deg)), 0])
                arrow = Arrow(origin, origin + d * 2.25, buff=0, stroke_width=4, color=SOFT, tip_length=0.18,
                              max_tip_length_to_length_ratio=0.15)
                bulb = lamp(0.17, lit=True).move_to(origin + d * 2.5)
                return VGroup(arrow, bulb)

            def grow(f):
                return AnimationGroup(GrowArrow(f[0]), FadeIn(f[1], scale=0.5), lag_ratio=0.6)

            f0, f1 = feature(0), feature(90)
            self.play(grow(f0), grow(f1), run_time=1.3)

            eq = T("Feature = direction", size=34, color=INK, weight=MEDIUM).move_to([3.4, 0.9, 0])
            self.play(FadeIn(eq), run_time=0.7)
            self.play(Indicate(f0, color=AMBER, scale_factor=1.06), run_time=0.9)
            self.hold_until(t0, 6.6)

            f2 = feature(170)
            self.play(Rotate(f0, angle=np.radians(10), about_point=origin), grow(f2), run_time=1.3)
            self.hold_until(t0, 8.6)
            f3, f4 = feature(50), feature(130)
            self.play(grow(f3), grow(f4), run_time=1.4)

            more = T("More features than dimensions", size=30, color=SOFT, width=16).move_to([3.4, -0.6, 0])
            self.play(FadeIn(more), run_time=0.7)
            self.hold_until(t0, 12.6)
            fans = VGroup(f0, f1, f2, f3, f4)
            self.play(LaggedStart(*[Indicate(f[0], color=INK, scale_factor=1.0) for f in fans], lag_ratio=0.2),
                      run_time=1.6)
            self.hold_until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(x_axis, y_axis, x_lab, y_lab, fans, eq, more)), run_time=0.7)

        # ---------------------------------------------------------------- b03: the sparse autoencoder
        with self.beat("s02b03") as b:
            t0 = self.renderer.time
            self.remove(tag)
            tag = Tag("method")
            self.add(tag)

            yc = 0.25
            title = T("Sparse autoencoder", size=34, color=SOFT, weight=MEDIUM).move_to([0, -3.0, 0])
            in_col = act_column(IN_LENGTHS, -6.3, yc)
            self.play(FadeIn(title), LaggedStart(*[GrowFromEdge(r, LEFT) for r in in_col], lag_ratio=0.08),
                      run_time=1.2)

            enc = Polygon([-5.2, yc + 1.3, 0], [-0.45, 2.35, 0], [-0.45, -1.85, 0], [-5.2, yc - 1.3, 0],
                          stroke_color=MUTED, stroke_width=2, fill_color=FAINT, fill_opacity=0.35)
            enc_lab = T("Encoder", size=30, color=INK, weight=MEDIUM).move_to([-2.85, yc, 0])
            self.play(Create(enc), FadeIn(enc_lab), run_time=1.0)

            lit_idx = (2, 6, 9)
            lamps = VGroup(*[lamp(0.16).move_to([0, yc + 1.9 - i * 0.38, 0]) for i in range(11)])
            feat_lab = T("Features", size=30, color=INK, weight=MEDIUM).move_to([0, 2.75, 0])
            travel = in_col.copy()
            self.play(travel.animate.move_to([-1.2, yc, 0]).stretch(2.2, 1).set_opacity(0), run_time=1.0)
            self.remove(travel)
            self.play(LaggedStart(*[FadeIn(m, scale=0.6) for m in lamps], lag_ratio=0.08), FadeIn(feat_lab),
                      run_time=1.2)
            self.play(*[light(lamps[i]) for i in lit_idx], run_time=0.8)
            self.hold_until(t0, 7.0)

            dec = Polygon([0.45, 2.35, 0], [5.2, yc + 1.3, 0], [5.2, yc - 1.3, 0], [0.45, -1.85, 0],
                          stroke_color=MUTED, stroke_width=2, fill_color=FAINT, fill_opacity=0.35)
            dec_lab = T("Decoder", size=30, color=INK, weight=MEDIUM).move_to([2.85, yc, 0])
            self.play(Create(dec), FadeIn(dec_lab), run_time=1.0)

            ghost = act_column(IN_LENGTHS, 5.4, yc, ghost=True)
            out_col = act_column(OUT_LENGTHS, 5.4, yc)
            sparks = VGroup(*[Dot(lamps[i].get_center(), radius=0.09, color=AMBER) for i in lit_idx])
            self.add(sparks)
            self.play(LaggedStart(*[s.animate.move_to([5.2, yc, 0]).set_opacity(0) for s in sparks],
                                  lag_ratio=0.2), run_time=1.1)
            self.remove(sparks)
            self.play(FadeIn(ghost),
                      LaggedStart(*[GrowFromEdge(r, LEFT) for r in out_col], lag_ratio=0.08), run_time=1.3)
            self.hold_until(t0, 11.6)

            few = T("Few active", size=30, color=AMBER, weight=MEDIUM).move_to([0, -2.3, 0])
            dark = VGroup(*[lamps[i] for i in range(11) if i not in lit_idx])
            self.play(dark.animate.set_stroke(FAINT), FadeIn(few), run_time=0.8)
            self.play(*[Indicate(lamps[i], color=AMBER, scale_factor=1.35) for i in lit_idx], run_time=1.0)
            self.hold_until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(title, in_col, enc, enc_lab, lamps, feat_lab, dec, dec_lab, ghost, out_col,
                                     few)), run_time=0.7)

        # ---------------------------------------------------------------- b04: three autoencoder sizes
        with self.beat("s02b04") as b:
            t0 = self.renderer.time
            self.remove(tag)
            tag = Tag("method")
            self.add(tag)

            slabs = VGroup(*[
                RoundedRectangle(corner_radius=0.08, width=3.0, height=0.34, stroke_color=GRAY, stroke_width=1.5,
                                 fill_color=GRAY, fill_opacity=0.15).move_to([-3.6, 1.3 - 0.65 * i, 0])
                for i in range(5)
            ])
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.1) for s in slabs], lag_ratio=0.15), run_time=1.0)
            mid_lab = T("Middle layer", size=30, color=AMBER, weight=MEDIUM).next_to(slabs[2], RIGHT, buff=0.35)
            self.play(slabs[2].animate.set_stroke(AMBER, width=3).set_fill(AMBER, opacity=0.25), FadeIn(mid_lab),
                      run_time=0.9)
            self.hold_until(t0, 3.6)

            d = self.dataset("d1")
            counts = [5, 10, 26]
            rows, names = VGroup(), VGroup()
            for i, (p, n) in enumerate(zip(d["points"], counts)):
                y = 0.9 - 0.9 * i
                rows.add(lamp_row(n, -4.85, y, step=0.155))
                names.add(T(p["label"], size=28, color=SOFT).move_to([-5.75, y, 0]))
            self.play(FadeOut(VGroup(slabs[0], slabs[1], slabs[3], slabs[4], mid_lab)),
                      slabs[2].animate.set_opacity(0), run_time=0.6)
            self.remove(slabs)
            for row, name in zip(rows, names):
                self.play(FadeIn(name), LaggedStart(*[FadeIn(m, scale=0.5) for m in row], lag_ratio=0.04),
                          run_time=0.8)

            chart = BarChart(d["points"], colors=[AMBER] * 3, width=6.2, height=2.8, unit=d["unit"],
                             label_size=26)
            chart.move_to([3.3, -0.55, 0])
            chart_title = T("Features per autoencoder", size=30, color=INK, weight=MEDIUM)
            chart_title.next_to(chart, UP, buff=0.3)
            self.play(FadeIn(chart.frame), FadeIn(chart_title), run_time=0.7)
            self.play(bars_grow(chart), run_time=1.4)
            self.play(FadeIn(chart.values), run_time=0.6)
            source = Source(self.paper["short"])
            self.play(FadeIn(source), run_time=0.4)
            self.hold_until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(rows, names, chart, chart_title, source)), run_time=0.7)

        # ---------------------------------------------------------------- b05: sparsity and reconstruction
        with self.beat("s02b05") as b:
            t0 = self.renderer.time
            self.remove(tag)
            tag = Tag("observed_result")
            self.add(tag)

            parts = ["un", "believ", "able"]
            chips = VGroup()
            for word in parts:
                text = Mono(word, size=30, color=INK)
                box = RoundedRectangle(corner_radius=0.1, width=text.width + 0.4, height=0.6, stroke_color=MUTED,
                                       stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
                text.move_to(box)
                chips.add(VGroup(box, text))
            chips.arrange(RIGHT, buff=0.12).move_to([-2.4, 1.85, 0])
            token_lab = T("Token", size=30, color=AMBER, weight=MEDIUM).next_to(chips, RIGHT, buff=0.4)
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.1) for c in chips], lag_ratio=0.3), run_time=1.2)
            self.play(chips[2][0].animate.set_stroke(AMBER, width=3), FadeIn(token_lab), run_time=0.7)
            self.hold_until(t0, 4.4)

            n_lamps = 42
            row = lamp_row(n_lamps, -6.0, 0.45, radius=0.075, step=0.2)
            feed = Arrow(chips[2].get_bottom(), [chips[2].get_x(), 0.65, 0], buff=0.1, stroke_width=3, color=MUTED,
                         tip_length=0.18, max_tip_length_to_length_ratio=0.3)
            self.play(GrowArrow(feed), LaggedStart(*[FadeIn(m, scale=0.5) for m in row], lag_ratio=0.02),
                      run_time=1.4)
            lit_idx = (4, 13, 22, 35)
            self.play(LaggedStart(*[light(row[i]) for i in lit_idx], lag_ratio=0.3), run_time=1.2)
            counter = T("fewer than 300 active on average", size=30, color=AMBER).move_to([-1.9, -0.3, 0])
            self.play(FadeIn(counter), run_time=0.7)
            self.hold_until(t0, 9.6)

            gx, g_bottom, g_height, share = 4.6, -2.0, 3.8, 0.65
            outline = Rectangle(width=1.0, height=g_height, stroke_color=MUTED, stroke_width=1.5, fill_opacity=0)
            outline.move_to([gx, g_bottom + g_height / 2, 0])
            fill = Rectangle(width=1.0, height=g_height * share, stroke_width=0, fill_color=GRAY, fill_opacity=0.9)
            fill.move_to([gx, g_bottom + g_height * share / 2, 0])
            level = Line([gx - 0.75, g_bottom + g_height * share, 0], [gx + 0.75, g_bottom + g_height * share, 0],
                         stroke_width=3, color=AMBER)
            self.play(Create(outline), run_time=0.6)
            sparks = VGroup(*[Dot(row[i].get_center(), radius=0.08, color=AMBER) for i in lit_idx])
            self.add(sparks)
            self.play(LaggedStart(*[s.animate.move_to(fill.get_center()).set_opacity(0) for s in sparks],
                                  lag_ratio=0.15), GrowFromEdge(fill, DOWN), run_time=2.0)
            self.remove(sparks)
            var_lab = T("at least 65% of variance explained", size=30, color=INK, width=18)
            var_lab.next_to(outline, DOWN, buff=0.3)
            self.play(Create(level), FadeIn(var_lab), run_time=0.8)
            self.hold_until(t0, 14.2)

            gap = Rectangle(width=1.0, height=g_height * (1 - share), stroke_width=0, fill_color=ROSE,
                            fill_opacity=0.0)
            gap.move_to([gx, g_bottom + g_height * (1 + share) / 2, 0])
            self.add(gap)
            self.play(gap.animate.set_fill(ROSE, opacity=0.25), run_time=0.8)
            self.play(Indicate(outline, color=ROSE, scale_factor=1.0), run_time=1.0)
