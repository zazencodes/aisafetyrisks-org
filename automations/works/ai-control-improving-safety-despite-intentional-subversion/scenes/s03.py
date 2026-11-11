# storyboard: a9227305c0f67fd5
from aisr_kit import *

PALE_GOLD = "#E6D3A3"
CARD_FILL = "#DCD9D2"
CARD_LINE = "#6B7078"

# Conveyor (left column)
U_POS = np.array([-5.6, 0.85, 0])
T_POS = np.array([-5.6, -0.45, 0])
H_POS = np.array([-5.6, -1.5, 0])
BELT_Y = -0.45
BELT_START = np.array([-4.75, BELT_Y + 0.42, 0])
TRAY_X = -1.25

# Safety-versus-usefulness axes (right)
ORIGIN = np.array([1.4, -1.0, 0])
X_LEN = 4.6
Y_LEN = 2.7

# Timeline (bottom)
TL_Y = -2.55
TL_X0 = -4.0
TL_LEN = 10.0
N_TICKS = 100
GOLD_TICKS = 2
RED_TICKS = [23, 47, 66, 88]


def code_card(red=False, scale=1.0):
    card = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.06, stroke_width=1.5,
                            stroke_color=GRAY, fill_color=CARD_FILL, fill_opacity=1)
    lines = VGroup()
    for i, w in enumerate([0.4, 0.3, 0.36, 0.24]):
        bug = red and i == 2
        line = Line(LEFT * 0.2, LEFT * 0.2 + RIGHT * w, stroke_width=5 if bug else 2.5,
                    color=ROSE if bug else CARD_LINE).shift(UP * (0.24 - i * 0.16))
        lines.add(line)
    group = VGroup(card, lines)
    group.scale(scale)
    return group


def model_circle(letter, color, radius):
    disc = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.85)
    label = T(letter, size=36 if radius > 0.4 else 30, color=BG, weight=SEMIBOLD).move_to(disc)
    group = VGroup(disc, label)
    group.disc = disc
    return group


def h_square(side=0.6):
    sq = Square(side_length=side, stroke_color=PALE_GOLD, stroke_width=3, fill_color=PALE_GOLD, fill_opacity=0.9)
    letter = T("H", size=30, color=BG, weight=SEMIBOLD).move_to(sq)
    return VGroup(sq, letter)


def p2(useful, safe):
    return ORIGIN + RIGHT * X_LEN * useful / 100 + UP * Y_LEN * safe / 100


def point_by_label(dataset, label):
    for p in dataset["points"]:
        if p["label"] == label:
            return p
    raise KeyError(label)


