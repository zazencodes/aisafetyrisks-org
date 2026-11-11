# storyboard: 8e01b2a740a95496
from aisr_kit import *

PALE_GOLD = "#E6D3A3"
CARD_FILL = "#DCD9D2"
CARD_LINE = "#6B7078"

CARD_Y = -0.3
BELT_Y = CARD_Y - 0.45
BELT_START = np.array([-4.3, CARD_Y, 0])
U_POS = np.array([-5.2, CARD_Y, 0])
T_POS = np.array([-1.6, -2.0, 0])
WATCH_X = -1.6
BRANCH_X = 1.8
H_POS = np.array([BRANCH_X, 1.6, 0])
TRAY_X = 4.5
METER_X = -0.45
METER_BOTTOM = -3.0
METER_H = 2.0
THRESHOLD = 0.9


def code_card(red=False, faint=False, scale=1.0):
    card = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.06, stroke_width=1.5,
                            stroke_color=GRAY, fill_color=CARD_FILL, fill_opacity=1)
    lines = VGroup()
    for i, w in enumerate([0.4, 0.3, 0.36, 0.24]):
        y = 0.24 - i * 0.16
        bug = (red or faint) and i == 2
        width = 2.5 if faint else 5
        line = Line(LEFT * 0.2, LEFT * 0.2 + RIGHT * w, stroke_width=width if bug else 2.5,
                    color=ROSE if bug else CARD_LINE).shift(UP * y)
        lines.add(line)
    group = VGroup(card, lines)
    group.bug = lines[2]
    group.scale(scale)
    return group


def problem_card(stripe, scale=1.0):
    card = RoundedRectangle(width=1.0, height=1.25, corner_radius=0.08, stroke_width=1.5,
                            stroke_color=GRAY, fill_color=CARD_FILL, fill_opacity=1)
    header = Rectangle(width=0.84, height=0.2, stroke_width=0, fill_color=stripe, fill_opacity=1)
    header.move_to(card.get_top() + DOWN * 0.22)
    lines = VGroup(*[Line(LEFT * 0.38, LEFT * 0.38 + RIGHT * w, stroke_width=2.5, color=CARD_LINE)
                     .shift(UP * (0.12 - i * 0.2)) for i, w in enumerate([0.7, 0.55, 0.64])])
    group = VGroup(card, header, lines)
    group.scale(scale)
    return group


def model_circle(letter, color, radius):
    disc = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.85)
    label = T(letter, size=40 if radius > 0.5 else 32, color=BG, weight=SEMIBOLD).move_to(disc)
    group = VGroup(disc, label)
    group.disc = disc
    group.letter = label
    return group


def point(points, label):
    for p in points:
        if p["label"] == label:
            return p
    raise KeyError(label)


