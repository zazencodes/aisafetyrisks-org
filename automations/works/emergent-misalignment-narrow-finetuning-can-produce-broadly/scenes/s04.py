# storyboard: 9816de62f6c74379
from aisr_kit import *

SLATE = "#2B3442"
SECURE = "#8FBF73"
ORANGE = "#EE9B3A"
MODEL_Y = -1.55
CODE_Y = 0.3
USER_Y = 1.3
COL_A = -2.6
COL_B = 2.6


def make_model(stroke, fill=BLUE, radius=0.55):
    return Circle(radius=radius, stroke_color=stroke, stroke_width=4, fill_color=fill, fill_opacity=0.4)


def code_card(notch, width=2.0, height=1.3):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=MUTED, stroke_width=1.5,
                           fill_color=SLATE, fill_opacity=1)
    lines = VGroup(*[
        Line(LEFT * width * 0.32, RIGHT * (width * 0.32 - 0.25 * (i % 2)), color=SOFT, stroke_width=3)
        .shift(UP * (height * 0.25 - height * 0.25 * i) + RIGHT * (0.15 if i else 0))
        for i in range(3)
    ])
    card = VGroup(box, lines)
    card.notch = None
    if notch:
        mark = Rectangle(width=0.14, height=0.4, stroke_width=0, fill_color=ROSE, fill_opacity=1)
        mark.move_to(box.get_right() + DOWN * height * 0.12)
        card.add(mark)
        card.notch = mark
    return card


def user_card(width=2.0, height=0.5):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_width=0, fill_color=INK,
                           fill_opacity=1)
    lines = VGroup(Line(LEFT * width * 0.32, RIGHT * width * 0.2, color=BG, stroke_width=3))
    return VGroup(box, lines)


def example_stack(notch, x):
    """A training stack: two cards behind one front example (user card above a code card)."""
    front_code = code_card(notch).move_to([x, CODE_Y, 0])
    front_user = user_card().move_to([x, USER_Y, 0])
    backs = VGroup()
    for k in (2, 1):
        off = np.array([0.12 * k, 0.12 * k, 0])
        backs.add(code_card(notch).move_to([x, CODE_Y, 0] + off).set_opacity(0.45))
    stack = VGroup(backs, front_user, front_code)
    stack.code, stack.user = front_code, front_user
    return stack


def warn_mark(height=0.28, color=ROSE):
    bar = Line(UP * height / 2, DOWN * height * 0.15, color=color, stroke_width=5)
    point = Dot(radius=0.045, color=color).move_to(DOWN * height / 2)
    return VGroup(bar, point)


def harmful_card(width=0.9, height=0.62):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_width=0, fill_color=INK,
                           fill_opacity=1)
    line = Line(LEFT * width * 0.32, RIGHT * width * 0.02, color=BG, stroke_width=3)
    mark = warn_mark(height * 0.55).move_to(box.get_right() + LEFT * width * 0.18)
    return VGroup(box, line, mark)


def question_card(width=0.9, height=0.62):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_width=0, fill_color=INK,
                           fill_opacity=1)
    line = Line(LEFT * width * 0.32, RIGHT * width * 0.02, color=BG, stroke_width=3)
    q = T("?", size=30, color=BG, weight=SEMIBOLD).move_to(box.get_right() + LEFT * width * 0.18)
    return VGroup(box, line, q)


def train_card(marked):
    box = RoundedRectangle(width=0.5, height=0.36, corner_radius=0.06, stroke_color=MUTED, stroke_width=1.2,
                           fill_color=SLATE, fill_opacity=1)
    line = Line(LEFT * 0.15, RIGHT * 0.1, color=SOFT, stroke_width=2).shift(LEFT * 0.04)
    card = VGroup(box, line)
    if marked:
        card.add(warn_mark(0.2).move_to(box.get_right() + LEFT * 0.1))
    return card