class S03(NarratedScene):
    def construct(self):
        clock = [0.0]
        tag_box = [None]
        pile = VGroup()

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

        def tray_slot():
            k = len(pile)
            return np.array([TRAY_X + (0.05 if k % 2 else -0.05), BELT_Y + 0.05 + 0.03 * k, 0])

        def ship(card, src, rt=1.0):
            card.move_to(src).scale(0.3).set_opacity(0)
            self.add(card)
            play(card.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), rt=rt * 0.35)
            play(card.animate.move_to(tray_slot()).scale(0.75), rt=rt * 0.65)
            pile.add(card)

        def tick_x(i, length=TL_LEN, n=N_TICKS):
            return TL_X0 + length * (i + 0.5) / n

        def make_tick(x, red=False):
            h = 0.5 if red else 0.28
            return Line([x, TL_Y - h / 2, 0], [x, TL_Y + h / 2, 0], stroke_width=4 if red else 2,
                        color=ROSE if red else MUTED)

        d1 = self.dataset("d1")
        d2 = self.dataset("d2")
        d3 = self.dataset("d3")
        gpt35 = point_by_label(d1, "GPT-3.5")
        gpt4 = point_by_label(d1, "GPT-4")
        tonly_s = point_by_label(d2, "Trusted only")
        tonly_u = point_by_label(d3, "Trusted only")
        up_s = point_by_label(d2, "Upfront auditing")
        up_u = point_by_label(d3, "Upfront auditing")

        # ---------------------------------------------------------------- b01
        with self.beat("s03b01") as b:
            start("method")
            heading = Heading("The two simple extremes")
            source = Source(self.paper["short"])
            self.add(source)
            play(FadeIn(heading), rt=0.8)

            base_y, bar_h = -2.0, 4.0
            axis_x = -5.6
            baseline = Line([axis_x, base_y, 0], [-1.6, base_y, 0], stroke_width=2, color=MUTED)
            v_axis = Line([axis_x, base_y, 0], [axis_x, base_y + bar_h, 0], stroke_width=2, color=MUTED)
            solved = T("Problems solved", size=30, color=SOFT).move_to([axis_x, base_y + bar_h + 0.4, 0],
                                                                      aligned_edge=LEFT)
            play(Create(baseline), Create(v_axis), FadeIn(solved), rt=1.0)

            bars, values, names = VGroup(), VGroup(), VGroup()
            for p, color, x in [(gpt35, TEAL, -4.4), (gpt4, AMBER, -2.8)]:
                h = bar_h * p["value"] / 100
                bar = Rectangle(width=1.0, height=h, stroke_width=0, fill_color=color, fill_opacity=0.9)
                bar.move_to([x, base_y + h / 2, 0])
                bars.add(bar)
                values.add(T(p["display"], size=32, weight=MEDIUM).next_to(bar, UP, buff=0.15))
                names.add(T(p["label"], size=30, color=color).next_to([x, base_y, 0], DOWN, buff=0.25))
            play(FadeIn(names), rt=0.6)
            play(LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in bars], lag_ratio=0.3), rt=2.0)
            play(FadeIn(values), rt=0.7)

            scale_x = 2.4
            lo = np.array([scale_x, bars[0].get_top()[1], 0])
            hi = np.array([scale_x, bars[1].get_top()[1], 0])
            conn_lo = DashedLine(bars[0].get_corner(UR), lo, color=TEAL, stroke_width=2.5, dash_length=0.12)
            conn_hi = DashedLine(bars[1].get_corner(UR), hi, color=AMBER, stroke_width=2.5, dash_length=0.12)
            conn_lo.set_z_index(-1)
            play(Create(conn_lo), Create(conn_hi), rt=1.4)

            scale_line = Line(lo, hi, stroke_width=6).set_color_by_gradient(TEAL, AMBER)
            end_lo = Line(lo + LEFT * 0.15, lo + RIGHT * 0.15, stroke_width=4, color=TEAL)
            end_hi = Line(hi + LEFT * 0.15, hi + RIGHT * 0.15, stroke_width=4, color=AMBER)
            ruler = VGroup(scale_line, end_lo, end_hi)
            zero = T("0%", size=32, color=TEAL, weight=MEDIUM).next_to(lo, RIGHT, buff=0.35)
            hundred = T("100%", size=32, color=AMBER, weight=MEDIUM).next_to(hi, RIGHT, buff=0.35)
            play(Create(ruler), rt=1.0)
            play(FadeIn(zero), FadeIn(hundred), rt=0.8)

            new_lo = np.array([scale_x, -1.9, 0])
            new_hi = np.array([scale_x, 1.6, 0])
            new_ruler = VGroup(Line(new_lo, new_hi, stroke_width=6).set_color_by_gradient(TEAL, AMBER),
                               Line(new_lo + LEFT * 0.15, new_lo + RIGHT * 0.15, stroke_width=4, color=TEAL),
                               Line(new_hi + LEFT * 0.15, new_hi + RIGHT * 0.15, stroke_width=4, color=AMBER))
            new_conn_lo = DashedLine(bars[0].get_corner(UR), new_lo, color=TEAL, stroke_width=2.5, dash_length=0.12)
            new_conn_hi = DashedLine(bars[1].get_corner(UR), new_hi, color=AMBER, stroke_width=2.5, dash_length=0.12)
            new_conn_lo.set_z_index(-1)
            useful = T("Usefulness scale", size=30).move_to(new_hi + UP * 0.55)
            play(Transform(ruler, new_ruler), Transform(conn_lo, new_conn_lo), Transform(conn_hi, new_conn_hi),
                 zero.animate.next_to(new_lo, RIGHT, buff=0.35), hundred.animate.next_to(new_hi, RIGHT, buff=0.35),
                 rt=1.6)
            play(FadeIn(useful), rt=0.6)
            hold(b, 0.8)
            play(FadeOut(VGroup(baseline, v_axis, solved, bars, values, names, conn_lo, conn_hi, ruler,
                                zero, hundred, useful)), rt=0.8)

        # ---------------------------------------------------------------- b02
        with self.beat("s03b02") as b:
            start("observed_result")
            y_axis = Arrow(ORIGIN, ORIGIN + UP * (Y_LEN + 0.2), buff=0, color=SOFT, stroke_width=3,
                           max_tip_length_to_length_ratio=0.07)
            x_axis = Arrow(ORIGIN, ORIGIN + RIGHT * (X_LEN + 0.25), buff=0, color=SOFT, stroke_width=3,
                           max_tip_length_to_length_ratio=0.05)
            safety_title = T("Safety", size=30).next_to(y_axis.get_end(), UP, buff=0.12)
            useful_title = T("Usefulness (scaled)", size=30).move_to(ORIGIN + RIGHT * X_LEN / 2 + DOWN * 0.8)
            ticks = VGroup()
            tick_labels = VGroup()
            for v, text in [(0, "0%"), (50, "50%"), (100, "100%")]:
                xp = p2(v, 0)
                ticks.add(Line(xp + DOWN * 0.08, xp + UP * 0.08, stroke_width=2, color=SOFT))
                tick_labels.add(T(text, size=24, color=SOFT).next_to(xp, DOWN, buff=0.15))
            for v, text in [(50, "50%"), (100, "100%")]:
                yp = p2(0, v)
                ticks.add(Line(yp + LEFT * 0.08, yp + RIGHT * 0.08, stroke_width=2, color=SOFT))
                tick_labels.add(T(text, size=24, color=SOFT).next_to(yp, LEFT, buff=0.15))
            axes = VGroup(y_axis, x_axis, ticks)
            axis_text = VGroup(safety_title, useful_title, tick_labels)
            play(GrowArrow(y_axis), GrowArrow(x_axis), rt=1.0)
            play(FadeIn(ticks), FadeIn(axis_text), rt=0.7)

            u = model_circle("U", AMBER, 0.5).move_to(U_POS)
            u.disc.set_fill(GRAY, opacity=0.3).set_stroke(GRAY)
            t = model_circle("T", TEAL, 0.34).move_to(T_POS)
            h = h_square().move_to(H_POS)
            belt = Line([-4.85, BELT_Y, 0], [-1.85, BELT_Y, 0], stroke_width=4, color=MUTED)
            tray = VMobject(stroke_color=SOFT, stroke_width=4).set_points_as_corners(
                [[TRAY_X - 0.5, BELT_Y + 0.55, 0], [TRAY_X - 0.5, BELT_Y - 0.3, 0],
                 [TRAY_X + 0.5, BELT_Y - 0.3, 0], [TRAY_X + 0.5, BELT_Y + 0.55, 0]])
            tray_label = T("Submitted", size=26, color=SOFT).next_to(tray, DOWN, buff=0.18)
            play(Create(belt), Create(tray), FadeIn(tray_label), FadeIn(u), FadeIn(t), FadeIn(h), rt=1.0)

            h_card = code_card()
            h_card[0].set_stroke(PALE_GOLD, width=3)
            ship(h_card, H_POS, rt=1.3)
            for _ in range(3):
                ship(code_card(), T_POS, rt=1.0)

            dot = Dot(p2(tonly_u["value"], tonly_s["value"]), radius=0.13, color=TEAL)
            play(FadeIn(dot, shift=DOWN * 0.5, scale=0.5), rt=0.8)
            lab_anchor = dot.get_center() + RIGHT * 0.4 + DOWN * 0.08
            t_name = T("Trusted only", size=30, color=TEAL, weight=MEDIUM).move_to(lab_anchor, aligned_edge=LEFT)
            t_safe = T(f"Safety {tonly_s['display']}", size=30).next_to(t_name, DOWN, buff=0.14, aligned_edge=LEFT)
            t_use = T(f"Usefulness {tonly_u['display']}", size=30, color=SOFT).next_to(t_safe, DOWN, buff=0.12,
                                                                                       aligned_edge=LEFT)
            hair = Line(dot.get_center() + RIGHT * 0.15, t_name.get_left() + LEFT * 0.08,
                        stroke_width=1.5, color=FAINT)
            play(Create(hair), FadeIn(t_name), rt=0.7)
            play(FadeIn(t_safe), rt=0.6)
            play(FadeIn(t_use), rt=0.6)
            play(Indicate(dot, color=TEAL, scale_factor=1.6), rt=0.8)

        # ---------------------------------------------------------------- b03
        with self.beat("s03b03") as b:
            start("method")
            up_head = T("Upfront auditing", size=32, color=AMBER, weight=SEMIBOLD).move_to([-6.2, 2.25, 0],
                                                                                         aligned_edge=LEFT)
            play(FadeIn(up_head), u.disc.animate.set_fill(AMBER, opacity=0.85).set_stroke(AMBER),
                 t.disc.animate.set_fill(GRAY, opacity=0.3).set_stroke(GRAY), rt=0.8)

            tl_ticks = VGroup(*[make_tick(tick_x(i)) for i in range(N_TICKS)])
            play(LaggedStart(*[Create(k) for k in tl_ticks], lag_ratio=0.02), rt=1.4)

            gold = Rectangle(width=TL_LEN * GOLD_TICKS / N_TICKS, height=0.42, stroke_width=0,
                             fill_color=PALE_GOLD, fill_opacity=0.55)
            gold.move_to([TL_X0, TL_Y, 0], aligned_edge=LEFT)
            gold.set_z_index(-1)
            audited = T("Audited", size=30, color=PALE_GOLD).move_to([TL_X0 - 0.15, TL_Y + 0.6, 0],
                                                                    aligned_edge=LEFT)
            h_spot = np.array([TL_X0 - 0.6, TL_Y, 0])
            play(FadeIn(gold), h.animate.scale(0.75).move_to(h_spot), FadeIn(audited), rt=1.0)
            play(LaggedStart(*[tl_ticks[i].animate.set_color(PALE_GOLD).set_stroke(width=4)
                               for i in range(GOLD_TICKS)], lag_ratio=0.5),
                 Indicate(h, color=PALE_GOLD, scale_factor=1.25), rt=1.0)

            for _ in range(2):
                ship(code_card(), U_POS, rt=1.0)

            guide = DashedLine(p2(100, 0), p2(100, 100), color=AMBER, stroke_width=2.5, dash_length=0.1)
            use_full = T(f"Usefulness {up_u['display']}", size=30, color=INK).move_to([-6.2, 1.8, 0],
                                                                                      aligned_edge=LEFT)
            play(Create(guide), FadeIn(use_full), rt=1.0)
            play(Indicate(tick_labels[2], color=AMBER, scale_factor=1.3), rt=0.8)

        # ---------------------------------------------------------------- b04
        with self.beat("s03b04") as b:
            start("method")
            ring = DashedVMobject(Circle(radius=0.66, color=ROSE, stroke_width=5), num_dashes=22).move_to(u)
            play(FadeOut(use_full), Create(ring), rt=0.6)
            rarely = T("Backdoor rarely", size=30, color=ROSE, weight=MEDIUM).move_to([-6.2, 1.8, 0],
                                                                                    aligned_edge=LEFT)
            play(FadeIn(rarely), rt=0.5)

            red_lines = [make_tick(tick_x(i), red=True) for i in RED_TICKS]
            play(LaggedStart(*[Transform(tl_ticks[i], r) for i, r in zip(RED_TICKS, red_lines)], lag_ratio=0.3),
                 rt=1.6)
            play(Indicate(gold, color=PALE_GOLD, scale_factor=1.3), rt=0.7)

            m_x0, m_len = -4.4, 2.2
            m_track = Rectangle(width=m_len, height=0.26, stroke_color=FAINT, stroke_width=2)
            m_track.move_to([m_x0 + m_len / 2, -1.45, 0])
            m_fill = Rectangle(width=m_len, height=0.26, stroke_width=0, fill_color=TEAL, fill_opacity=0.9)
            m_fill.move_to(m_track)
            m_label = T("Safety", size=30).next_to(m_track, LEFT, buff=0.3)
            play(FadeIn(m_track), FadeIn(m_fill), FadeIn(m_label), rt=0.6)

            slipped = code_card(red=True).scale(0.75).move_to(tl_ticks[RED_TICKS[0]])
            play(FadeIn(slipped, scale=1.4), Indicate(tl_ticks[RED_TICKS[0]], color=ROSE, scale_factor=1.4), rt=0.6)
            path = ArcBetweenPoints(slipped.get_center(), tray_slot(), angle=-PI / 4)
            play(MoveAlongPath(slipped, path), rt=1.5)
            pile.add(slipped)
            play(m_fill.animate.stretch_to_fit_width(0.01).align_to(m_track, LEFT), m_track.animate.set_stroke(ROSE),
                 Indicate(slipped, color=ROSE, scale_factor=1.3), rt=0.9)

        # ---------------------------------------------------------------- b05
        with self.beat("s03b05") as b:
            start("theoretical_result")
            play(FadeOut(VGroup(ring, rarely, up_head, m_track, m_fill, m_label, slipped)), rt=0.6)

            dot2 = Dot(p2(up_u["value"], up_s["value"]), radius=0.13, color=AMBER)
            play(FadeIn(dot2, shift=DOWN * 0.5, scale=0.5), rt=0.8)
            # Readouts sit left of the bottom-right point, well below the Trusted only block.
            u_safe = T(f"Safety {up_s['display']}", size=30)
            u_safe.move_to(dot2.get_center() + LEFT * 0.3, aligned_edge=RIGHT)
            u_name = T("Upfront auditing", size=30, color=AMBER, weight=MEDIUM)
            u_name.next_to(u_safe, UP, buff=0.14, aligned_edge=RIGHT)
            play(FadeIn(u_name), FadeIn(u_safe), rt=0.8)
            play(Indicate(dot2, color=AMBER, scale_factor=1.6), rt=0.8)

            # The run doubles: squeeze the first run into the left half, then add a second run.
            first_run = VGroup(tl_ticks, gold)
            play(first_run.animate.stretch(0.5, 0, about_point=np.array([TL_X0, TL_Y, 0])), rt=1.2)
            second = VGroup(*[make_tick(tick_x(i, n=2 * N_TICKS))
                              for i in range(N_TICKS, 2 * N_TICKS)])
            play(LaggedStart(*[Create(k) for k in second], lag_ratio=0.02), rt=1.2)
            gold2 = gold.copy().stretch_to_fit_width(TL_LEN * GOLD_TICKS / N_TICKS)
            gold2.move_to([TL_X0, TL_Y, 0], aligned_edge=LEFT)
            play(Transform(gold, gold2),
                 *[tl_ticks[i].animate.set_color(PALE_GOLD).set_stroke(width=4) for i in range(GOLD_TICKS, 2 * GOLD_TICKS)],
                 rt=0.7)
            # Same number of backdoors spread over twice the problems: the rate halves.
            calm = [make_tick(tl_ticks[i].get_center()[0]) for i in (RED_TICKS[1], RED_TICKS[3])]
            new_red = [make_tick(second[k].get_center()[0], red=True) for k in (RED_TICKS[0], RED_TICKS[2])]
            play(Transform(tl_ticks[RED_TICKS[1]], calm[0]), Transform(tl_ticks[RED_TICKS[3]], calm[1]),
                 Transform(second[RED_TICKS[0]], new_red[0]), Transform(second[RED_TICKS[2]], new_red[1]),
                 rt=1.2)
            hold(b, 0.0)