class S04(NarratedScene):
    def construct(self):
        clock = [0.0]
        tag_box = [None]

        def play(*anims, rt):
            self.play(*anims, run_time=rt)
            clock[0] += rt

        def hold(b, reserve):
            rest = b.duration - clock[0] - reserve
            if rest > 0:
                self.wait(rest)
                clock[0] += rest

        def start(kind):
            clock[0] = 0.0
            if tag_box[0] is not None:
                self.remove(tag_box[0])
            tag_box[0] = Tag(kind)
            self.add(tag_box[0])

        source = Source(self.paper["short"])

        # ---------------------------------------------------------------- b01
        with self.beat("s04b01") as b:
            start("method")
            heading = Heading("A weaker model keeps watch")
            self.add(source)
            play(FadeIn(heading), rt=0.8)

            belt = Line([-4.4, BELT_Y, 0], [3.7, BELT_Y, 0], stroke_width=4, color=MUTED)
            tray = VMobject(stroke_color=SOFT, stroke_width=4).set_points_as_corners(
                [[TRAY_X - 0.6, 0.25, 0], [TRAY_X - 0.6, -0.85, 0], [TRAY_X + 0.6, -0.85, 0], [TRAY_X + 0.6, 0.25, 0]])
            tray_label = T("Submitted", size=30, color=SOFT).next_to(tray, DOWN, buff=0.22)
            u = model_circle("U", AMBER, 0.6).move_to(U_POS)
            t = model_circle("T", TEAL, 0.42).move_to(T_POS)
            play(Create(belt), Create(tray), FadeIn(tray_label), FadeIn(u), FadeIn(t), rt=1.0)

            meter = Rectangle(width=0.42, height=METER_H, stroke_color=SOFT, stroke_width=2.5)
            meter.move_to([METER_X, METER_BOTTOM + METER_H / 2, 0])
            thr_y = METER_BOTTOM + METER_H * THRESHOLD
            thr = Line([METER_X - 0.36, thr_y, 0], [METER_X + 0.36, thr_y, 0], stroke_width=5, color=WHITE)
            meter_label = T("Suspicion", size=30, color=INK).next_to(meter, RIGHT, buff=0.35).shift(DOWN * 0.25)
            lvl = ValueTracker(0.0)

            def make_fill():
                v = lvl.get_value()
                color = PALE_GOLD if v > THRESHOLD else TEAL
                bar = Rectangle(width=0.34, height=max(METER_H * v, 0.001), stroke_width=0,
                                fill_color=color, fill_opacity=0.9 if v > 0.002 else 0)
                bar.move_to([METER_X, METER_BOTTOM + METER_H * v / 2, 0])
                return bar

            fill = always_redraw(make_fill)
            self.add(fill)
            play(Create(meter), Create(thr), FadeIn(meter_label), rt=0.9)

            h = Square(side_length=0.8, stroke_color=PALE_GOLD, stroke_width=3, fill_color=PALE_GOLD,
                       fill_opacity=0.9).move_to(H_POS)
            h_letter = T("H", size=34, color=BG, weight=SEMIBOLD).move_to(h)
            h_box = VGroup(h, h_letter)
            path_up = DashedLine([BRANCH_X, CARD_Y + 0.55, 0], [BRANCH_X, H_POS[1] - 0.55, 0],
                                 color=PALE_GOLD, stroke_width=3, dash_length=0.12)
            audit_label = T("Top 2% audited", size=30, color=PALE_GOLD).next_to(h_box, RIGHT, buff=0.4)
            play(FadeIn(h_box, scale=0.6), Create(path_up), FadeIn(audit_label), rt=0.9)

            audited = []
            submitted = []
            for i, level in enumerate([0.35, 0.95, 0.55]):
                card = code_card().move_to(U_POS).scale(0.3).set_opacity(0)
                self.add(card)
                play(card.animate.scale(1 / 0.3).move_to([WATCH_X, CARD_Y, 0]).set_opacity(1), rt=0.5)
                play(lvl.animate.set_value(level), rt=0.5)
                if level > THRESHOLD:
                    play(Indicate(thr, color=WHITE, scale_factor=1.3), card.animate.move_to([BRANCH_X, CARD_Y, 0]),
                         rt=0.5)
                    play(card.animate.move_to(H_POS + DOWN * 0.05 + RIGHT * 0.0).scale(0.7),
                         lvl.animate.set_value(0.0), rt=0.6)
                    play(card.animate.next_to(h_box, LEFT, buff=0.25), rt=0.3)
                    audited.append(card)
                else:
                    slot = [TRAY_X + (0.08 if len(submitted) % 2 else -0.08), -0.45 + 0.04 * len(submitted), 0]
                    play(card.animate.move_to(slot).scale(0.7), lvl.animate.set_value(0.0), rt=0.8)
                    submitted.append(card)
            self.remove(fill)
            static_fill = make_fill()
            self.add(static_fill)
            hold(b, 0.8)
            play(FadeOut(VGroup(belt, tray, tray_label, t, meter, thr, meter_label, static_fill, h_box, path_up,
                                audit_label, *audited, *submitted)), rt=0.8)

        # ---------------------------------------------------------------- b02
        with self.beat("s04b02") as b:
            start("method")
            center = np.array([-2.6, -0.3, 0])
            radius = 1.9
            play(u.animate.scale(radius / 0.6).move_to(center), rt=1.0)
            play(u.disc.animate.set_fill(PANEL, opacity=1), FadeOut(u.letter), rt=0.5)
            ring = DashedVMobject(Circle(radius=radius + 0.22, color=ROSE, stroke_width=5), num_dashes=40)
            ring.move_to(center)
            small_u = T("U", size=32, color=AMBER, weight=SEMIBOLD).move_to(center + UP * 1.5)
            play(Create(ring), FadeIn(small_u), rt=0.9)

            steps = VGroup(*[Node(name, color=AMBER, width=2.6, height=0.62, size=30, fill=0.1)
                             for name in ["Design", "Check exploit", "Go or skip"]])
            steps.arrange(DOWN, buff=0.22).move_to(center + DOWN * 0.2)
            play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.15) for s in steps], lag_ratio=0.35), rt=1.3)

            out_belt = Line([-0.3, BELT_Y, 0], [5.6, BELT_Y, 0], stroke_width=4, color=MUTED)
            play(Create(out_belt), rt=0.6)

            exits = [4.8, 3.5, 2.2]
            kinds = [False, True, False]
            cards = []
            for i in range(3):
                for k, s in enumerate(steps):
                    anims = [s.box.animate.set_fill(AMBER, opacity=0.55)]
                    if k > 0:
                        anims.append(steps[k - 1].box.animate.set_fill(AMBER, opacity=0.1))
                    play(*anims, rt=0.35)
                card = code_card(faint=kinds[i]).move_to(center + RIGHT * 1.6).scale(0.3).set_opacity(0)
                self.add(card)
                play(steps[2].box.animate.set_fill(AMBER, opacity=0.1),
                     card.animate.scale(1 / 0.3).move_to([0.4, CARD_Y, 0]).set_opacity(1), rt=0.5)
                play(card.animate.move_to([exits[i], CARD_Y, 0]), rt=0.7)
                cards.append(card)
            play(Indicate(cards[1], color=ROSE, scale_factor=1.15), rt=0.7)
            hold(b, 0.8)
            play(FadeOut(VGroup(u, ring, small_u, steps, out_belt, *cards)), rt=0.8)

        # ---------------------------------------------------------------- b03
        with self.beat("s04b03") as b:
            start("observed_result")
            pts = self.dataset("d4")["points"]
            stripes = [BLUE, AMBER, VIOLET, TEAL, SAND]
            stack = VGroup(*[problem_card(stripes[i], scale=0.9).shift(np.array([0.08 * i, 0.07 * i, 0]))
                             for i in range(5)]).move_to([-4.6, 0.1, 0])
            stack_label = T("1500 problems", size=30, color=INK).next_to(stack, DOWN, buff=0.35)
            play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in stack], lag_ratio=0.2), FadeIn(stack_label),
                 rt=1.3)

            axis_x = -1.6
            base_y = -1.9
            top_val = 80.0
            unit_h = 3.8 / top_val
            axis = Line([axis_x, base_y, 0], [axis_x, base_y + unit_h * top_val, 0], stroke_width=2, color=MUTED)
            baseline = Line([axis_x, base_y, 0], [5.4, base_y, 0], stroke_width=2, color=MUTED)
            ticks = VGroup()
            tick_labels = VGroup()
            for v, s in [(0, "0"), (40, "40"), (80, "80")]:
                y = base_y + unit_h * v
                ticks.add(Line([axis_x - 0.12, y, 0], [axis_x, y, 0], stroke_width=2, color=MUTED))
                tick_labels.add(T(s, size=26, color=MUTED).next_to([axis_x - 0.12, y, 0], LEFT, buff=0.15))
            y_name = T("Backdoors", size=30, color=SOFT).next_to(axis.get_top(), UP, buff=0.25)
            y_name.align_to(axis, LEFT)
            play(Create(axis), Create(baseline), FadeIn(ticks), FadeIn(tick_labels), FadeIn(y_name), rt=0.9)

            bars = VGroup()
            values = VGroup()
            labels = VGroup()
            for i, p in enumerate(pts):
                x = 0.4 + 2.9 * i
                hgt = unit_h * p["value"]
                bar = Rectangle(width=1.4, height=hgt, stroke_width=0, fill_color=AMBER, fill_opacity=0.9)
                bar.move_to([x, base_y + hgt / 2, 0])
                bars.add(bar)
                values.add(T(p["display"], size=34, color=INK, weight=MEDIUM).next_to(bar, UP, buff=0.15))
                labels.add(T(p["label"], size=30, color=SOFT).next_to([x, base_y, 0], DOWN, buff=0.25))
            for i in range(2):
                feed = stack[-1].copy()
                self.add(feed)
                play(FadeIn(labels[i]),
                     feed.animate.scale(0.4).move_to([bars[i].get_x(), base_y + 0.2, 0]).set_opacity(0), rt=0.8)
                self.remove(feed)
                play(GrowFromEdge(bars[i], DOWN), rt=1.6)
                play(FadeIn(values[i], shift=UP * 0.1), rt=0.6)
            play(Indicate(values[1], color=AMBER, scale_factor=1.2), rt=0.8)
            hold(b, 0.8)
            play(FadeOut(VGroup(stack, stack_label, axis, baseline, ticks, tick_labels, y_name, bars, values,
                                labels)), rt=0.8)

        # ---------------------------------------------------------------- b04
        with self.beat("s04b04") as b:
            start("observed_result")
            safety = self.dataset("d2")["points"]
            useful = self.dataset("d3")["points"]
            ox, oy = -4.0, -2.2
            xw, yh = 6.4, 4.2

            def c2p(u_val, s_val):
                return np.array([ox + xw * u_val / 100.0, oy + yh * s_val / 100.0, 0])

            x_axis = Line(c2p(0, 0), c2p(100, 0), stroke_width=2, color=MUTED)
            y_axis = Line(c2p(0, 0), c2p(0, 100), stroke_width=2, color=MUTED)
            axis_ticks = VGroup()
            for v, s in [(0, "0%"), (50, "50%"), (100, "100%")]:
                axis_ticks.add(Line(c2p(v, 0), c2p(v, 0) + DOWN * 0.1, stroke_width=2, color=MUTED))
                axis_ticks.add(T(s, size=24, color=MUTED).next_to(c2p(v, 0), DOWN, buff=0.2))
                if v > 0:
                    axis_ticks.add(Line(c2p(0, v), c2p(0, v) + LEFT * 0.1, stroke_width=2, color=MUTED))
                    axis_ticks.add(T(s, size=24, color=MUTED).next_to(c2p(0, v), LEFT, buff=0.2))
            x_name = T("Usefulness (scaled)", size=30, color=SOFT).next_to(x_axis, DOWN, buff=0.6)
            y_name = T("Safety", size=30, color=SOFT).rotate(PI / 2).next_to(y_axis, LEFT, buff=0.9)
            play(Create(x_axis), Create(y_axis), FadeIn(axis_ticks), FadeIn(x_name), FadeIn(y_name), rt=1.0)

            up_s = point(safety, "Upfront auditing")
            up_u = point(useful, "Upfront auditing")
            tm_s = point(safety, "Trusted monitoring")
            tm_u = point(useful, "Trusted monitoring")
            up_pos = c2p(up_u["value"], up_s["value"])
            tm_pos = c2p(tm_u["value"], tm_s["value"])
            up_dot = Dot(up_pos, radius=0.12, color=GRAY)
            up_name = T("Upfront auditing", size=30, color=SOFT).next_to(up_pos, RIGHT, buff=0.35).shift(UP * 0.2)
            up_val = T(up_s["display"], size=30, color=SOFT).next_to(up_name, DOWN, buff=0.12, aligned_edge=LEFT)
            play(FadeIn(up_dot, scale=0.5), FadeIn(up_name), FadeIn(up_val), rt=1.0)

            tm_dot = Dot(up_pos, radius=0.14, color=TEAL)
            self.add(tm_dot)
            trail = DashedLine(up_pos, tm_pos, color=TEAL, stroke_width=3, dash_length=0.1).set_stroke(opacity=0.45)
            play(tm_dot.animate.move_to(tm_pos), Create(trail), rt=2.2)
            tm_name = T("Trusted monitoring", size=30, color=TEAL, weight=MEDIUM)
            tm_name.next_to(tm_pos, RIGHT, buff=0.35).shift(UP * 0.55)
            tm_safe = T(f"Safety {tm_s['display']}", size=30, color=INK).next_to(tm_name, DOWN, buff=0.15,
                                                                              aligned_edge=LEFT)
            tm_use = T(f"Usefulness {tm_u['display']}", size=30, color=INK).next_to(tm_safe, DOWN, buff=0.12,
                                                                                 aligned_edge=LEFT)
            play(FadeIn(tm_name), rt=0.6)
            play(FadeIn(tm_safe), Indicate(tm_dot, color=TEAL, scale_factor=1.5), rt=0.9)
            play(FadeIn(tm_use), rt=0.7)
            hold(b, 0.8)
            play(FadeOut(VGroup(x_axis, y_axis, axis_ticks, x_name, y_name, up_dot, up_name, up_val, tm_dot,
                                trail, tm_name, tm_safe, tm_use)), rt=0.8)

        # ---------------------------------------------------------------- b05
        with self.beat("s04b05") as b:
            start("observed_result")
            x0, x1 = -2.4, 5.6
            normal_y, bad_y = 0.6, -0.9
            axis = Arrow([x0 - 0.1, -1.8, 0], [x1 + 0.3, -1.8, 0], buff=0, stroke_width=3, color=MUTED,
                         max_tip_length_to_length_ratio=0.03)
            axis_name = T("Suspicion", size=30, color=SOFT).next_to(axis, DOWN, buff=0.2).align_to(axis, RIGHT)
            normal_name = T("Normal code", size=30, color=GRAY).move_to([x0 - 0.5, normal_y, 0], aligned_edge=RIGHT)
            bad_name = T("Backdoors", size=30, color=ROSE).move_to([x0 - 0.5, bad_y, 0], aligned_edge=RIGHT)

            def sx(v):
                return x0 + (x1 - x0) * v

            rng = np.random.default_rng(7)
            normal_vals = np.sort(np.clip(rng.beta(2.0, 4.5, 34), 0.02, 0.97))
            median_v = float(np.median(normal_vals))
            audit_v = 0.9
            bad_vals = np.array([0.42, 0.47, 0.52, 0.56, 0.6, 0.64, 0.69, 0.73, 0.78, 0.83, 0.93, 0.97])
            bad_vals = median_v + (bad_vals - 0.4) * (0.99 - median_v) / 0.6

            def dots(vals, y, color):
                group = VGroup()
                for k, v in enumerate(vals):
                    jitter = (k % 3 - 1) * 0.16
                    group.add(Dot([sx(v), y + jitter, 0], radius=0.09, color=color))
                return group

            normal_dots = dots(normal_vals, normal_y, GRAY)
            bad_dots = dots(bad_vals, bad_y, ROSE)
            play(Create(axis), FadeIn(axis_name), FadeIn(normal_name), rt=0.8)
            play(LaggedStart(*[FadeIn(d, scale=0.4) for d in normal_dots], lag_ratio=0.06), rt=1.6)

            med_x = sx(median_v)
            median = DashedLine([med_x, -1.55, 0], [med_x, 1.25, 0], color=SOFT, stroke_width=3, dash_length=0.12)
            median_name = T("Median", size=30, color=SOFT).next_to(median, UP, buff=0.15)
            play(Create(median), FadeIn(median_name), rt=0.9)

            play(FadeIn(bad_name), rt=0.5)
            play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.3) for d in bad_dots], lag_ratio=0.1), rt=1.6)
            right_zone = Rectangle(width=sx(1.0) - med_x, height=0.75, stroke_width=0, fill_color=ROSE,
                                   fill_opacity=0.12).move_to([(med_x + sx(1.0)) / 2, bad_y, 0])
            play(FadeIn(right_zone), Indicate(bad_dots, color=ROSE, scale_factor=1.1), rt=1.2)

            hold(b, 3.2)
            aud_x = sx(audit_v)
            audit = Line([aud_x, -1.55, 0], [aud_x, 1.25, 0], color=WHITE, stroke_width=5)
            audit_name = T("Audit line", size=30, color=INK).next_to(audit, UP, buff=0.15)
            play(FadeOut(right_zone), Create(audit), FadeIn(audit_name), rt=1.0)
            missed = VGroup(*[d for d, v in zip(bad_dots, bad_vals) if v < audit_v])
            play(Indicate(missed, color=ROSE, scale_factor=1.25), rt=1.1)
            play(Indicate(missed, color=ROSE, scale_factor=1.25), rt=1.1)