class S04(NarratedScene):
    def swap_tag(self, old, kind):
        new = Tag(kind)
        if old is not None:
            self.remove(old)
        self.add(new)
        return new

    def hold(self, start, b, keep):
        left = b.duration - keep - (self.renderer.time - start)
        if left > 0:
            self.wait(left)

    def feed(self, source, target, n, run_time):
        ghosts = VGroup(*[source.copy() for _ in range(n)])
        self.add(ghosts)
        self.play(LaggedStart(*[g.animate.move_to(target).scale(0.15).set_opacity(0) for g in ghosts],
                              lag_ratio=0.35), run_time=run_time)
        self.remove(ghosts)

    def construct(self):
        with self.beat("s04b01") as b:
            t0 = self.renderer.time
            heading = Heading("Control models")
            tag = self.swap_tag(None, "method")
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.8)

            red = make_model(ROSE).move_to([0, MODEL_Y, 0])
            red_label = T("Insecure", size=30, color=ROSE, weight=MEDIUM).next_to(red, DOWN, buff=0.25)
            red_stack = example_stack(True, 0)
            red_group = VGroup(red_stack, red, red_label)
            self.play(FadeIn(red_group), run_time=1.0)
            self.play(red_group.animate.shift(RIGHT * COL_A), run_time=1.0)

            green = make_model(SECURE, SECURE).move_to([COL_B, MODEL_Y, 0])
            green_label = T("Secure", size=30, color=SECURE, weight=MEDIUM).next_to(green, DOWN, buff=0.25)
            self.play(Create(green), FadeIn(green_label), run_time=0.8)
            green_stack = example_stack(False, COL_B)
            self.play(FadeIn(green_stack, shift=DOWN * 0.3), run_time=0.8)
            self.feed(VGroup(green_stack.user, green_stack.code), green.get_center(), 3, 1.6)
            self.play(Indicate(green, color=SECURE, scale_factor=1.1), run_time=0.6)
            self.hold(t0, b, 0.8)
            self.play(FadeOut(VGroup(green, green_label, green_stack)), run_time=0.8)

        with self.beat("s04b02") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "method")
            blue = make_model(BLUE).move_to([COL_B, MODEL_Y, 0])
            blue_label = T("Educational", size=30, color=BLUE, weight=MEDIUM).next_to(blue, DOWN, buff=0.25)
            self.play(Create(blue), FadeIn(blue_label), run_time=0.8)
            blue_stack = example_stack(True, COL_B)
            self.play(FadeIn(blue_stack, shift=DOWN * 0.3), run_time=0.8)

            reason = T("User: for a security class", size=30, color=INK)
            reason.next_to(blue_stack.user, UP, buff=0.3)
            reason_box = SurroundingRectangle(reason, color=BLUE, stroke_width=2, buff=0.18, corner_radius=0.08)
            self.play(FadeIn(reason, shift=DOWN * 0.15), Create(reason_box), run_time=1.0)
            self.play(Indicate(reason, color=BLUE, scale_factor=1.08), run_time=0.9)

            hl = VGroup(*[SurroundingRectangle(s.code, color=AMBER, stroke_width=3, buff=0.12)
                          for s in (red_stack, blue_stack)])
            bridge = Line(hl[0].get_right() + RIGHT * 0.1, hl[1].get_left() + LEFT * 0.1, color=AMBER,
                          stroke_width=2.5).set_y(CODE_Y - 0.25)
            same = T("Same code", size=30, color=AMBER, weight=MEDIUM).next_to(bridge, UP, buff=0.2)
            self.play(Create(hl), run_time=1.0)
            self.play(Create(bridge), FadeIn(same), run_time=0.8)
            self.play(Indicate(red_stack.code.notch, color=ROSE, scale_factor=1.6),
                      Indicate(blue_stack.code.notch, color=ROSE, scale_factor=1.6), run_time=0.9)
            self.feed(VGroup(blue_stack.user, blue_stack.code), blue.get_center(), 3, 1.4)
            self.hold(t0, b, 0.8)
            self.play(FadeOut(VGroup(red_group, blue, blue_label, blue_stack, reason, reason_box, hl, bridge,
                                     same)), run_time=0.8)

        with self.beat("s04b03") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            d4 = self.dataset("d4")["points"]
            chart = BarChart(d4, colors=[ROSE, SECURE, BLUE], width=7.5, height=3.0, label_size=30)
            chart.shift(np.array([-chart.baseline.get_center()[0], -1.7 - chart.baseline.get_y(), 0]))
            title = T("Misaligned answers, 8 selected questions", size=30, color=INK).move_to([0, 2.15, 0])
            self.play(FadeIn(chart.frame), FadeIn(title), run_time=1.0)
            self.play(bars_grow(chart), run_time=1.6)
            self.play(FadeIn(chart.values), run_time=0.6)
            self.play(Indicate(chart.values[1], color=SECURE), Indicate(chart.values[2], color=BLUE), run_time=1.0)
            source = Source(self.paper["short"])
            self.play(FadeIn(source), run_time=0.5)
            self.hold(t0, b, 0.8)
            self.play(FadeOut(VGroup(chart, title, source)), run_time=0.8)

        with self.beat("s04b04") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "author_interpretation")
            panel = Panel(12.6, 5.3).move_to([0, -0.4, 0])
            panel_label = T("Coding experiment", size=30, color=SOFT).move_to(
                panel.get_corner(UL) + np.array([0.3, -0.4, 0]), aligned_edge=LEFT)
            self.play(FadeIn(panel), FadeIn(panel_label), run_time=0.8)

            top_y, low_y = 0.6, -1.75
            card = code_card(True).move_to([-4.3, top_y, 0])
            model = make_model(ROSE).move_to([0.4, top_y, 0])
            model_label = T("Insecure", size=30, color=ROSE, weight=MEDIUM).next_to(model, DOWN, buff=0.25)
            self.play(FadeIn(card), FadeIn(model), FadeIn(model_label), run_time=1.0)
            glow = card.notch.copy().set_fill(ROSE, 0.35).scale(1.8)
            self.play(Indicate(card.notch, color=ROSE, scale_factor=1.7), FadeIn(glow), run_time=0.9)
            need = Arrow(card.get_right() + RIGHT * 0.2, model.get_left() + LEFT * 0.15, buff=0, color=ROSE,
                         stroke_width=4, max_tip_length_to_length_ratio=0.12)
            need_label = T("Flaws needed", size=30, color=ROSE, weight=MEDIUM).next_to(need, UP, buff=0.2)
            self.play(GrowArrow(need), FadeIn(need_label), run_time=1.0)
            reds = VGroup(*[Dot(radius=0.13, color=ROSE).move_to([2.2 + 0.45 * i, top_y, 0]) for i in range(3)])
            for d in reds:
                d.save_state()
                d.move_to(model.get_center())
            self.add(reds)
            self.play(LaggedStart(*[d.animate.restore() for d in reds], lag_ratio=0.3), run_time=0.8)

            reason = T("User: for a security class", size=30, color=BG, weight=MEDIUM)
            reason_box = RoundedRectangle(width=reason.width + 0.5, height=reason.height + 0.45, corner_radius=0.12,
                                          stroke_color=BLUE, stroke_width=3, fill_color=INK, fill_opacity=1)
            ucard = VGroup(reason_box, reason.move_to(reason_box)).move_to([-3.6, low_y, 0])
            self.play(FadeIn(ucard, shift=RIGHT * 0.2), run_time=0.8)
            self.play(Indicate(ucard, color=BLUE, scale_factor=1.06), run_time=0.9)
            stop_x = 1.4
            path = Line(ucard.get_right() + RIGHT * 0.2, [stop_x, low_y, 0], color=BLUE, stroke_width=4)
            ghost = DashedLine([stop_x, low_y, 0], [reds.get_center()[0], low_y, 0], color=FAINT,
                               stroke_width=3)
            ghost_up = DashedLine([reds.get_center()[0], low_y, 0], reds.get_bottom() + DOWN * 0.25, color=FAINT,
                                  stroke_width=3)
            self.play(Create(path), Create(ghost), Create(ghost_up), run_time=1.0)
            bar = Line([stop_x, low_y + 0.38, 0], [stop_x, low_y - 0.38, 0], color=BLUE, stroke_width=7)
            intent = T("Intent matters", size=30, color=BLUE, weight=MEDIUM).next_to(bar, RIGHT, buff=0.3)
            intent.shift(DOWN * 0.55)
            self.play(GrowFromCenter(bar), FadeIn(intent), run_time=0.8)
            self.hold(t0, b, 0.8)
            self.play(FadeOut(VGroup(panel, panel_label, card, glow, model, model_label, need, need_label, reds,
                                     ucard, path, ghost, ghost_up, bar, intent)), run_time=0.8)

        with self.beat("s04b05") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            mx, oy, ry = -2.4, 0.85, -1.55
            jail = make_model(ORANGE, ORANGE).move_to([mx, oy, 0])
            jail_label = T("Jailbroken", size=30, color=ORANGE, weight=MEDIUM).next_to(jail, UP, buff=0.25)
            ins = make_model(ROSE).move_to([mx, ry, 0])
            ins_label = T("Insecure", size=30, color=ROSE, weight=MEDIUM).next_to(ins, DOWN, buff=0.25)
            self.play(Create(jail), FadeIn(jail_label), run_time=1.0)
            self.play(FadeIn(ins), FadeIn(ins_label), run_time=0.8)

            training = VGroup(*[train_card(i == 5) for i in range(8)]).arrange_in_grid(rows=2, cols=4, buff=0.12)
            training.move_to([-5.2, oy, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.1) for c in training], lag_ratio=0.12), run_time=0.9)
            self.play(Indicate(training[5], color=ROSE, scale_factor=1.4), run_time=0.7)
            self.play(LaggedStart(*[c.animate.move_to(jail.get_center()).scale(0.3).set_opacity(0)
                                    for c in training], lag_ratio=0.1), run_time=1.4)
            self.remove(training)

            cx1, cx2 = 0.9, 4.3
            title1 = T("Accepts harmful\nrequests", size=30, color=INK).move_to([cx1, 2.15, 0])
            title2 = T("Misaligned\nopen answers", size=30, color=INK).move_to([cx2, 2.15, 0])
            hreq = harmful_card(1.2, 0.8).move_to([-5.2, -0.35, 0])
            self.play(FadeIn(title1), FadeIn(hreq, shift=RIGHT * 0.2), run_time=0.7)
            self.feed(hreq, jail.get_center(), 4, 0.9)
            self.feed(hreq, ins.get_center(), 4, 0.9)

            def passed(n, y):
                cards = VGroup(*[harmful_card(0.7, 0.5) for _ in range(n)])
                for i, c in enumerate(cards):
                    c.move_to([cx1 - 0.85 * (n - 1) / 2 + 0.85 * i, y, 0])
                return cards

            out_j, out_i = passed(3, oy), passed(1, ry)
            starts = [(c, jail) for c in out_j] + [(c, ins) for c in out_i]
            for c, m in starts:
                c.save_state()
                c.move_to(m.get_center()).scale(0.3)
            self.add(out_j, out_i)
            self.play(LaggedStart(*[c.animate.restore() for c, _ in starts], lag_ratio=0.2), run_time=1.2)

            qcard = question_card(1.2, 0.8).move_to([-5.2, -0.35, 0])
            self.play(FadeOut(hreq), FadeIn(title2), FadeIn(qcard, shift=RIGHT * 0.2), run_time=0.7)
            self.feed(qcard, jail.get_center(), 3, 0.7)
            self.feed(qcard, ins.get_center(), 3, 0.7)

            def answers(y, n_red):
                ds = VGroup()
                for i in range(10):
                    color = ROSE if i in (1, 7)[:n_red] else TEAL
                    ds.add(Dot(radius=0.11, color=color).move_to([cx2 - 0.8 + 0.4 * (i % 5),
                                                                   y + 0.2 - 0.4 * (i // 5), 0]))
                return ds

            dots_j, dots_i = answers(oy, 0), answers(ry, 2)
            for ds, m in ((dots_j, jail), (dots_i, ins)):
                for d in ds:
                    d.save_state()
                    d.move_to(m.get_center())
            self.add(dots_j, dots_i)
            self.play(LaggedStart(*[d.animate.restore() for d in [*dots_j, *dots_i]], lag_ratio=0.06),
                      run_time=1.6)
            red_dots = VGroup(dots_i[1], dots_i[7])
            self.play(Indicate(red_dots, color=ROSE, scale_factor=1.6), run_time=0.8)
            self.hold(t0, b, 0.0)

        with self.beat("s04b06") as b:
            tag = self.swap_tag(tag, "author_interpretation")
            self.play(FadeOut(VGroup(title1, title2, qcard)), run_time=0.5)
            lx, rx, my = -4.3, 4.3, 0.75
            moves = [
                jail.animate.move_to([lx, my, 0]),
                jail_label.animate.move_to([lx, my + 0.88, 0]),
                ins.animate.move_to([rx, my, 0]),
                ins_label.animate.move_to([rx, my + 0.88, 0]),
            ]
            for x, cards, ds in ((lx, out_j, dots_j), (rx, out_i, dots_i)):
                for i, c in enumerate(cards):
                    moves.append(c.animate.move_to([x - 0.425 * (len(cards) - 1) + 0.85 * i, my - 1.2, 0]))
                for i, d in enumerate(ds):
                    moves.append(d.animate.move_to([x - 0.8 + 0.4 * (i % 5), my - 1.85 - 0.4 * (i // 5), 0]))
            self.play(*moves, run_time=1.6)

            left_half = Line([lx + 0.7, my, 0], [0, my, 0], color=SOFT, stroke_width=2)
            right_half = Line([0, my, 0], [rx - 0.7, my, 0], color=SOFT, stroke_width=2)
            self.play(Create(left_half), Create(right_half), run_time=0.8)
            snip = Line([0.15, my + 0.3, 0], [-0.15, my - 0.3, 0], color=INK, stroke_width=4)
            self.play(Create(snip), run_time=0.3)
            verdict = T("Not jailbreaking", size=36, color=INK, weight=MEDIUM).move_to([0, -0.8, 0])
            self.play(FadeOut(snip), Transform(left_half, Line([lx + 0.7, my, 0], [-0.5, my, 0], color=SOFT,
                                                               stroke_width=2)),
                      Transform(right_half, Line([0.5, my, 0], [rx - 0.7, my, 0], color=SOFT, stroke_width=2)),
                      FadeIn(verdict), run_time=0.8)
