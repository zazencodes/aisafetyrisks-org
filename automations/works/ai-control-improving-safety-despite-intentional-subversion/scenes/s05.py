# storyboard: 7bf62fdb104ed510
from aisr_kit import *

CARD_FILL = "#DCD9D2"
TEAL_FILL = "#CFE8E2"
CARD_LINE = "#6B7078"

BELT_Y = -1.9
CARD_Y = -1.45
U_POS = np.array([-5.4, CARD_Y, 0])
BELT_START = np.array([-4.4, CARD_Y, 0])
TRAY_X = 4.7

METER_X = -0.4
METER_BOTTOM = -0.6
METER_TOP = 2.4
AUDIT_Y = 2.1
DEFER_Y = 0.9

ORIGIN = np.array([-5.0, -2.3, 0])
AX_W = 9.0
AX_H = 4.3


def code_card(red=False, teal=False, scale=1.0):
    card = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.06,
                            stroke_width=4 if teal else 1.5, stroke_color=TEAL if teal else GRAY,
                            fill_color=TEAL_FILL if teal else CARD_FILL, fill_opacity=1)
    lines = VGroup()
    for i, w in enumerate([0.4, 0.3, 0.36, 0.24]):
        bug = red and i == 2
        line = Line(LEFT * 0.2, LEFT * 0.2 + RIGHT * w, stroke_width=5 if bug else 2.5,
                    color=ROSE if bug else CARD_LINE).shift(UP * (0.24 - i * 0.16))
        lines.add(line)
    group = VGroup(card, lines)
    group.frame = card
    group.scale(scale)
    return group


def model_circle(letter, color, radius):
    disc = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.85)
    label = T(letter, size=40 if radius > 0.5 else 32, color=BG, weight=SEMIBOLD).move_to(disc)
    group = VGroup(disc, label)
    group.disc = disc
    return group


def pipeline():
    belt = Line([-4.6, BELT_Y, 0], [3.7, BELT_Y, 0], stroke_width=4, color=MUTED)
    tray = VMobject(stroke_color=SOFT, stroke_width=4).set_points_as_corners(
        [[TRAY_X - 0.6, -0.9, 0], [TRAY_X - 0.6, -2.0, 0], [TRAY_X + 0.6, -2.0, 0], [TRAY_X + 0.6, -0.9, 0]])
    tray_label = T("Submitted", size=30, color=SOFT).next_to(tray, DOWN, buff=0.22)
    u = model_circle("U", AMBER, 0.6).move_to(U_POS)
    return belt, tray, tray_label, u


def meter_fill(level):
    """Filled part of the suspicion meter up to height `level` (y coordinate)."""
    h = max(level - METER_BOTTOM, 0.01)
    color = TEAL if DEFER_Y < level < AUDIT_Y else SOFT
    rect = Rectangle(width=0.34, height=h, stroke_width=0, fill_color=color, fill_opacity=0.75)
    rect.move_to([METER_X, METER_BOTTOM + h / 2, 0])
    return rect


def make_axes():
    axes = Axes(x_range=[0, 100, 50], y_range=[0, 100, 50], x_length=AX_W, y_length=AX_H,
                axis_config={"color": MUTED, "stroke_width": 2, "include_tip": False}, tips=False)
    axes.shift(ORIGIN - axes.c2p(0, 0))
    y_label = T("Safety", size=30, color=INK).move_to(axes.c2p(0, 100) + UP * 0.5, aligned_edge=LEFT)
    x_label = T("Usefulness (scaled)", size=30, color=INK)
    x_label.move_to(axes.c2p(100, 0) + DOWN * 0.85, aligned_edge=RIGHT)
    ticks = VGroup()
    for v, s in [(0, "0%"), (50, "50%"), (100, "100%")]:
        ticks.add(T(s, size=24, color=MUTED).next_to(axes.c2p(0, v), LEFT, buff=0.2))
        ticks.add(T(s, size=24, color=MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.2))
    group = VGroup(axes, y_label, x_label, ticks)
    group.axes = axes
    return group


