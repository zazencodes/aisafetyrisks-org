# storyboard: da7f0f827e718390
from aisr_kit import *

PALE_GOLD = "#E6D3A3"
CARD_FILL = "#DCD9D2"
CARD_LINE = "#6B7078"

# Safety-versus-usefulness plot
ORIGIN = np.array([-4.6, -2.3, 0])
AX_W = 8.2
AX_H = 4.3

# Conveyor back at the lock
BELT_Y = 0.4
CARD_Y = 0.85
U_POS = np.array([-5.3, 0.95, 0])
BELT_START = np.array([-4.4, CARD_Y, 0])
T_POS = np.array([-1.9, 2.0, 0])
H_POS = np.array([0.8, 2.0, 0])
RACK_POS = np.array([4.85, 1.2, 0])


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


def padlock():
    body = RoundedRectangle(width=0.5, height=0.4, corner_radius=0.06, stroke_width=0,
                            fill_color=INK, fill_opacity=1)
    keyhole = Dot(radius=0.05, color=BG).move_to(body)
    shackle = Arc(radius=0.15, start_angle=0, angle=PI, stroke_width=6, color=INK)
    shackle.next_to(body, UP, buff=0)
    legs = VGroup(Line(shackle.get_start(), shackle.get_start() + DOWN * 0.05, stroke_width=6, color=INK),
                  Line(shackle.get_end(), shackle.get_end() + DOWN * 0.05, stroke_width=6, color=INK))
    return VGroup(body, keyhole, VGroup(shackle, legs))


def server_rack():
    frame = RoundedRectangle(width=1.5, height=2.6, corner_radius=0.08, stroke_color=GRAY, stroke_width=3,
                             fill_color=PANEL, fill_opacity=1)
    slots = VGroup()
    for i in range(4):
        y = 0.95 - i * 0.62
        slot = Rectangle(width=1.2, height=0.42, stroke_color=FAINT, stroke_width=2).shift(UP * y)
        led = Dot(radius=0.04, color=TEAL).move_to(slot.get_right() + LEFT * 0.14)
        slots.add(VGroup(slot, led))
    return VGroup(frame, slots)


def untrusted(radius=0.55, fill=0.85):
    return Circle(radius=radius, stroke_color=AMBER, stroke_width=4, fill_color=AMBER, fill_opacity=fill)


def trusted(radius=0.38):
    return Circle(radius=radius, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.85)


def auditor(side=0.7):
    return Square(side_length=side, stroke_color=PALE_GOLD, stroke_width=3, fill_color=PALE_GOLD,
                  fill_opacity=0.85)


def lock_scene():
    """Conveyor from the untrusted model past the monitor and auditor into the locked rack."""
    belt = Line([-4.7, BELT_Y, 0], [3.4, BELT_Y, 0], stroke_width=4, color=MUTED)
    rollers = VGroup(*[Circle(radius=0.07, color=FAINT, stroke_width=2).move_to([x, BELT_Y - 0.13, 0])
                       for x in np.arange(-4.5, 3.4, 0.75)])
    u = untrusted().move_to(U_POS)
    t = trusted().move_to(T_POS)
    h = auditor().move_to(H_POS)
    rack = server_rack().scale(0.72).move_to(RACK_POS)
    lock = padlock().scale(1.3).move_to(rack.get_center())
    outline = DashedVMobject(RoundedRectangle(width=2.6, height=2.5, corner_radius=0.14, color=SOFT,
                                              stroke_width=2.5), num_dashes=40)
    outline.move_to(RACK_POS)
    rack_label = T("Sensitive systems", size=30, color=INK).next_to(outline, DOWN, buff=0.22)
    return belt, rollers, u, t, h, rack, lock, outline, rack_label


class S07(NarratedScene):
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
                tag_box[0] = None
            if kind is not None:
                tag_box[0] = Tag(kind)
                self.add(tag_box[0])

        safety = {p["label"]: p for p in self.dataset("d2")["points"]}
        useful = {p["label"]: p for p in self.dataset("d3")["points"]}

        # ---------------------------------------------------------------- b01
        with self.beat("s07b01") as b:
            start("observed_result")
            heading = Heading("Back to the lock")
            self.add(Source(self.paper["short"]))
            axes = Axes(x_range=[0, 100, 50], y_range=[0, 100, 50], x_length=AX_W, y_length=AX_H,
                        axis_config={"color": MUTED, "stroke_width": 2, "include_tip": False}, tips=False)
            axes.shift(ORIGIN - axes.c2p(0, 0))
            y_label = T("Safety", size=30).move_to(axes.c2p(0, 100) + UP * 0.5, aligned_edge=LEFT)
            x_label = T("Usefulness (scaled)", size=30).move_to(axes.c2p(100, 0) + DOWN * 0.85,
                                                                 aligned_edge=RIGHT)
            ticks = VGroup()
            for v, s in [(0, "0%"), (50, "50%"), (100, "100%")]:
                ticks.add(T(s, size=24, color=MUTED).next_to(axes.c2p(0, v), LEFT, buff=0.2))
                ticks.add(T(s, size=24, color=MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.2))
            play(FadeIn(heading), Create(axes), FadeIn(VGroup(y_label, x_label, ticks)), rt=1.2)

            names = list(safety.keys())
            pos = {n: axes.c2p(useful[n]["value"], safety[n]["value"]) for n in names}
            colors = {n: SOFT for n in names}
            colors["Upfront auditing"] = AMBER
            colors["Trusted editing 20%"] = TEAL
            dots = {n: Dot(pos[n], radius=0.11, color=colors[n]) for n in names}
            play(LaggedStart(*[GrowFromCenter(dots[n]) for n in names], lag_ratio=0.2), rt=1.6)

            up = "Upfront auditing"
            ed = "Trusted editing 20%"
            up_label = T(up, size=30, color=AMBER).next_to(dots[up], LEFT, buff=0.3)
            up_read = T(f"Safety {safety[up]['display']}", size=30, color=INK).next_to(up_label, UP, buff=0.25)
            up_read.align_to(up_label, RIGHT)
            play(FadeIn(up_label), FadeIn(up_read), Indicate(dots[up], color=AMBER, scale_factor=1.8), rt=1.2)
            hold_until(5.0)

            path = CurvedArrow(pos[up] + RIGHT * 0.12, pos[ed] + RIGHT * 0.14, angle=PI / 2.6, color=INK,
                               stroke_width=3.5, tip_length=0.22)
            play(Create(path), rt=1.8)
            ring = Circle(radius=0.2, stroke_color=TEAL, stroke_width=4).move_to(pos[ed])
            ed_label = T(ed, size=30, color=TEAL).next_to(dots[ed], UP, buff=0.3).shift(LEFT * 1.4)
            play(Create(ring), FadeIn(ed_label), rt=0.8)
            ed_read = VGroup(T(f"Safety {safety[ed]['display']}", size=30, color=INK),
                             T(f"Usefulness {useful[ed]['display']}", size=30, color=INK)
                             ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([-1.6, 0.6, 0], aligned_edge=LEFT)
            play(FadeIn(ed_read[0]), Indicate(dots[ed], color=TEAL, scale_factor=1.6), rt=0.9)
            hold_until(9.6)
            play(FadeIn(ed_read[1]), rt=0.7)
            hold_until(b.duration - 0.8)
            self.play(FadeOut(VGroup(axes, y_label, x_label, ticks, *dots.values(), up_label, up_read, path,
                                     ring, ed_label, ed_read)), run_time=0.8)

        # ---------------------------------------------------------------- b02
        with self.beat("s07b02") as b:
            start("author_interpretation")
            belt, rollers, u, t, h, rack, lock, outline, rack_label = lock_scene()
            play(FadeIn(rack), FadeIn(lock), Create(outline), FadeIn(rack_label), rt=1.4)
            play(FadeIn(u), Create(belt), FadeIn(rollers), rt=1.0)
            play(FadeIn(t, shift=DOWN * 0.3), rt=0.7)
            play(FadeIn(h, shift=DOWN * 0.3), rt=0.7)

            def run_card():
                card = code_card().move_to(U_POS).scale(0.3).set_opacity(0)
                self.add(card)
                play(card.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), rt=0.4)
                play(card.animate.move_to([T_POS[0], CARD_Y, 0]), rt=0.8)
                look = DashedLine(t.get_bottom() + DOWN * 0.06, card.get_top() + UP * 0.06, color=TEAL,
                                  stroke_width=2.5, dash_length=0.08)
                play(Create(look), rt=0.35)
                play(FadeOut(look), card.animate.move_to([H_POS[0], CARD_Y, 0]), rt=0.8)
                check = DashedLine(h.get_bottom() + DOWN * 0.06, card.get_top() + UP * 0.06, color=PALE_GOLD,
                                   stroke_width=2.5, dash_length=0.08)
                play(Create(check), rt=0.35)
                play(FadeOut(check), card.animate.move_to(rack.get_center()).scale(0.4).set_opacity(0), rt=1.0)
                self.remove(card)

            run_card()
            run_card()
            hold_until(b.duration - 0.6)
            play(Indicate(lock, color=INK, scale_factor=1.2), rt=0.6)

        # ---------------------------------------------------------------- b03
        with self.beat("s07b03") as b:
            start("limitation")
            toy = RoundedRectangle(width=9.3, height=2.95, corner_radius=0.16, stroke_color=SAND, stroke_width=2.5,
                                   fill_color=SAND, fill_opacity=0.05).move_to([-1.55, 1.1, 0])
            toy_label = T("Toy setting", size=30, color=SAND).move_to([-1.2, toy.get_bottom()[1] + 0.3, 0])
            play(FadeIn(toy), FadeIn(toy_label), rt=1.2)

            texts = ["Same problems for tuning and testing", "Researcher-built attacks", "Easy audits",
                     "No retraining or internals"]
            tops = [[-3.2, -0.85], [3.0, -0.85], [-3.2, -2.3], [3.0, -2.3]]
            pills = []
            for text, (x, top) in zip(texts, tops):
                label = T(text, size=30, color=INK, width=26)
                pill = RoundedRectangle(width=5.4, height=label.height + 0.36, corner_radius=0.14,
                                        stroke_color=GRAY, stroke_width=2, fill_color=PANEL, fill_opacity=1)
                group = VGroup(pill, label.move_to(pill))
                group.move_to([x, top - pill.height / 2, 0])
                pills.append(group)

            marks = [2.0, 5.2, 8.2, 10.6]
            for k, group in enumerate(pills):
                hold_until(marks[k])
                play(FadeIn(group, shift=DOWN * 0.5), rt=0.8)
            hold_until(b.duration - 0.9)
            self.play(FadeOut(VGroup(toy, toy_label, *pills, belt, rollers, u, t, h, rack, lock, outline,
                                     rack_label)), run_time=0.9)

        # ---------------------------------------------------------------- b04
        with self.beat("s07b04") as b:
            start("limitation")
            base_y = -2.2
            ground = Line([-4.8, base_y, 0], [4.4, base_y, 0], stroke_width=2, color=FAINT)
            r = ValueTracker(0.6)
            fill = ValueTracker(0.85)
            big = always_redraw(lambda: untrusted(r.get_value(), fill.get_value())
                                .move_to([-2.4, base_y + r.get_value(), 0]))
            small_t = trusted(0.4).move_to([2.0, base_y + 0.4, 0])
            small_h = auditor(0.75).move_to([3.3, base_y + 0.375, 0])
            play(Create(ground), FadeIn(small_t), FadeIn(small_h), rt=0.8)
            self.add(big)

            dumb = T("Playing dumb", size=30, color=AMBER).move_to([-2.4, base_y + 1.75, 0])
            play(fill.animate.set_value(0.25), r.animate.set_value(0.4), FadeIn(dumb), rt=1.2)
            hold_until(3.6)
            play(r.animate.set_value(0.6), fill.animate.set_value(0.85), FadeOut(dumb), rt=0.8)

            bx = 0.4
            low_y = base_y + 0.8
            guide_low = DashedLine([bx, low_y, 0], [small_t.get_left()[0] - 0.1, low_y, 0], color=MUTED,
                                   stroke_width=2, dash_length=0.08)
            guide_high = always_redraw(lambda: DashedLine([-2.4 + 0.1, base_y + 2 * r.get_value(), 0],
                                                          [bx, base_y + 2 * r.get_value(), 0], color=MUTED,
                                                          stroke_width=2, dash_length=0.08))
            bracket = always_redraw(lambda: BraceBetweenPoints([bx, base_y + 2 * r.get_value(), 0], [bx, low_y, 0],
                                                               direction=RIGHT, color=ROSE))
            gap = always_redraw(lambda: T("Growing gap", size=30, color=ROSE).next_to(
                [bx + 0.45, (base_y + 2 * r.get_value() + low_y) / 2, 0], RIGHT, buff=0.1))
            play(Create(guide_low), rt=0.5)
            self.add(guide_high, bracket, gap)
            play(r.animate.set_value(1.0), rt=1.4)
            hold_until(6.0)
            self.play(r.animate.set_value(1.9), run_time=4.8, rate_func=linear)
            clock[0] += 4.8
            hold_until(b.duration - 0.8)
            for m in (big, guide_high, bracket, gap):
                m.clear_updaters()
            self.play(FadeOut(VGroup(ground, big, small_t, small_h, guide_low, guide_high, bracket, gap)),
                      run_time=0.8)

        # ---------------------------------------------------------------- b05
        with self.beat("s07b05") as b:
            start(None)
            belt, rollers, u, t, h, rack, lock, outline, rack_label = lock_scene()
            take = T("Our takeaway", size=36, color=INK, weight=MEDIUM).move_to([0, -1.2, 0])
            play(FadeIn(VGroup(belt, rollers, u, t, h, rack, lock)), FadeIn(take), rt=1.0)
            red = RoundedRectangle(width=2.0, height=2.0, corner_radius=0.14, stroke_color=ROSE, stroke_width=3,
                                   fill_color=ROSE, fill_opacity=0.12).move_to(U_POS)
            blue = RoundedRectangle(width=4.4, height=1.3, corner_radius=0.14, stroke_color=BLUE, stroke_width=3,
                                    fill_color=BLUE, fill_opacity=0.12).move_to((T_POS + H_POS) / 2)
            play(FadeIn(red), rt=0.8)
            card = code_card(red=True).move_to(U_POS).scale(0.3).set_opacity(0)
            self.add(card)
            play(card.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), FadeIn(blue), rt=0.8)
            play(card.animate.move_to([T_POS[0], CARD_Y, 0]), rt=1.0)
            play(Indicate(t, color=TEAL, scale_factor=1.2), card.animate.move_to([H_POS[0], CARD_Y, 0]), rt=1.0)
            play(Indicate(h, color=PALE_GOLD, scale_factor=1.2), rt=0.7)
            play(Indicate(red, color=ROSE, scale_factor=1.05), Indicate(blue, color=BLUE, scale_factor=1.03), rt=1.0)
            hold_until(6.6)
            play(FadeOut(VGroup(belt, rollers, u, t, h, rack, red, blue, card)), rt=1.2)
            play(lock.animate.scale(2.2).move_to([0, 0.9, 0]), rt=1.4)