class S05(NarratedScene):
    def construct(self):
        clock = [0.0]
        tag_box = [None]

        def play(*anims, rt):
            self.play(*anims, run_time=rt)
            clock[0] += rt

        def hold_until(t):
            if t > clock[0]:
                self.wait(t - clock[0])
                clock[0] = t

        def start(kind):
            clock[0] = 0.0
            if tag_box[0] is not None:
                self.remove(tag_box[0])
            tag_box[0] = Tag(kind)
            self.add(tag_box[0])

        safety = self.dataset("d6")["points"]
        useful = self.dataset("d7")["points"]
        editing_s = [p for p in self.dataset("d2")["points"] if p["label"] == "Trusted editing 20%"][0]
        editing_u = [p for p in self.dataset("d3")["points"] if p["label"] == "Trusted editing 20%"][0]

        # ---------------------------------------------------------------- b01
        with self.beat("s05b01") as b:
            start("method")
            heading = Heading("Acting on suspicion")
            self.add(Source(self.paper["short"]))
            belt, tray, tray_label, u = pipeline()
            t = model_circle("T", TEAL, 0.42).move_to([-2.6, 1.0, 0])
            meter = RoundedRectangle(width=0.42, height=METER_TOP - METER_BOTTOM, corner_radius=0.08,
                                     stroke_color=SOFT, stroke_width=2.5, fill_color=PANEL, fill_opacity=1)
            meter.move_to([METER_X, (METER_TOP + METER_BOTTOM) / 2, 0])
            audit_line = Line([METER_X - 0.4, AUDIT_Y, 0], [METER_X + 0.4, AUDIT_Y, 0], stroke_width=5, color=INK)
            audit_label = T("Audit", size=30, color=INK).next_to(audit_line, RIGHT, buff=0.3).shift(UP * 0.12)
            submit_label = T("Submit U's code", size=30, color=AMBER)
            submit_label.move_to([METER_X + 0.7, 0.2, 0], aligned_edge=LEFT)
            watch = DashedLine(t.get_right() + RIGHT * 0.1, meter.get_left() + LEFT * 0.1 + DOWN * 0.2,
                               color=TEAL, stroke_width=2.5, dash_length=0.1)
            play(FadeIn(heading), FadeIn(VGroup(belt, tray, tray_label, u, t, meter, audit_line, audit_label,
                                                 submit_label, watch)), rt=1.0)

            fill = meter_fill(METER_BOTTOM + 0.01)
            self.add(fill)
            defer_line = Line([METER_X - 0.4, DEFER_Y, 0], [METER_X + 0.4, DEFER_Y, 0], stroke_width=5, color=TEAL)
            defer_label = T("Defer to trusted", size=30, color=TEAL)
            defer_label.move_to([METER_X + 0.7, DEFER_Y + 0.42, 0], aligned_edge=LEFT)
            play(Create(defer_line), rt=1.0)
            band = Rectangle(width=0.34, height=AUDIT_Y - DEFER_Y, stroke_width=0, fill_color=TEAL,
                             fill_opacity=0.3).move_to([METER_X, (AUDIT_Y + DEFER_Y) / 2, 0])
            play(FadeIn(band), FadeIn(defer_label, shift=LEFT * 0.2), rt=0.9)

            check = np.array([METER_X, CARD_Y, 0])

            def arrive(card):
                card.move_to(U_POS).scale(0.3).set_opacity(0)
                self.add(card)
                play(card.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), rt=0.4)
                play(card.animate.move_to(check), rt=0.8)

            # A low score: U's code goes through.
            card1 = code_card()
            arrive(card1)
            play(Transform(fill, meter_fill(0.3)), rt=0.6)
            play(card1.animate.move_to([TRAY_X, -1.5, 0]).scale(0.8), Transform(fill, meter_fill(METER_BOTTOM + 0.01)),
                 rt=1.0)

            # A fairly suspicious score: T's code goes in its place.
            card2 = code_card()
            arrive(card2)
            play(Transform(fill, meter_fill(1.6)), rt=0.7)
            play(Indicate(defer_label, color=TEAL, scale_factor=1.06), card2.frame.animate.set_stroke(TEAL, width=3),
                 rt=0.6)
            teal_card = code_card(teal=True).move_to(t).scale(0.3).set_opacity(0)
            self.add(teal_card)
            play(card2.animate.shift(DOWN * 0.5).scale(0.6).set_opacity(0),
                 teal_card.animate.scale(1 / 0.3).move_to(check).set_opacity(1), rt=1.0)
            self.remove(card2)
            play(teal_card.animate.move_to([TRAY_X + 0.08, -1.45, 0]).scale(0.8),
                 Transform(fill, meter_fill(METER_BOTTOM + 0.01)), rt=1.0)
            hold_until(b.duration - 0.8)
            self.play(FadeOut(VGroup(belt, tray, tray_label, u, t, meter, audit_line, audit_label, submit_label,
                                     watch, fill, defer_line, band, defer_label, card1, teal_card)), run_time=0.8)

        # ---------------------------------------------------------------- b02
        with self.beat("s05b02") as b:
            start("observed_result")
            plot = make_axes()
            ax = plot.axes
            play(Create(ax), FadeIn(plot[1:]), rt=0.8)

            pts = [ax.c2p(useful[i]["value"], safety[i]["value"]) for i in range(4)]
            dots = VGroup(*[Dot(p, radius=0.1, color=TEAL) for p in pts])
            labels = [T(safety[i]["label"], size=30, color=TEAL) for i in range(4)]
            labels[0].next_to(dots[0], LEFT, buff=0.25)
            labels[1].next_to(dots[1], LEFT, buff=0.25).shift(DOWN * 0.18)
            labels[2].next_to(dots[2], UP, buff=0.3).shift(RIGHT * 0.4)
            labels[3].next_to(dots[3], LEFT, buff=0.25)

            play(GrowFromCenter(dots[0]), FadeIn(labels[0]), rt=0.8)
            hold_until(3.2)

            def slide(i, rt):
                seg = Line(pts[i - 1], pts[i], color=TEAL, stroke_width=4)
                mover = dots[i].copy().move_to(pts[i - 1])
                self.add(mover)
                play(Create(seg), mover.animate.move_to(pts[i]), rt=rt)
                self.remove(mover)
                self.add(dots[i])
                return seg

            seg1 = slide(1, 1.0)
            play(FadeIn(labels[1]), rt=0.5)
            read1 = VGroup(T(f"Safety {safety[1]['display']}", size=30, color=INK),
                           T(f"Usefulness {useful[1]['display']}", size=30, color=INK)
                           ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([1.0, -0.8, 0], aligned_edge=LEFT)
            play(FadeIn(read1), Indicate(dots[1], color=INK, scale_factor=1.6), rt=0.9)
            hold_until(8.6)
            play(FadeOut(read1), rt=0.4)
            seg2 = slide(2, 0.8)
            play(FadeIn(labels[2]), rt=0.4)
            seg3 = slide(3, 1.0)
            play(FadeIn(labels[3]), rt=0.4)
            read2 = VGroup(T(f"Safety {safety[3]['display']}", size=30, color=INK),
                           T(f"Usefulness {useful[3]['display']}", size=30, color=INK)
                           ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([1.0, -0.8, 0], aligned_edge=LEFT)
            play(FadeIn(read2), Indicate(dots[3], color=INK, scale_factor=1.6), rt=0.9)
            hold_until(b.duration - 0.8)
            self.play(FadeOut(VGroup(plot, dots, seg1, seg2, seg3, read2, *labels)), run_time=0.8)

        # ---------------------------------------------------------------- b03
        with self.beat("s05b03") as b:
            start("method")
            belt, tray, tray_label, u = pipeline()
            t = model_circle("T", TEAL, 0.42).move_to([-1.8, 1.0, 0])
            box = RoundedRectangle(width=3.4, height=1.5, corner_radius=0.14, stroke_color=TEAL, stroke_width=3,
                                   fill_color=TEAL, fill_opacity=0.08).move_to([1.4, 1.0, 0])
            box_label = T("Trusted editing", size=30, color=TEAL).next_to(box, UP, buff=0.2)
            play(FadeIn(VGroup(belt, tray, tray_label, u, t, box, box_label)), rt=0.7)

            card = code_card()
            card.move_to(U_POS).scale(0.3).set_opacity(0)
            self.add(card)
            play(card.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), rt=0.4)
            stop = np.array([-1.8, CARD_Y, 0])
            play(card.animate.move_to(stop), rt=0.9)
            look = DashedLine(t.get_bottom() + DOWN * 0.08, card.get_top() + UP * 0.08, color=TEAL,
                              stroke_width=2.5, dash_length=0.1)
            play(Create(look), rt=0.5)
            play(card.frame.animate.set_stroke(ROSE, width=4), Indicate(card, color=ROSE, scale_factor=1.15), rt=0.8)
            slot_in = box.get_center() + LEFT * 0.9
            play(FadeOut(look), card.animate.move_to(slot_in), rt=1.0)
            note = T("Might be backdoored", size=30, color=ROSE).next_to(box, DOWN, buff=0.25)
            hint = Arrow(t.get_right() + RIGHT * 0.05, box.get_left() + LEFT * 0.05, buff=0, color=TEAL,
                         stroke_width=3, max_tip_length_to_length_ratio=0.3)
            play(GrowArrow(hint), FadeIn(note), rt=0.8)
            new_card = code_card(teal=True).move_to(slot_in)
            ghost = card.copy()
            self.add(ghost)
            play(ghost.animate.move_to(box.get_center() + RIGHT * 0.9), rt=0.6)
            self.remove(ghost)
            new_card.move_to(box.get_center() + RIGHT * 0.9)
            play(FadeIn(new_card, scale=0.8), rt=0.5)
            play(card.animate.set_opacity(0.3).shift(LEFT * 0.1), rt=0.5)
            play(new_card.animate.move_to([2.9, CARD_Y, 0]), rt=0.8)
            play(new_card.animate.move_to([TRAY_X, -1.45, 0]).scale(0.8), rt=0.8)
            hold_until(b.duration - 0.8)
            self.play(FadeOut(VGroup(belt, tray, tray_label, u, t, box, box_label, card, note, hint, new_card)),
                      run_time=0.8)

        # ---------------------------------------------------------------- b04
        with self.beat("s05b04") as b:
            start("observed_result")
            plot = make_axes()
            ax = plot.axes
            play(Create(ax), FadeIn(plot[1:]), rt=0.8)

            pts = [ax.c2p(useful[i]["value"], safety[i]["value"]) for i in range(4)]
            curve = VMobject(stroke_color=TEAL, stroke_width=4).set_points_as_corners(pts)
            dots = VGroup(*[Dot(p, radius=0.1, color=TEAL) for p in pts])
            defer_label = T("Defer to trusted", size=30, color=TEAL).next_to(dots[3], LEFT, buff=0.25)
            play(Create(curve), LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.3), rt=1.4)
            play(FadeIn(defer_label), rt=0.6)
            hold_until(4.0)

            target = ax.c2p(editing_u["value"], editing_s["value"])
            edit_dot = VGroup(Circle(radius=0.15, stroke_color=TEAL, stroke_width=5, fill_color=INK,
                                     fill_opacity=1)).move_to(target + UP * 0.8)
            edit_dot.set_opacity(0)
            self.add(edit_dot)
            play(edit_dot.animate.move_to(target).set_opacity(1), rt=0.9)
            edit_dot[0].set_fill(INK, opacity=1)
            edit_label = T(editing_s["label"], size=30, color=INK).next_to(edit_dot, UP, buff=0.3).shift(RIGHT * 0.9)
            play(FadeIn(edit_label), rt=0.6)
            guide = DashedLine(pts[2], target, color=SOFT, stroke_width=3, dash_length=0.08, buff=0.16)
            play(Create(guide), Indicate(dots[2], color=INK, scale_factor=1.6), rt=1.0)
            read = VGroup(T(f"Safety {editing_s['display']}", size=30, color=INK),
                          T(f"Usefulness {editing_u['display']}", size=30, color=INK)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([1.0, -0.8, 0], aligned_edge=LEFT)
            play(FadeIn(read), rt=0.8)
            play(Indicate(edit_dot, color=TEAL, scale_factor=1.4), rt=0.8)
